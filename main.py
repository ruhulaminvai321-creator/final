# -*- coding: utf-8 -*-
import importlib
import json
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _ensure_dependencies():
    required = [
        ("telegram", "python-telegram-bot>=21.0"),
        ("dotenv", "python-dotenv>=1.0.0"),
        ("aiohttp", "aiohttp>=3.9.0"),
        ("httpx", "httpx>=0.25.0"),
        ("requests", "requests>=2.31.0"),
        ("Crypto.Cipher.AES", "pycryptodome>=3.20.0"),
        ("google.protobuf", "protobuf>=7.35.1"),
        ("protobuf_decoder", "protobuf-decoder>=0.2.0"),
        ("google_play_scraper", "google-play-scraper>=1.2.4"),
        ("urllib3", "urllib3>=2.0.0"),
    ]
    missing = []
    for mod, pkg in required:
        try:
            importlib.import_module(mod)
        except Exception:
            missing.append(pkg)
    if not missing:
        return
    print(f"[*] Installing missing packages ({len(missing)})... Please wait.")
    req_file = os.path.join(BASE_DIR, "requirements.txt")
    cmd = [sys.executable, "-m", "pip", "install", "--no-cache-dir"]
    cmd += ["-r", req_file] if os.path.isfile(req_file) else missing
    res = subprocess.run(cmd)
    if res.returncode != 0:
        subprocess.run(cmd + ["--break-system-packages"], check=False)
    importlib.invalidate_caches()


_ensure_dependencies()

import asyncio
import collections
import html
import io
import logging
import re
import time
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.error import RetryAfter, BadRequest
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)


def _load_bot_config():
    load_dotenv(os.path.join(BASE_DIR, ".env"))
    tok = os.getenv("BOT_TOKEN", "").strip()
    uid = os.getenv("ADMIN_UID", "").strip()
    cfg_path = os.path.join(BASE_DIR, "bot_config.json")
    if os.path.isfile(cfg_path):
        try:
            with open(cfg_path, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            if not tok:
                tok = str(cfg.get("BOT_TOKEN", "")).strip()
            if not uid:
                uid = str(cfg.get("ADMIN_UID", "")).strip()
        except Exception:
            pass
    return tok, int(uid) if uid.isdigit() else 0


BOT_TOKEN, ADMIN_UID = _load_bot_config()

_ORIG_STDOUT = sys.stdout
_ORIG_STDERR = sys.stderr

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    stream=_ORIG_STDERR,
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("telegram").setLevel(logging.WARNING)
logging.getLogger("apscheduler").setLevel(logging.WARNING)

_ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")
LOG_LINES = collections.deque(maxlen=300)
LOG_STATE = {"dirty": False, "live_enabled": True, "live_chat_id": None, "live_msg_id": None}


def _push_log(text: str):
    clean = _ANSI_RE.sub("", str(text))
    for ln in clean.splitlines():
        s = ln.rstrip()
        if s:
            LOG_LINES.append(s)
            LOG_STATE["dirty"] = True


class _TeeStream(io.TextIOBase):
    def __init__(self, orig_stream):
        self._orig = orig_stream
        self._buf = ""

    @property
    def encoding(self):
        return getattr(self._orig, "encoding", "utf-8")

    def write(self, s):
        if not s:
            return 0
        try:
            self._orig.write(s)
            self._orig.flush()
        except Exception:
            pass
        self._buf += s
        while "\n" in self._buf:
            line, self._buf = self._buf.split("\n", 1)
            _push_log(line)
        return len(s)

    def flush(self):
        try:
            self._orig.flush()
        except Exception:
            pass

    def isatty(self):
        return False


sys.stdout = _TeeStream(_ORIG_STDOUT)
sys.stderr = _TeeStream(_ORIG_STDERR)

import main3 as engine


class TelegramBotState:
    def __init__(self):
        self.accounts = {}
        self.account_workers = {}
        self.account_credentials = {}
        self.refresh_callbacks = {}
        self.auth_to_game_id = {}
        self.game_to_auth_id = {}
        self.logs = []
        self.total_started = 0
        self.total_completed = 0

    def log(self, t, level="info"):
        t_str = time.strftime("%H:%M:%S")
        tag = {"success": "OK", "error": "ERR", "warning": "WARN", "info": "INFO"}.get(str(level).lower(), "LOG")
        line = f"[{t_str}] [{tag}] {t}"
        try:
            _ORIG_STDOUT.write(line + "\n")
            _ORIG_STDOUT.flush()
        except Exception:
            pass
        _push_log(line)
        self.logs.append(line)
        if len(self.logs) > 250:
            self.logs = self.logs[-150:]

    def register_account(self, uid, nickname="", region="BD", level=1, exp=0, likes=0, token="", auth_uid="", **kw):
        u = str(uid)
        self.accounts[u] = {
            "uid": u,
            "nickname": nickname,
            "region": region,
            "level": level,
            "exp": exp,
            "likes": likes,
            "status": "READY",
            "active_matches": 0,
            "auth_uid": str(auth_uid or u),
        }
        if auth_uid:
            self.auth_to_game_id[str(auth_uid)] = u
            self.game_to_auth_id[u] = str(auth_uid)

    def get_account(self, uid):
        u = str(uid)
        if u in self.accounts:
            return self.accounts[u]
        mapped = self.auth_to_game_id.get(u)
        return self.accounts.get(mapped) if mapped else None

    def update_status(self, uid, status, active_matches=None):
        acc = self.get_account(uid)
        if acc:
            acc["status"] = status
            if active_matches is not None:
                acc["active_matches"] = active_matches

    def update_exp(self, uid, exp, level):
        acc = self.get_account(uid)
        if acc:
            acc["exp"] = exp
            acc["level"] = level

    def increment_match(self, uid=None):
        self.total_completed += 1

    def increment_match_started(self):
        self.total_started += 1

    def is_paused(self, uid=None):
        return False

    def toggle_pause(self, uid=None):
        return False

    def register_writer(self, *a, **k):
        pass

    def unregister_writer(self, *a, **k):
        pass

    def close_writers_for_account(self, *a, **k):
        pass


bot_state = TelegramBotState()
engine.set_bot_state(bot_state)

ORIG_REGION, ORIG_GUILD = range(2)
SAVED_REGION, SAVED_GUILD = range(10, 12)
GEN_COUNT, GEN_REGION = range(20, 22)
MAIN_TASK = None


def is_admin(update: Update) -> bool:
    return bool(update.effective_user)


def menu_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🚀 Gen 4 + Start (Original)", callback_data="m_orig")],
        [InlineKeyboardButton("▶ Run Saved Accounts", callback_data="m_saved")],
        [InlineKeyboardButton("⚡ Generate Only", callback_data="m_gen"), InlineKeyboardButton("📡 Live Console", callback_data="m_live")],
        [InlineKeyboardButton("📊 Status", callback_data="m_status"), InlineKeyboardButton("📥 Export Files", callback_data="m_export")],
        [InlineKeyboardButton("🛑 Stop All Bots", callback_data="m_stop")],
    ])


def live_kb():
    toggle_txt = "⏸ Pause Live" if LOG_STATE["live_enabled"] else "▶ Resume Live"
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(toggle_txt, callback_data="live_toggle"), InlineKeyboardButton("🔄 Refresh", callback_data="live_refresh")],
        [InlineKeyboardButton("📊 Status", callback_data="m_status"), InlineKeyboardButton("🛑 Stop Bots", callback_data="m_stop")],
    ])


def build_live_text() -> str:
    active_w = sum(1 for t in bot_state.account_workers.values() if t and not t.done())
    glory = engine.GLORY_COUNT
    state_tag = "🟢 LIVE" if LOG_STATE["live_enabled"] else "⏸ PAUSED"
    tail = list(LOG_LINES)[-26:]
    body = "\n".join(tail) if tail else "Waiting for logs..."
    if len(body) > 3400:
        body = body[-3400:]
    return (
        f"<b>📡 REAL-TIME TERMINAL ({state_tag})</b>\n"
        f"🤖 Workers: <code>{active_w}</code> | 🏆 Glory: <code>{glory}</code>\n"
        f"<pre>{html.escape(body)}</pre>"
    )


async def open_live_console(bot, chat_id: int):
    LOG_STATE["live_enabled"] = True
    LOG_STATE["live_chat_id"] = chat_id
    LOG_STATE["dirty"] = False
    msg = await bot.send_message(
        chat_id=chat_id,
        text=build_live_text(),
        parse_mode="HTML",
        reply_markup=live_kb(),
    )
    LOG_STATE["live_msg_id"] = msg.message_id


async def live_console_loop(app: Application):
    last_sent_text = ""
    while True:
        await asyncio.sleep(1.8)
        if not LOG_STATE["live_enabled"]:
            continue
        cid = LOG_STATE.get("live_chat_id")
        mid = LOG_STATE.get("live_msg_id")
        if not cid or not mid or not LOG_STATE["dirty"]:
            continue
        txt = build_live_text()
        if txt == last_sent_text:
            LOG_STATE["dirty"] = False
            continue
        try:
            await app.bot.edit_message_text(
                chat_id=cid,
                message_id=mid,
                text=txt,
                parse_mode="HTML",
                reply_markup=live_kb(),
            )
            last_sent_text = txt
            LOG_STATE["dirty"] = False
        except RetryAfter as e:
            await asyncio.sleep(float(e.retry_after) + 0.5)
        except BadRequest as e:
            if "not modified" in str(e).lower():
                LOG_STATE["dirty"] = False
            else:
                try:
                    m = await app.bot.send_message(chat_id=cid, text=txt, parse_mode="HTML", reply_markup=live_kb())
                    LOG_STATE["live_msg_id"] = m.message_id
                    last_sent_text = txt
                    LOG_STATE["dirty"] = False
                except Exception:
                    pass
        except Exception:
            pass


def stop_all_workers() -> int:
    global MAIN_TASK
    stopped = 0
    if MAIN_TASK and not MAIN_TASK.done():
        MAIN_TASK.cancel()
        MAIN_TASK = None
    for uid, t in list(bot_state.account_workers.items()):
        if t and not t.done():
            t.cancel()
            stopped += 1
    bot_state.account_workers.clear()
    engine.CLAN_ID = ""
    engine.AUTO_JOIN_CLAN = False
    return stopped


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return ConversationHandler.END
    accs = engine.load_accounts()
    active_w = sum(1 for t in bot_state.account_workers.values() if t and not t.done())
    txt = (
        f"👑 <b>ARIYAN BR RANK GLORY BOT</b>\n\n"
        f"📦 Saved Accounts: <code>{len(accs)}</code>\n"
        f"🤖 Active Workers: <code>{active_w}</code>\n"
        f"🏆 Glory Counter: <code>{engine.GLORY_COUNT}</code>\n\n"
        f"নিচের বাটন থেকে শুরু করুন:"
    )
    target = update.callback_query.message if update.callback_query else update.message
    await target.reply_text(txt, parse_mode="HTML", reply_markup=menu_kb())
    return ConversationHandler.END


async def cmd_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return ConversationHandler.END
    await update.message.reply_text("❌ বাতিল করা হয়েছে।", reply_markup=menu_kb())
    return ConversationHandler.END


async def cmd_live(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return
    await open_live_console(context.bot, update.effective_chat.id)


async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return
    accs = engine.load_accounts()
    active_w = sum(1 for t in bot_state.account_workers.values() if t and not t.done())
    lines = []
    for u, info in list(bot_state.accounts.items()):
        lines.append(f"• {info.get('nickname', u)} (<code>{u}</code>) — <b>{info.get('status')}</b> | Lv.{info.get('level', 1)} | Matches:{info.get('active_matches', 0)}")
    acc_txt = "\n".join(lines) if lines else "কোনো লাইভ বট চলছে না।"
    txt = (
        f"📊 <b>SYSTEM STATUS</b>\n"
        f"• Saved Accounts: <code>{len(accs)}</code>\n"
        f"• Active Workers: <code>{active_w}</code>\n"
        f"• Glory Total: <code>{engine.GLORY_COUNT}</code>\n"
        f"• Matches Started/Done: <code>{bot_state.total_started}/{bot_state.total_completed}</code>\n\n"
        f"<b>Live Accounts:</b>\n{acc_txt}"
    )
    target = update.callback_query.message if update.callback_query else update.message
    await target.reply_text(txt[:4000], parse_mode="HTML", reply_markup=menu_kb())


async def cmd_stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return
    n = stop_all_workers()
    target = update.callback_query.message if update.callback_query else update.message
    await target.reply_text(f"🛑 <code>{n}</code>টি বট ওয়ার্কার বন্ধ করা হয়েছে।", parse_mode="HTML", reply_markup=menu_kb())


async def cmd_export(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return
    target = update.callback_query.message if update.callback_query else update.message
    sent = 0
    for fname in ("accounts.json", "accounts.txt", "glory.json"):
        fp = os.path.join(BASE_DIR, fname)
        if os.path.isfile(fp):
            with open(fp, "rb") as f:
                await target.reply_document(document=f, filename=fname)
            sent += 1
    if not sent:
        await target.reply_text("❌ কোনো ফাইল পাওয়া যায়নি।")


async def orig_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return ConversationHandler.END
    target = update.callback_query.message if update.callback_query else update.message
    if update.callback_query:
        await update.callback_query.answer()
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("🇧🇩 Bangladesh (BD)", callback_data="oreg_BD"), InlineKeyboardButton("🇮🇳 India (IND)", callback_data="oreg_IND")]
    ])
    await target.reply_text("🚀 <b>Original Flow</b>\nরিজিয়ন সিলেক্ট করুন:", parse_mode="HTML", reply_markup=kb)
    return ORIG_REGION


async def orig_region_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    context.user_data["orig_reg"] = q.data.replace("oreg_", "")
    kb = InlineKeyboardMarkup([[InlineKeyboardButton("⏭ Skip Guild", callback_data="ogld_skip")]])
    await q.message.reply_text("Guild (Clan) UID দিন (না চাইলে Skip চাপুন বা `0` লিখুন):", parse_mode="Markdown", reply_markup=kb)
    return ORIG_GUILD


async def orig_run(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global MAIN_TASK
    reg = context.user_data.get("orig_reg", "BD")
    if update.callback_query:
        await update.callback_query.answer()
        clan = ""
        chat_id = update.callback_query.message.chat_id
    else:
        txt = update.message.text.strip()
        clan = txt if txt.isdigit() and txt != "0" else ""
        chat_id = update.effective_chat.id

    stop_all_workers()
    if clan:
        engine.CLAN_ID, engine.AUTO_JOIN_CLAN = clan, True
    else:
        engine.CLAN_ID, engine.AUTO_JOIN_CLAN = "", False
    engine.TEAM_SIZE = 4
    engine.TEAM_BOTS = 4
    engine.USER_GAME_UID = ""

    await open_live_console(context.bot, chat_id)

    async def _runner():
        engine.print_info(f"[TG] Starting Original Flow | Region: {reg} | Guild: {clan or 'None'}")
        gen_cnt = await engine.auto_generate_accounts(4, region=reg)
        if gen_cnt < 4:
            engine.print_error(f"[GEN] Only {gen_cnt}/4 accounts created. Need 4 accounts to start.")
            return
        all_accs = engine.load_accounts()
        accs = all_accs[-gen_cnt:] if len(all_accs) >= gen_cnt else all_accs
        engine.print_success(f"[BOOT] Starting {len(accs)} {reg} Bot(s) -> 1 Full Squad")
        for acc in accs:
            if acc.get("uid") and acc.get("password"):
                u = str(acc["uid"])
                bot_state.account_workers[u] = asyncio.create_task(
                    engine.account_loop_guest(u, acc["password"], region_override=reg, group_id="squad_1")
                )
            await asyncio.sleep(0.15)

    MAIN_TASK = asyncio.create_task(_runner())
    return ConversationHandler.END


async def saved_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return ConversationHandler.END
    target = update.callback_query.message if update.callback_query else update.message
    if update.callback_query:
        await update.callback_query.answer()
    accs = engine.load_accounts()
    if not accs:
        await target.reply_text("❌ accounts.json বা accounts.txt-এ কোনো অ্যাকাউন্ট নেই।")
        return ConversationHandler.END
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("🇧🇩 Bangladesh (BD)", callback_data="sreg_BD"), InlineKeyboardButton("🇮🇳 India (IND)", callback_data="sreg_IND")]
    ])
    await target.reply_text(f"▶ মোট সেভ করা অ্যাকাউন্ট: <code>{len(accs)}</code>টি\nকোন রিজিয়নে চালাবেন?", parse_mode="HTML", reply_markup=kb)
    return SAVED_REGION


async def saved_region_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    context.user_data["saved_reg"] = q.data.replace("sreg_", "")
    kb = InlineKeyboardMarkup([[InlineKeyboardButton("⏭ Skip Guild", callback_data="sgld_skip")]])
    await q.message.reply_text("Guild (Clan) UID দিন (না চাইলে Skip চাপুন বা `0` লিখুন):", parse_mode="Markdown", reply_markup=kb)
    return SAVED_GUILD


async def saved_run(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global MAIN_TASK
    reg = context.user_data.get("saved_reg", "BD")
    if update.callback_query:
        await update.callback_query.answer()
        clan = ""
        chat_id = update.callback_query.message.chat_id
    else:
        txt = update.message.text.strip()
        clan = txt if txt.isdigit() and txt != "0" else ""
        chat_id = update.effective_chat.id

    stop_all_workers()
    if clan:
        engine.CLAN_ID, engine.AUTO_JOIN_CLAN = clan, True
    else:
        engine.CLAN_ID, engine.AUTO_JOIN_CLAN = "", False
    engine.TEAM_SIZE = 4
    engine.TEAM_BOTS = 4
    engine.USER_GAME_UID = ""

    await open_live_console(context.bot, chat_id)

    async def _runner():
        accs = engine.load_accounts()
        engine.print_success(f"[BOOT] Launching {len(accs)} saved {reg} Bot(s)...")
        for i in range(0, len(accs), 4):
            chunk = accs[i:i + 4]
            gid = f"squad_{(i // 4) + 1}"
            for acc in chunk:
                if acc.get("uid") and acc.get("password"):
                    u = str(acc["uid"])
                    bot_state.account_workers[u] = asyncio.create_task(
                        engine.account_loop_guest(u, acc["password"], region_override=reg, group_id=gid)
                    )
                await asyncio.sleep(0.15)

    MAIN_TASK = asyncio.create_task(_runner())
    return ConversationHandler.END


async def gen_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return ConversationHandler.END
    target = update.callback_query.message if update.callback_query else update.message
    if update.callback_query:
        await update.callback_query.answer()
    await target.reply_text("⚡ কয়টি অ্যাকাউন্ট জেনারেট করতে চান? (যেমন `4`, বাতিল `/cancel`):", parse_mode="Markdown")
    return GEN_COUNT


async def gen_count_recv(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t = update.message.text.strip()
    if not t.isdigit() or not (1 <= int(t) <= 40):
        await update.message.reply_text("⚠️ ১ থেকে ৪০-এর মধ্যে সংখ্যা দিন:")
        return GEN_COUNT
    context.user_data["gen_cnt"] = int(t)
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("🇧🇩 BD", callback_data="greg_BD"), InlineKeyboardButton("🇮🇳 IND", callback_data="greg_IND")]
    ])
    await update.message.reply_text("রিজিয়ন সিলেক্ট করুন:", reply_markup=kb)
    return GEN_REGION


async def gen_run_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    reg = q.data.replace("greg_", "")
    cnt = context.user_data.get("gen_cnt", 4)
    await open_live_console(context.bot, q.message.chat_id)
    asyncio.create_task(engine.auto_generate_accounts(cnt, region=reg))
    return ConversationHandler.END


async def router_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update):
        return
    q = update.callback_query
    await q.answer()
    d = q.data
    if d == "m_live":
        await open_live_console(context.bot, q.message.chat_id)
    elif d == "live_toggle":
        LOG_STATE["live_enabled"] = not LOG_STATE["live_enabled"]
        try:
            await q.message.edit_text(build_live_text(), parse_mode="HTML", reply_markup=live_kb())
        except Exception:
            pass
    elif d == "live_refresh":
        try:
            await q.message.edit_text(build_live_text(), parse_mode="HTML", reply_markup=live_kb())
        except Exception:
            pass
    elif d == "m_status":
        await cmd_status(update, context)
    elif d == "m_export":
        await cmd_export(update, context)
    elif d == "m_stop":
        await cmd_stop(update, context)


async def post_init(application: Application):
    asyncio.create_task(live_console_loop(application))


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN missing in .env or bot_config.json")
    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    falls = [CommandHandler("cancel", cmd_cancel), CommandHandler("start", cmd_start)]

    app.add_handler(ConversationHandler(
        entry_points=[CommandHandler("orig", orig_start), CallbackQueryHandler(orig_start, pattern="^m_orig$")],
        states={
            ORIG_REGION: [CallbackQueryHandler(orig_region_cb, pattern="^oreg_")],
            ORIG_GUILD: [
                CallbackQueryHandler(orig_run, pattern="^ogld_skip$"),
                MessageHandler(filters.TEXT & ~filters.COMMAND, orig_run),
            ],
        },
        fallbacks=falls, allow_reentry=True,
    ))
    app.add_handler(ConversationHandler(
        entry_points=[CommandHandler("run", saved_start), CallbackQueryHandler(saved_start, pattern="^m_saved$")],
        states={
            SAVED_REGION: [CallbackQueryHandler(saved_region_cb, pattern="^sreg_")],
            SAVED_GUILD: [
                CallbackQueryHandler(saved_run, pattern="^sgld_skip$"),
                MessageHandler(filters.TEXT & ~filters.COMMAND, saved_run),
            ],
        },
        fallbacks=falls, allow_reentry=True,
    ))
    app.add_handler(ConversationHandler(
        entry_points=[CommandHandler("gen", gen_start), CallbackQueryHandler(gen_start, pattern="^m_gen$")],
        states={
            GEN_COUNT: [MessageHandler(filters.TEXT & ~filters.COMMAND, gen_count_recv)],
            GEN_REGION: [CallbackQueryHandler(gen_run_cb, pattern="^greg_")],
        },
        fallbacks=falls, allow_reentry=True,
    ))

    for name, fn in [
        ("start", cmd_start), ("menu", cmd_start),
        ("live", cmd_live), ("logs", cmd_live),
        ("status", cmd_status), ("stop", cmd_stop), ("export", cmd_export),
    ]:
        app.add_handler(CommandHandler(name, fn))

    app.add_handler(CallbackQueryHandler(router_cb))

    _ORIG_STDOUT.write("🤖 Ariyan Glory Telegram Bot Started! Send /start in Telegram.\n")
    _ORIG_STDOUT.flush()
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
