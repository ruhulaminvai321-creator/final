import sys, asyncio, httpx, random, json, socket, struct, time, os, uuid, threading
import itertools, secrets, traceback, base64, collections, math
import requests, hmac, string, hashlib
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Any
if sys.platform == bytes([_x ^ 83 for _x in [36, 58, 61, 96, 97]]).decode('utf-8'):
    try:
        if hasattr(sys.stdout, bytes([_x ^ 83 for _x in [33, 54, 48, 60, 61, 53, 58, 52, 38, 33, 54]]).decode('utf-8')):
            sys.stdout.reconfigure(encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8'), errors=bytes([_x ^ 83 for _x in [33, 54, 35, 63, 50, 48, 54]]).decode('utf-8'))
            sys.stderr.reconfigure(encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8'), errors=bytes([_x ^ 83 for _x in [33, 54, 35, 63, 50, 48, 54]]).decode('utf-8'))
    except Exception:
        pass
else:
    try:
        import resource
        _soft_fd, _hard_fd = resource.getrlimit(resource.RLIMIT_NOFILE)
        _target_fd = min(65535, _hard_fd) if _hard_fd and _hard_fd > 0 else 65535
        if _soft_fd < _target_fd:
            resource.setrlimit(resource.RLIMIT_NOFILE, (_target_fd, _hard_fd))
    except Exception:
        pass
    try:
        import uvloop
        uvloop.install()
    except Exception:
        pass
import warnings
warnings.filterwarnings(bytes([_x ^ 83 for _x in [58, 52, 61, 60, 33, 54]]).decode('utf-8'))
try:
    import urllib3
    urllib3.disable_warnings()
except Exception:
    pass
from google_play_scraper import app as play_scraper
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from protobuf_decoder.protobuf_decoder import Parser
from message_ids import MESSAGE_ID_TO_NAME
try:
    import JXETeam_pb2 as JXE_XT
    import JXEFF_pb2 as JXE_X
except ImportError:
    import JXE_XT
    import JXE_X
import thunderFF_pb2
try:
    import reqClan_pb2
    _CLAN_PB_AVAILABLE = True
except Exception:
    _CLAN_PB_AVAILABLE = False

class _StubState:

    def __init__(self):
        self.accounts = {}
        self.account_workers = {}
        self.account_credentials = {}
        self.refresh_callbacks = {}
        self.auth_to_game_id = {}
        self.game_to_auth_id = {}
        self.logs = []

    def log(self, *a, **k):
        pass

    def register_account(self, **k):
        pass

    def update_status(self, *a, **k):
        pass

    def update_exp(self, *a, **k):
        pass

    def increment_match(self, *a, **k):
        pass

    def increment_match_started(self, *a, **k):
        pass

    def is_paused(self, *a):
        return False

    def toggle_pause(self, *a):
        return False

    def register_writer(self, *a, **k):
        pass

    def unregister_writer(self, *a, **k):
        pass

    def close_writers_for_account(self, *a, **k):
        pass
bot_state = _StubState()

def set_bot_state(state):
    global bot_state
    bot_state = state

async def start_web_dashboard(*a, **k):
    return None
HEX_KEY = bytes([_x ^ 83 for _x in [97, 54, 54, 103, 103, 107, 98, 106, 54, 106, 49, 103, 102, 106, 107, 107, 103, 102, 98, 103, 98, 99, 101, 100, 49, 97, 107, 98, 101, 97, 98, 107, 100, 103, 55, 99, 55, 102, 55, 100, 50, 53, 106, 55, 107, 53, 100, 54, 99, 99, 48, 98, 54, 102, 103, 100, 98, 102, 49, 100, 55, 98, 54, 96]]).decode('utf-8')
API_KEY = HEX_KEY.encode()
REGION_LANG = {bytes([_x ^ 83 for _x in [30, 22]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 33]]).decode('utf-8'), bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8'): bytes([_x ^ 83 for _x in [59, 58]]).decode('utf-8'), bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'): bytes([_x ^ 83 for _x in [58, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [5, 29]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 58]]).decode('utf-8'), bytes([_x ^ 83 for _x in [7, 27]]).decode('utf-8'): bytes([_x ^ 83 for _x in [39, 59]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8'): bytes([_x ^ 83 for _x in [49, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [3, 24]]).decode('utf-8'): bytes([_x ^ 83 for _x in [38, 33]]).decode('utf-8'), bytes([_x ^ 83 for _x in [7, 4]]).decode('utf-8'): bytes([_x ^ 83 for _x in [41, 59]]).decode('utf-8'), bytes([_x ^ 83 for _x in [1, 6]]).decode('utf-8'): bytes([_x ^ 83 for _x in [33, 38]]).decode('utf-8'), bytes([_x ^ 83 for _x in [0, 18, 16]]).decode('utf-8'): bytes([_x ^ 83 for _x in [54, 32]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 1]]).decode('utf-8'): bytes([_x ^ 83 for _x in [35, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [29, 18]]).decode('utf-8'): bytes([_x ^ 83 for _x in [35, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [0, 20]]).decode('utf-8'): bytes([_x ^ 83 for _x in [35, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [6, 0]]).decode('utf-8'): bytes([_x ^ 83 for _x in [35, 39]]).decode('utf-8')}
WEB_HOST = bytes([_x ^ 83 for _x in [99, 125, 99, 125, 99, 125, 99]]).decode('utf-8')
WEB_PORT = 20333
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ACCOUNTS_FILE = os.path.join(CURRENT_DIR, "accounts.json")
ACCOUNTS_TXT_FILE = os.path.join(CURRENT_DIR, "accounts.txt")
TOKEN_CACHE_FILE = os.path.join(CURRENT_DIR, bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61, 12, 48, 50, 48, 59, 54, 125, 57, 32, 60, 61]]).decode('utf-8'))
DEVICES_FILE = os.path.join(CURRENT_DIR, bytes([_x ^ 83 for _x in [55, 54, 37, 58, 48, 54, 32, 125, 57, 32, 60, 61]]).decode('utf-8'))
CLAN_STATE_FILE = os.path.join(CURRENT_DIR, bytes([_x ^ 83 for _x in [48, 63, 50, 61, 12, 32, 39, 50, 39, 54, 125, 57, 32, 60, 61]]).decode('utf-8'))
GLORY_FILE = os.path.join(CURRENT_DIR, bytes([_x ^ 83 for _x in [52, 63, 60, 33, 42, 125, 57, 32, 60, 61]]).decode('utf-8'))
TEAMS_DIR = os.path.join(CURRENT_DIR, bytes([_x ^ 83 for _x in [39, 54, 50, 62, 32]]).decode('utf-8'))
TOKEN_CACHE_TTL = 21600
START_MATCH_INTERVAL = 0.15
NEW_MATCH_DELAY = 0.005
MAX_CONCURRENT_MATCHES = 0
MAX_MATCH_DURATION = 1500
MATCH_IDLE_TIMEOUT = 22.0
EXP_REFRESH_INTERVAL = 30.0
EXP_REFRESH_AFTER_MATCH_DELAY = 4.0
MAX_CONSECUTIVE_PARSE_FAILURES = 5
NON_MATCH_RECONNECT_DELAY = 0.1
BR_MODE_ID = 1
BR_MAP_ID = 1
ANTI_AFK_MIN_INTERVAL = 1.8
ANTI_AFK_MAX_INTERVAL = 3.5
MATCH_SEARCH_TIMEOUT = 45.0
MATCH_WATCHDOG_CHECK = 10.0
REGION_ROTATION_LIST = [bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [0, 20]]).decode('utf-8'), bytes([_x ^ 83 for _x in [7, 27]]).decode('utf-8'), bytes([_x ^ 83 for _x in [30, 10]]).decode('utf-8'), bytes([_x ^ 83 for _x in [5, 29]]).decode('utf-8'), bytes([_x ^ 83 for _x in [3, 27]]).decode('utf-8')]
REGION_ROTATE_EVERY_N = 2
MAX_SEARCH_ATTEMPTS = 12
SAFE_PLAY_MODE = True
BYPASS_TIMING_JITTER = True
BYPASS_PACKET_JITTER = True
BYPASS_HELLO_DELAY = True
BYPASS_KA_JITTER = True
ENABLE_SPEED_MOVEMENT = False
MOVEMENT_SPEED_MIN = 1.0
MOVEMENT_SPEED_MAX = 1.4
MOVEMENT_PATTERN = bytes([_x ^ 83 for _x in [48, 58, 33, 48, 63, 54]]).decode('utf-8')
MOVEMENT_TICK_MS = 240
MOVEMENT_RADIUS = 180
MOVEMENT_UPDATE_SPEED_EVERY = 4.0
MOVEMENT_STATE_IDLE_CHANCE = 0.1
MOVEMENT_STATE_WALK_CHANCE = 0.28
MOVEMENT_STATE_RUN_CHANCE = 0.32
MOVEMENT_STATE_SPRINT_CHANCE = 0.1
MOVEMENT_STATE_JUMP_CHANCE = 0.08
MOVEMENT_STATE_CROUCH_CHANCE = 0.06
MOVEMENT_STATE_PRONE_CHANCE = 0.06
ENABLE_HTTP_PING = True
PING_INTERVAL = 20.0
PING_TIMEOUT = 8.0
PING_URL = bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 63, 60, 52, 58, 61, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62, 124, 3, 58, 61, 52]]).decode('utf-8')
PING_REAL_IP = bytes([_x ^ 83 for _x in [98, 99, 96, 125, 98, 99, 106, 125, 97, 98, 103, 125, 97, 98, 98]]).decode('utf-8')
FALLBACK_UID = ''
FALLBACK_PASSWORD = ''
TEAM_MODE = True
TEAM_SIZE = 4
TEAM_BOTS = 4
USER_GAME_UID = ''
CLAN_ID = ''
AUTO_JOIN_CLAN = False
TEAM_PEER_WAIT_TIMEOUT = 10.0
TEAM_CREATE_WAIT = 0.2
TEAM_INVITE_CYCLE_WAIT = 0.2
TEAM_INVITE_MAX_TIME = 30.0
TEAM_HEARTBEAT_INTERVAL = 0.8
TEAM_IDLE_ITERS_TEAM = 340
TEAM_MEMBER_START_DELAY = 0.15
TEAM_FINAL_WAIT = 0.1
TEAM_READY_DELAY = 0.1
_accept_friend_request = True
DEBUG_TEAM_PACKETS = False

def bypass_jitter(base, spread=0.35):
    if not (SAFE_PLAY_MODE and BYPASS_TIMING_JITTER):
        return base
    return max(0.02, base + random.uniform(-spread, spread))

def bypass_packet_jitter(base, spread_ratio=0.35):
    if not (SAFE_PLAY_MODE and BYPASS_PACKET_JITTER):
        return base
    return max(0.05, base + random.uniform(-base * spread_ratio, base * spread_ratio))

def bypass_hello_delay():
    if not (SAFE_PLAY_MODE and BYPASS_HELLO_DELAY):
        return 0.0
    return random.uniform(0.005, 0.02)

def bypass_ka_jitter(base=3.0):
    if not (SAFE_PLAY_MODE and BYPASS_KA_JITTER):
        return base
    return max(2.0, base + random.uniform(-0.5, 0.8))

def bypass_human_reconnect_delay(attempt):
    if not (SAFE_PLAY_MODE and BYPASS_TIMING_JITTER):
        return min(attempt * 0.15, 0.5)
    return max(0.05, min(attempt * 0.15, 0.5) + random.uniform(-0.04, 0.08))
GEN_uVer = bytes([_x ^ 83 for _x in [97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98]]).decode('utf-8')
GEN_GameVer = bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8')
GEN_ReleaseVer = bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8')
GEN_UaUnity = f'UnityPlayer/{GEN_uVer} (UnityWebRequest/1.0, libcurl/8.5.0-DEV)'
GEN_Hkey = bytes([_x ^ 83 for _x in [97, 54, 54, 103, 103, 107, 98, 106, 54, 106, 49, 103, 102, 106, 107, 107, 103, 102, 98, 103, 98, 99, 101, 100, 49, 97, 107, 98, 101, 97, 98, 107, 100, 103, 55, 99, 55, 102, 55, 100, 50, 53, 106, 55, 107, 53, 100, 54, 99, 99, 48, 98, 54, 102, 103, 100, 98, 102, 49, 100, 55, 98, 54, 96]]).decode('utf-8')
GEN_Akey = GEN_Hkey.encode()
GEN_SharedCookie = bytes([_x ^ 83 for _x in [55, 50, 39, 50, 55, 60, 62, 54, 110, 61, 62, 3, 101, 99, 98, 31, 45, 103, 23, 37, 21, 17, 29, 54, 62, 52, 26, 59, 22, 97, 55, 96, 10, 45, 39, 1, 101, 107, 12, 20, 27, 6, 50, 5, 107, 4, 59, 6, 55, 24, 31, 59, 57, 52, 100, 103, 0, 12, 10, 32, 1, 4, 35, 28, 16, 61, 10, 31, 107, 48, 29, 39, 41, 102, 107, 28, 63, 33, 12, 0, 22, 62, 98, 20, 0, 39, 39, 2, 26, 62, 35, 25, 28, 98, 57, 98, 102, 56, 97, 18, 20, 20, 10, 45, 49, 21, 23, 35, 99, 59, 53, 33, 56, 101, 35, 99, 23, 37, 12, 25, 9, 0, 20, 11, 25, 6, 20, 59, 59, 10, 12, 2, 32, 2, 45, 102, 27]]).decode('utf-8')
GEN_UserAgents = [bytes([_x ^ 83 for _x in [20, 50, 33, 54, 61, 50, 30, 0, 23, 24, 124, 103, 125, 99, 125, 103, 103, 123, 1, 54, 55, 62, 58, 115, 29, 60, 39, 54, 115, 98, 97, 115, 3, 33, 60, 104, 18, 61, 55, 33, 60, 58, 55, 115, 98, 96, 104, 49, 61, 104, 17, 23, 104, 50, 35, 35, 115, 98, 125, 98, 96, 97, 125, 97, 98, 115, 97, 99, 98, 106, 98, 97, 98, 97, 97, 106, 104, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [20, 50, 33, 54, 61, 50, 30, 0, 23, 24, 124, 103, 125, 99, 125, 103, 103, 123, 0, 50, 62, 32, 38, 61, 52, 115, 0, 30, 126, 30, 98, 96, 102, 21, 104, 18, 61, 55, 33, 60, 58, 55, 115, 98, 96, 104, 49, 61, 104, 17, 23, 104, 50, 35, 35, 115, 98, 125, 98, 96, 97, 125, 97, 98, 115, 97, 99, 98, 106, 98, 97, 98, 97, 97, 106, 104, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [20, 50, 33, 54, 61, 50, 30, 0, 23, 24, 124, 103, 125, 99, 125, 103, 103, 123, 1, 54, 50, 63, 62, 54, 115, 1, 30, 11, 96, 101, 96, 99, 104, 18, 61, 55, 33, 60, 58, 55, 115, 98, 97, 104, 49, 61, 104, 17, 23, 104, 50, 35, 35, 115, 98, 125, 98, 96, 97, 125, 97, 98, 115, 97, 99, 98, 106, 98, 97, 98, 97, 97, 106, 104, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [20, 50, 33, 54, 61, 50, 30, 0, 23, 24, 124, 103, 125, 99, 125, 103, 103, 123, 5, 58, 37, 60, 115, 5, 97, 98, 103, 106, 104, 18, 61, 55, 33, 60, 58, 55, 115, 98, 96, 104, 54, 61, 104, 17, 23, 104, 50, 35, 35, 115, 98, 125, 98, 96, 97, 125, 97, 98, 115, 97, 99, 98, 106, 98, 97, 98, 97, 97, 106, 104, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [20, 50, 33, 54, 61, 50, 30, 0, 23, 24, 124, 103, 125, 99, 125, 103, 103, 123, 28, 61, 54, 3, 63, 38, 32, 115, 16, 3, 27, 97, 103, 98, 98, 104, 18, 61, 55, 33, 60, 58, 55, 115, 98, 96, 104, 54, 61, 104, 17, 23, 104, 50, 35, 35, 115, 98, 125, 98, 96, 97, 125, 97, 98, 115, 97, 99, 98, 106, 98, 97, 98, 97, 97, 106, 104, 122]]).decode('utf-8')]
GEN_GgreBlob = bytes.fromhex('47475245010101006d020000b260ee08e1f86b4c57f9c70f86bba26ed5d1436bcf52e142db3249d905eded757764991ca31a8373cdd26eab91b80f3f1f6f262f4f10b895d7b6937ddba30a27197453890e9da49373f736c679b8254e2f8e1623e91084a5fdd5374fe478ff99e010834553fddeb0bec4018d142e49df9bb236675b67e852f92a43586f7a7d4d0d7a197a1d4da32714dab4d069ad53214e2c33b3877420a12459738c4c619cbd815fa878bbd104776bb3e1ac7818d5397b04a666ac57f682763ff2df31bc2f846ddc7904f3dce1bda0c4b01f9698e9166f98c84f92640abe3f6317834a42e5c12573b46842c1a6ea8fe6ca9c006dca48a2087e1f983dfb5692771e4a0b15b337ad669b1d08b40862b176bace5331b49a767375b1a8469012aa70a67b55fe71b72478201d0b3ac7269c064c960361e92ee7ba8a42cc6b582bf9b965fb388fa9172ad44c4b073ac23c02080a6bcd106b691ffdf4c7cf71e42f2063fcf196e9bddc5e85be1fe5048eb1b31b460efbb46d76195eef9904c4cba326f2e17ff51fec17dd965aa06dadd4ab07d6966e4a7c38e8afd66dfde56c872bb87516a8f7313c797e4d80e5ad4a5f7afad95c1e0449254adae052e71a3fb98399f93ab30848e0d23252dd45e6fd41bc5fa7303dfb846a8fd713a0032a0b0ae96dfba1bbe41d20abd8099e2cb7fccc329d25bd153029139ef05d090a5093ea557693c0a8d491395b8a23ca844b3887dd5dfc29ac06f4b9be87883a793211b973465e2644c4f5de02b8ab01571401203fc2740423826858cc6da0194c195d27aac4ec4b9d23d506c1501d06440aca3fc180926d75d4a004d3dff21eb4ea1e8c86e6c9627248eff953e1d192d5c8efc006a7e512388ef2ebdb72ee3ad42d719f28e8f994e12ebf4c79f2ffe3abd7408ccd2236a7b89b2606247a732c10c4')
GEN_LoginDataApi = bytes([_x ^ 83 for _x in [59, 39, 39, 35, 105, 124, 124, 98, 103, 107, 125, 98, 98, 96, 125, 97, 102, 125, 97, 99, 99, 105, 97, 107, 103, 106, 124, 52, 54, 39, 63, 60, 52, 58, 61, 55, 50, 39, 50]]).decode('utf-8')

def _gen_veraddr(region="BD"):
    reg = str(region or "BD").upper()
    lang = "hi" if reg == "IND" else "bn"
    r = httpx.get(
        "https://version.ggwhitehawk.com/live/ver.php",
        params={
            "version": "1.132.21",
            "lang": lang,
            "device": "android",
            "channel": "android",
            "appstore": "googleplay",
            "region": reg,
            "whitelist_version": "1.3.0",
            "whitelist_sp_version": "1.0.0",
        },
        timeout=15, verify=False,
    )
    d = r.json()
    Ob = d["remote_version"]
    Ver = d["latest_release_version"]
    LoginBp = d["server_url"].replace("https://", "").replace("http://", "").rstrip("/")
    return (Ver, Ob, LoginBp)
GEN_NAME_PREFIX = "ARIYAN_"

def _gen_name():
    chars = string.ascii_lowercase + string.digits
    return GEN_NAME_PREFIX + ''.join(random.choices(chars, k=4))

def _gen_pwd():
    return ''.join(random.choices(bytes([_x ^ 83 for _x in [18, 17, 16, 23, 22, 21, 20, 27, 26, 25, 24, 31, 30, 29, 28, 3, 2, 1, 0, 7, 6, 5, 4, 11, 10, 9, 99, 98, 97, 96, 103, 102, 101, 100, 107, 106]]).decode('utf-8'), k=64))

def _gen_sig(payload):
    return hmac.new(GEN_Akey, payload.encode(), hashlib.sha256).hexdigest()

def _gen_reg(app_ver):
    Pwd = _gen_pwd()
    UaStr = random.choice(GEN_UserAgents)
    Url = bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 98, 99, 99, 99, 101, 100, 125, 48, 60, 61, 61, 54, 48, 39, 125, 52, 50, 33, 54, 61, 50, 125, 48, 60, 62, 124, 50, 35, 58, 124, 37, 97, 124, 60, 50, 38, 39, 59, 124, 52, 38, 54, 32, 39, 105, 33, 54, 52, 58, 32, 39, 54, 33]]).decode('utf-8')
    Data = {bytes([_x ^ 83 for _x in [50, 35, 35, 12, 58, 55]]).decode('utf-8'): 100067, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 39, 42, 35, 54]]).decode('utf-8'): 2, bytes([_x ^ 83 for _x in [35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'): Pwd, bytes([_x ^ 83 for _x in [32, 60, 38, 33, 48, 54]]).decode('utf-8'): 2}
    Text = json.dumps(Data, separators=(bytes([_x ^ 83 for _x in [127]]).decode('utf-8'), bytes([_x ^ 83 for _x in [105]]).decode('utf-8')))
    Sig = _gen_sig(Text)
    Hdr = {bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): UaStr, bytes([_x ^ 83 for _x in [18, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): f'Signature {Sig}', bytes([_x ^ 83 for _x in [16, 60, 60, 56, 58, 54]]).decode('utf-8'): GEN_SharedCookie, bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 57, 32, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 57, 32, 60, 61, 104, 115, 48, 59, 50, 33, 32, 54, 39, 110, 38, 39, 53, 126, 107]]).decode('utf-8'), bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 99, 99, 99, 101, 100, 125, 48, 60, 61, 61, 54, 48, 39, 125, 52, 50, 33, 54, 61, 50, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 61, 54, 48, 39, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [24, 54, 54, 35, 126, 18, 63, 58, 37, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [52, 41, 58, 35]]).decode('utf-8')}
    r = requests.post(Url, headers=Hdr, data=Text, verify=False, timeout=25)
    j = r.json()
    if bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in j and bytes([_x ^ 83 for _x in [38, 58, 55]]).decode('utf-8') in j['data']:
        return (j['data']['uid'], Pwd, Sig)
    raise Exception(f'Reg failed: {j}')

def _gen_accs(uid, pwd, app_ver):
    UaStr = random.choice(GEN_UserAgents)
    Url = bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 98, 99, 99, 99, 101, 100, 125, 48, 60, 61, 61, 54, 48, 39, 125, 52, 50, 33, 54, 61, 50, 125, 48, 60, 62, 124, 50, 35, 58, 124, 37, 97, 124, 60, 50, 38, 39, 59, 124, 52, 38, 54, 32, 39, 124, 39, 60, 56, 54, 61, 105, 52, 33, 50, 61, 39]]).decode('utf-8')
    Hdr = {bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): UaStr, bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 57, 32, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 57, 32, 60, 61, 104, 115, 48, 59, 50, 33, 32, 54, 39, 110, 38, 39, 53, 126, 107]]).decode('utf-8'), bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 99, 99, 99, 101, 100, 125, 48, 60, 61, 61, 54, 48, 39, 125, 52, 50, 33, 54, 61, 50, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 61, 54, 48, 39, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [24, 54, 54, 35, 126, 18, 63, 58, 37, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [52, 41, 58, 35]]).decode('utf-8')}
    Prm = {bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 58, 55]]).decode('utf-8'): 100067, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 32, 54, 48, 33, 54, 39]]).decode('utf-8'): GEN_Hkey, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 39, 42, 35, 54]]).decode('utf-8'): 2, bytes([_x ^ 83 for _x in [55, 54, 37, 58, 48, 54, 12, 58, 55]]).decode('utf-8'): '', bytes([_x ^ 83 for _x in [35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'): pwd, bytes([_x ^ 83 for _x in [33, 54, 32, 35, 60, 61, 32, 54, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [38, 58, 55]]).decode('utf-8'): uid}
    payload = json.dumps(Prm, separators=(bytes([_x ^ 83 for _x in [127]]).decode('utf-8'), bytes([_x ^ 83 for _x in [105]]).decode('utf-8')))
    r = requests.post(Url, headers=Hdr, data=payload, verify=False, timeout=25)
    j = r.json()
    if bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in j and bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8') in j['data']:
        return (j['data']['access_token'], j['data']['open_id'])
    raise Exception(f'Token grant failed: {j}')

def _gen_crvr(n):
    if n < 0:
        return b''
    H = []
    while True:
        S = n & 127
        n >>= 7
        if n:
            S |= 128
        H.append(S)
        if not n:
            break
    return bytes(H)

def _gen_f_vint(f, v):
    return _gen_crvr(f << 3 | 0) + _gen_crvr(v)

def _gen_f_str(f, s):
    enc = s.encode() if isinstance(s, str) else s
    return _gen_crvr(f << 3 | 2) + _gen_crvr(len(enc)) + enc

def _gen_f_bytes(f, b):
    return _gen_crvr(f << 3 | 2) + _gen_crvr(len(b)) + b

def _gen_enaes(hex_data):
    key = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
    iv = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return cipher.encrypt(pad(bytes.fromhex(hex_data), AES.block_size)).hex()

def _gen_encode_open_id(open_id):
    ks = [48, 48, 48, 50, 48, 49, 55, 48, 48, 48, 48, 48, 50, 48, 49, 55, 48, 48, 48, 48, 48, 50, 48, 49, 55, 48, 48, 48, 48, 48, 50, 48]
    return ''.join((chr(ord(c) ^ ks[i % len(ks)]) for i, c in enumerate(open_id))).encode(bytes([_x ^ 83 for _x in [63, 50, 39, 58, 61, 98]]).decode('utf-8'))

def _gen_majreg(nick, access_tok, open_id, pwd, host, ob):
    Url = f'https://{host}/MajorRegister'
    fields = {1: nick, 2: access_tok, 3: open_id, 5: 102000007, 6: 4, 7: 1, 13: 1, 14: _gen_encode_open_id(open_id), 15: bytes([_x ^ 83 for _x in [59, 58]]).decode('utf-8'), 16: 2, 20: GEN_GameVer, 21: 1, 22: GEN_GgreBlob}
    body = b''
    for k, v in fields.items():
        if isinstance(v, int):
            body += _gen_f_vint(k, v)
        elif isinstance(v, bytes):
            body += _gen_f_bytes(k, v)
        else:
            body += _gen_f_str(k, v)
    Payload = bytes.fromhex(_gen_enaes(body.hex()))
    Hdr = {bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): GEN_UaUnity, bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [121, 124, 121]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 54, 53, 63, 50, 39, 54, 127, 115, 52, 41, 58, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [17, 54, 50, 33, 54, 33]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18, 126, 0, 5]]).decode('utf-8'): str(int(time.time())), bytes([_x ^ 83 for _x in [1, 54, 63, 54, 50, 32, 54, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): GEN_ReleaseVer, bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 6, 61, 58, 39, 42, 126, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): GEN_uVer, bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): host, bytes([_x ^ 83 for _x in [16, 60, 61, 61, 54, 48, 39, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [24, 54, 54, 35, 126, 18, 63, 58, 37, 54]]).decode('utf-8')}
    return requests.post(Url, headers=Hdr, data=Payload, verify=False, timeout=25)

def _gen_check_active(uid, pwd):
    try:
        r = requests.get(GEN_LoginDataApi, params={bytes([_x ^ 83 for _x in [38, 58, 55]]).decode('utf-8'): uid, bytes([_x ^ 83 for _x in [35, 50, 32, 32]]).decode('utf-8'): pwd}, timeout=20, verify=False)
        return r.json()
    except Exception:
        return {}

def _gen_save_account(uid, pwd):
    uid_s, pwd_s = str(uid).strip(), str(pwd).strip()
    existing_uids = set()
    if os.path.exists(ACCOUNTS_TXT_FILE):
        try:
            with open(ACCOUNTS_TXT_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    u_part = line.replace("|", ":").replace(",", ":").split(":")[0].split()[0]
                    existing_uids.add(u_part.strip())
        except Exception:
            pass
    if uid_s not in existing_uids:
        try:
            with open(ACCOUNTS_TXT_FILE, "a", encoding="utf-8") as f:
                f.write(f"{uid_s}:{pwd_s}\n")
        except Exception as e:
            print(f"  TXT Save error: {e}")

    accounts = []
    if os.path.exists(ACCOUNTS_FILE):
        try:
            with open(ACCOUNTS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    accounts = data
        except Exception:
            accounts = []
    if not any(str(acc.get("uid")) == uid_s for acc in accounts):
        accounts.append({"uid": uid_s, "password": pwd_s})
        try:
            with open(ACCOUNTS_FILE, "w", encoding="utf-8") as f:
                json.dump(accounts, f, indent=2)
        except Exception as e:
            print(f"  JSON Save error: {e}")

def _gen_one_account(ver, ob, host):
    _NAME_PREFIX = "Aʀɪʏᴀɴ"
    _SUPERSCRIPTS = "¹²³⁴⁵⁶⁷⁸⁹⁰"
    Uid, Pwd, Sig = _gen_reg(ver)
    print(f"  1) guest:register -> OK | UID: {Uid}")
    AccessTok, OpenId = _gen_accs(Uid, Pwd, ver)
    print(f"  2) token:grant    -> OK")
    reg_ok = False
    Nick = _NAME_PREFIX
    for _ in range(3):
        need = max(1, 12 - len(_NAME_PREFIX))
        cand = _NAME_PREFIX + "".join(random.choice(_SUPERSCRIPTS) for _ in range(need))
        Resp = _gen_majreg(cand, AccessTok, OpenId, Pwd, host, ob)
        if Resp.status_code == 200:
            Nick = cand
            reg_ok = True
            print(f"  3) MajorRegister  -> OK | Name: {cand}")
            break
        try:
            err_txt = Resp.text[:100]
        except Exception:
            err_txt = "<no body>"
        print(f"  3) MajorRegister  -> Rejected ({cand}): {Resp.status_code} | {err_txt}")
        if "DIRTY_NAME" not in err_txt.upper():
            break
    return (Uid, Pwd, Nick, reg_ok)

async def auto_generate_accounts(count=4, region="BD"):
    reg = str(region or "BD").upper()
    print_info(f"Generating {count} {reg} accounts ({GEN_NAME_PREFIX}xxxx)...")
    loop = asyncio.get_running_loop()
    try:
        Ver, Ob, Host = await loop.run_in_executor(None, _gen_veraddr, reg)
    except Exception as e:
        print_error(f"Version config failed: {e}")
        return 0
    saved = 0
    attempt = 0
    max_attempts = count * 5
    while saved < count and attempt < max_attempts:
        attempt += 1
        try:
            Uid, Pwd, Nick, reg_ok = await loop.run_in_executor(None, _gen_one_account, Ver, Ob, Host)
        except Exception as e:
            print_error(f"[{saved+1}/{count}] Attempt #{attempt} Error: {e}")
            await asyncio.sleep(1.0)
            continue
        print_success(f"[{saved+1}/{count}] UID: {Uid} | PASS: {Pwd}")
        acc = await process_account_uid_pass(str(Uid), str(Pwd), region_hint=reg)
        if isinstance(acc, dict):
            saved += 1
            _gen_save_account(str(Uid), str(Pwd))
        elif acc == "BANNED":
            print_error(f"[{saved+1}/{count}] Generated account banned, retrying...")
        else:
            print_error(f"[{saved+1}/{count}] Login failed, retrying...")
    print_success(f"Account generation complete: {saved}/{count} ({reg}) saved")
    return saved
_FILE_WRITE_LOCK = threading.Lock()
_IS_LOW_CORE_ENV = (os.cpu_count() or 2) <= 2 or os.path.exists(bytes([_x ^ 83 for _x in [124, 55, 50, 39, 50, 124, 55, 50, 39, 50, 124, 48, 60, 62, 125, 39, 54, 33, 62, 38, 43]]).decode('utf-8'))

def _atomic_write_json_sync(path: str, payload_str: str) -> None:
    with _FILE_WRITE_LOCK:
        try:
            tmp = path + bytes([_x ^ 83 for _x in [125, 39, 62, 35]]).decode('utf-8')
            with open(tmp, bytes([_x ^ 83 for _x in [36]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as f:
                f.write(payload_str)
            os.replace(tmp, path)
        except Exception:
            pass

def _bg_write_json(path: str, data: Any, indent=None, default=None) -> None:
    try:
        if indent is not None:
            s = json.dumps(data, indent=indent, default=default)
        else:
            s = json.dumps(data, separators=(bytes([_x ^ 83 for _x in [127]]).decode('utf-8'), bytes([_x ^ 83 for _x in [105]]).decode('utf-8')), default=default)
        threading.Thread(target=_atomic_write_json_sync, args=(path, s), daemon=True).start()
    except Exception:
        pass

def _load_glory() -> int:
    try:
        with open(GLORY_FILE, bytes([_x ^ 83 for _x in [33]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as f:
            return int(json.load(f).get(bytes([_x ^ 83 for _x in [52, 63, 60, 33, 42]]).decode('utf-8'), 0))
    except Exception:
        return 0

def _save_glory(n: int) -> None:
    _bg_write_json(GLORY_FILE, {bytes([_x ^ 83 for _x in [52, 63, 60, 33, 42]]).decode('utf-8'): n, bytes([_x ^ 83 for _x in [38, 35, 55, 50, 39, 54, 55, 12, 50, 39]]).decode('utf-8'): datetime.now().isoformat()})
GLORY_COUNT = _load_glory()
_glory_lock = asyncio.Lock()

async def add_glory(n: int=1) -> int:
    global GLORY_COUNT
    async with _glory_lock:
        GLORY_COUNT = GLORY_COUNT + n
        _save_glory(GLORY_COUNT)
        total = GLORY_COUNT
    print_success(f'GLORY +{n} => TOTAL: {total}')
    return total
_DEVICES_MEMORY_CACHE: Dict[str, dict] = {}
_DEVICES_CACHE_LOADED = False

def _load_devices_cache_once():
    global _DEVICES_MEMORY_CACHE, _DEVICES_CACHE_LOADED
    if _DEVICES_CACHE_LOADED:
        return
    if os.path.exists(DEVICES_FILE):
        try:
            with open(DEVICES_FILE, bytes([_x ^ 83 for _x in [33]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as f:
                d = json.load(f)
                if isinstance(d, dict):
                    _DEVICES_MEMORY_CACHE = d
        except Exception:
            _DEVICES_MEMORY_CACHE = {}
    _DEVICES_CACHE_LOADED = True

def get_device_for_account(account_identifier):
    _load_devices_cache_once()
    key = str(account_identifier)
    if key in _DEVICES_MEMORY_CACHE and isinstance(_DEVICES_MEMORY_CACHE[key], dict):
        return _DEVICES_MEMORY_CACHE[key]
    dev_list = [(bytes([_x ^ 83 for _x in [0, 50, 62, 32, 38, 61, 52]]).decode('utf-8'), bytes([_x ^ 83 for _x in [0, 30, 126, 22, 98, 96, 102, 21]]).decode('utf-8'), bytes([_x ^ 83 for _x in [30, 50, 63, 58, 126, 20, 102, 97]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 103, 115, 124, 115, 18, 3, 26, 126, 96, 103]]).decode('utf-8'), 1672, 750, bytes([_x ^ 83 for _x in [96, 96, 107]]).decode('utf-8'), 3702, bytes([_x ^ 83 for _x in [18, 1, 30, 37, 100, 115, 5, 21, 3, 37, 96, 115, 29, 22, 28, 29, 115, 47, 115, 97, 99, 99, 97, 115, 47, 115, 107]]).decode('utf-8')), (bytes([_x ^ 83 for _x in [0, 50, 62, 32, 38, 61, 52]]).decode('utf-8'), bytes([_x ^ 83 for _x in [0, 30, 126, 20, 106, 106, 107, 17]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 55, 33, 54, 61, 60, 115, 123, 7, 30, 122, 115, 101, 101, 99]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 97, 115, 124, 115, 18, 3, 26, 126, 96, 98]]).decode('utf-8'), 2400, 1080, bytes([_x ^ 83 for _x in [103, 99, 99]]).decode('utf-8'), 5602, bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103, 115, 21, 3, 115, 18, 0, 26, 30, 23, 115, 18, 22, 0, 115, 47, 115, 97, 107, 103, 99, 115, 47, 115, 107]]).decode('utf-8')), (bytes([_x ^ 83 for _x in [11, 58, 50, 60, 62, 58]]).decode('utf-8'), bytes([_x ^ 83 for _x in [97, 97, 99, 98, 98, 97, 97, 20]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 55, 33, 54, 61, 60, 115, 123, 7, 30, 122, 115, 100, 96, 99]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 96, 115, 124, 115, 18, 3, 26, 126, 96, 96]]).decode('utf-8'), 2400, 1080, bytes([_x ^ 83 for _x in [103, 99, 99]]).decode('utf-8'), 6144, bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103, 115, 21, 3, 115, 18, 0, 26, 30, 23, 115, 18, 22, 0, 115, 47, 115, 96, 99, 99, 99, 115, 47, 115, 107]]).decode('utf-8')), (bytes([_x ^ 83 for _x in [1, 54, 50, 63, 62, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [1, 30, 11, 96, 100, 99, 99]]).decode('utf-8'), bytes([_x ^ 83 for _x in [30, 50, 63, 58, 126, 20, 100, 98, 99]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 103, 115, 124, 115, 18, 3, 26, 126, 96, 103]]).decode('utf-8'), 2412, 1080, bytes([_x ^ 83 for _x in [96, 106, 103]]).decode('utf-8'), 5800, bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103, 115, 21, 3, 115, 18, 0, 26, 30, 23, 115, 18, 22, 0, 115, 47, 115, 97, 107, 102, 99, 115, 47, 115, 107]]).decode('utf-8')), (bytes([_x ^ 83 for _x in [28, 61, 54, 3, 63, 38, 32]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 3, 27, 97, 103, 102, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 55, 33, 54, 61, 60, 115, 123, 7, 30, 122, 115, 100, 103, 99]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 96, 115, 124, 115, 18, 3, 26, 126, 96, 96]]).decode('utf-8'), 2340, 1080, bytes([_x ^ 83 for _x in [103, 98, 99]]).decode('utf-8'), 6400, bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103, 115, 21, 3, 115, 18, 0, 26, 30, 23, 115, 18, 22, 0, 115, 47, 115, 96, 98, 99, 99, 115, 47, 115, 107]]).decode('utf-8')), (bytes([_x ^ 83 for _x in [5, 58, 37, 60]]).decode('utf-8'), bytes([_x ^ 83 for _x in [5, 97, 97, 99, 96]]).decode('utf-8'), bytes([_x ^ 83 for _x in [30, 50, 63, 58, 126, 20, 100, 98, 99]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 97, 115, 124, 115, 18, 3, 26, 126, 96, 98]]).decode('utf-8'), 2376, 1080, bytes([_x ^ 83 for _x in [96, 106, 107]]).decode('utf-8'), 5500, bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103, 115, 21, 3, 115, 18, 0, 26, 30, 23, 115, 18, 22, 0, 115, 47, 115, 97, 107, 99, 99, 115, 47, 115, 107]]).decode('utf-8')), (bytes([_x ^ 83 for _x in [3, 60, 48, 60]]).decode('utf-8'), bytes([_x ^ 83 for _x in [30, 97, 98, 99, 97, 25, 97, 99, 0, 20]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 55, 33, 54, 61, 60, 115, 123, 7, 30, 122, 115, 101, 101, 99]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 96, 115, 124, 115, 18, 3, 26, 126, 96, 96]]).decode('utf-8'), 2400, 1080, bytes([_x ^ 83 for _x in [96, 106, 102]]).decode('utf-8'), 5602, bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103, 115, 21, 3, 115, 18, 0, 26, 30, 23, 115, 18, 22, 0, 115, 47, 115, 97, 106, 101, 99, 115, 47, 115, 107]]).decode('utf-8'))]
    brand, model, gpu, os_ver, sw, sh, dpi, mem, proc = random.choice(dev_list)
    dev = {bytes([_x ^ 83 for _x in [38, 61, 58, 34, 38, 54, 12, 55, 54, 37, 58, 48, 54, 12, 58, 55]]).decode('utf-8'): f'Google|{uuid.uuid4()}', bytes([_x ^ 83 for _x in [49, 33, 50, 61, 55]]).decode('utf-8'): brand, bytes([_x ^ 83 for _x in [62, 60, 55, 54, 63]]).decode('utf-8'): model, bytes([_x ^ 83 for _x in [52, 35, 38, 12, 33, 54, 61, 55, 54, 33, 54, 33]]).decode('utf-8'): gpu, bytes([_x ^ 83 for _x in [32, 42, 32, 39, 54, 62, 12, 32, 60, 53, 39, 36, 50, 33, 54]]).decode('utf-8'): os_ver, bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 36, 58, 55, 39, 59]]).decode('utf-8'): sw, bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 59, 54, 58, 52, 59, 39]]).decode('utf-8'): sh, bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 55, 35, 58]]).decode('utf-8'): dpi, bytes([_x ^ 83 for _x in [62, 54, 62, 60, 33, 42]]).decode('utf-8'): mem, bytes([_x ^ 83 for _x in [35, 33, 60, 48, 54, 32, 32, 60, 33, 12, 55, 54, 39, 50, 58, 63, 32]]).decode('utf-8'): proc, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 58, 35]]).decode('utf-8'): random.choice([f'103.{random.randint(4, 15)}.{random.randint(0, 255)}.{random.randint(1, 254)}', f'27.{random.randint(123, 147)}.{random.randint(0, 255)}.{random.randint(1, 254)}', f'202.{random.randint(134, 140)}.{random.randint(0, 255)}.{random.randint(1, 254)}', f'110.{random.randint(232, 235)}.{random.randint(0, 255)}.{random.randint(1, 254)}'])}
    _DEVICES_MEMORY_CACHE[key] = dev
    _bg_write_json(DEVICES_FILE, dict(_DEVICES_MEMORY_CACHE), indent=2)
    return dev
_DNS_CACHE: Dict[str, Tuple[str, float]] = {}
_DNS_CACHE_TTL = 300.0

def _make_ipv4_http_client() -> httpx.AsyncClient:
    lim = httpx.Limits(max_connections=150, max_keepalive_connections=60)
    try:
        tr = httpx.AsyncHTTPTransport(verify=False, local_address=bytes([_x ^ 83 for _x in [99, 125, 99, 125, 99, 125, 99]]).decode('utf-8'), retries=1)
        return httpx.AsyncClient(verify=False, timeout=10.0, limits=lim, transport=tr)
    except Exception:
        return httpx.AsyncClient(verify=False, timeout=10.0, limits=lim)
client = _make_ipv4_http_client()

async def resolve_host_cloudflare(hostname, fallback_tcp: bool=False):
    if not hostname:
        return hostname
    h = str(hostname).strip()
    parts = h.split(bytes([_x ^ 83 for _x in [125]]).decode('utf-8'))
    if len(parts) == 4 and all((p.isdigit() and 0 <= int(p) <= 255 for p in parts)):
        return h
    now = time.time()
    cached = _DNS_CACHE.get(h)
    if cached and now < cached[1]:
        return cached[0]
    try:
        loop = asyncio.get_running_loop()
        info = await asyncio.wait_for(loop.getaddrinfo(h, None, family=socket.AF_INET), timeout=2.0)
        if info:
            ip = info[0][4][0]
            _DNS_CACHE[h] = (ip, now + _DNS_CACHE_TTL)
            return ip
    except Exception:
        pass
    for doh_url, doh_hdrs in ((f'https://1.1.1.1/dns-query?name={h}&type=A', {bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 55, 61, 32, 126, 57, 32, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [48, 63, 60, 38, 55, 53, 63, 50, 33, 54, 126, 55, 61, 32, 125, 48, 60, 62]]).decode('utf-8')}), (f'https://8.8.8.8/resolve?name={h}&type=A', {bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 57, 32, 60, 61]]).decode('utf-8')})):
        try:
            r = await client.get(doh_url, headers=doh_hdrs, timeout=2.5)
            if r.status_code == 200:
                answers = r.json().get(bytes([_x ^ 83 for _x in [18, 61, 32, 36, 54, 33]]).decode('utf-8')) or []
                ips = [a['data'] for a in answers if a.get(bytes([_x ^ 83 for _x in [39, 42, 35, 54]]).decode('utf-8')) == 1 and a.get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'))]
                if ips:
                    ip = ips[0]
                    _DNS_CACHE[h] = (ip, now + _DNS_CACHE_TTL)
                    return ip
        except Exception:
            pass
    return bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 106, 103]]).decode('utf-8') if fallback_tcp else h

def optimize_tcp_socket(sock):
    try:
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 65536)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 65536)
    except Exception:
        pass

def optimize_udp_socket(sock):
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 262144)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 262144)
    except Exception:
        pass
headers = {bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [6, 61, 58, 39, 42, 3, 63, 50, 42, 54, 33, 124, 97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98, 115, 123, 6, 61, 58, 39, 42, 4, 54, 49, 1, 54, 34, 38, 54, 32, 39, 124, 98, 125, 99, 127, 115, 63, 58, 49, 48, 38, 33, 63, 124, 107, 125, 102, 125, 99, 126, 23, 22, 5, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [121, 124, 121]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 54, 53, 63, 50, 39, 54, 127, 115, 52, 41, 58, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 6, 61, 58, 39, 42, 126, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18, 126, 0, 5]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 100, 106, 98, 107, 101, 98, 99, 97, 106]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [1, 54, 63, 54, 50, 32, 54, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8')}
AES_KEY = b'Yg&tc%DEuh6%Zc^8'
AES_IV = b'6oyZDr22E3ychjM%'
CRC7_TABLE = bytes([0, 9, 18, 27, 36, 45, 54, 63, 72, 65, 90, 83, 108, 101, 126, 119, 25, 16, 11, 2, 61, 52, 47, 38, 81, 88, 67, 74, 117, 124, 103, 110, 50, 59, 32, 41, 22, 31, 4, 13, 122, 115, 104, 97, 94, 87, 76, 69, 43, 34, 57, 48, 15, 6, 29, 20, 99, 106, 113, 120, 71, 78, 85, 92, 100, 109, 118, 127, 64, 73, 82, 91, 44, 37, 62, 55, 8, 1, 26, 19, 125, 116, 111, 102, 89, 80, 75, 66, 53, 60, 39, 46, 17, 24, 3, 10, 86, 95, 68, 77, 114, 123, 96, 105, 30, 23, 12, 5, 58, 51, 40, 33, 79, 70, 93, 84, 107, 98, 121, 112, 7, 14, 21, 28, 35, 42, 49, 56, 65, 72, 83, 90, 101, 108, 119, 126, 9, 0, 27, 18, 45, 36, 63, 54, 88, 81, 74, 67, 124, 117, 110, 103, 16, 25, 2, 11, 52, 61, 38, 47, 115, 122, 97, 104, 87, 94, 69, 76, 59, 50, 41, 32, 31, 22, 13, 4, 106, 99, 120, 113, 78, 71, 92, 85, 34, 43, 48, 57, 6, 15, 20, 29, 37, 44, 55, 62, 1, 8, 19, 26, 109, 100, 127, 118, 73, 64, 91, 82, 60, 53, 46, 39, 24, 17, 10, 3, 116, 125, 102, 111, 80, 89, 66, 75, 23, 30, 5, 12, 51, 58, 33, 40, 95, 86, 77, 68, 123, 114, 105, 96, 14, 7, 28, 21, 42, 35, 56, 49, 70, 79, 84, 93, 98, 107, 112, 121])
_DELTA = 2654435769
_ROUNDS = 16
_FIELD_SIZES = {0: 1, 1: 2, 2: 2, 3: 1, 4: 2}
_FIELD_NAMES = {0: bytes([_x ^ 83 for _x in [32, 54, 61, 55, 28, 35, 39, 58, 60, 61]]).decode('utf-8'), 1: bytes([_x ^ 83 for _x in [48, 62, 55]]).decode('utf-8'), 2: bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8'), 3: bytes([_x ^ 83 for _x in [53, 63, 50, 52, 32]]).decode('utf-8'), 4: bytes([_x ^ 83 for _x in [63, 54, 61, 52, 39, 59]]).decode('utf-8')}

class Colors:
    GREEN = bytes([_x ^ 83 for _x in [72, 8, 106, 97, 62]]).decode('utf-8')
    FAIL = bytes([_x ^ 83 for _x in [72, 8, 106, 98, 62]]).decode('utf-8')
    WARNING = bytes([_x ^ 83 for _x in [72, 8, 106, 96, 62]]).decode('utf-8')
    CYAN = bytes([_x ^ 83 for _x in [72, 8, 106, 101, 62]]).decode('utf-8')
    MAGENTA = bytes([_x ^ 83 for _x in [72, 8, 106, 102, 62]]).decode('utf-8')
    WHITE = bytes([_x ^ 83 for _x in [72, 8, 106, 100, 62]]).decode('utf-8')
    HEADER = bytes([_x ^ 83 for _x in [72, 8, 106, 102, 62]]).decode('utf-8')
    ENDC = bytes([_x ^ 83 for _x in [72, 8, 99, 62]]).decode('utf-8')
    RESET = bytes([_x ^ 83 for _x in [72, 8, 99, 62]]).decode('utf-8')

def _pb(tag, t, color=Colors.WHITE):
    try:
        if not isinstance(bot_state, _StubState):
            return
        t_str = datetime.now().strftime(bytes([_x ^ 83 for _x in [118, 27, 105, 118, 30, 105, 118, 0]]).decode('utf-8'))
        print(f'{color}[{t_str}] [ARIYAN{tag}] {t}{Colors.RESET}', flush=True)
    except Exception:
        pass

def print_colored(t, c=Colors.WHITE):
    _pb('', t, c)
    try:
        bot_state.log(t, bytes([_x ^ 83 for _x in [58, 61, 53, 60]]).decode('utf-8'))
    except Exception:
        pass

def print_success(t):
    _pb(bytes([_x ^ 83 for _x in [115, 177, 207, 192]]).decode('utf-8'), t, Colors.GREEN)
    try:
        bot_state.log(t, bytes([_x ^ 83 for _x in [32, 38, 48, 48, 54, 32, 32]]).decode('utf-8'))
    except Exception:
        pass

def print_error(t):
    _pb(bytes([_x ^ 83 for _x in [115, 177, 207, 196]]).decode('utf-8'), t, Colors.FAIL)
    try:
        bot_state.log(t, bytes([_x ^ 83 for _x in [54, 33, 33, 60, 33]]).decode('utf-8'))
    except Exception:
        pass

def print_warning(t):
    _pb(bytes([_x ^ 83 for _x in [115, 114]]).decode('utf-8'), t, Colors.WARNING)
    try:
        bot_state.log(t, bytes([_x ^ 83 for _x in [36, 50, 33, 61, 58, 61, 52]]).decode('utf-8'))
    except Exception:
        pass

def print_info(t):
    _pb(bytes([_x ^ 83 for _x in [115, 58]]).decode('utf-8'), t, Colors.CYAN)
    try:
        bot_state.log(t, bytes([_x ^ 83 for _x in [58, 61, 53, 60]]).decode('utf-8'))
    except Exception:
        pass

def get_proto_field(d, key, default=None):
    if not d or not isinstance(d, dict):
        return default
    if key in d:
        v = d[key].get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'))
        return v if v is not None else default
    if str(key) in d:
        v = d[str(key)].get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'))
        return v if v is not None else default
    return default
_match_counters: Dict[str, int] = {}
_match_counter_lock = asyncio.Lock()
_active_match_tasks: Dict[str, set] = {}
_clan_file_lock = threading.Lock()

def register_match_task(uid: Any, task: asyncio.Task):
    k = str(uid)
    s = _active_match_tasks.setdefault(k, set())
    s.add(task)

    def _done(_t):
        try:
            _active_match_tasks.get(k, set()).discard(_t)
        except Exception:
            pass
    task.add_done_callback(_done)

def cancel_matches_for_uid(uid: Any):
    k = str(uid)
    tasks = list(_active_match_tasks.pop(k, set()))
    for t in tasks:
        if t and (not t.done()):
            try:
                t.cancel()
            except Exception:
                pass

async def _inc_match(uid):
    async with _match_counter_lock:
        _match_counters[uid] = _match_counters.get(uid, 0) + 1
        return _match_counters[uid]

async def _dec_match(uid):
    async with _match_counter_lock:
        if uid in _match_counters and _match_counters[uid] > 0:
            _match_counters[uid] -= 1
        return _match_counters.get(uid, 0)

async def _get_match_count(uid):
    async with _match_counter_lock:
        return _match_counters.get(uid, 0)

async def _get_total_match_count():
    async with _match_counter_lock:
        return sum(_match_counters.values())

def _new_team_state():
    return {bytes([_x ^ 83 for _x in [35, 54, 54, 33, 32]]).decode('utf-8'): {}, bytes([_x ^ 83 for _x in [56, 61, 60, 36, 61, 12, 38, 58, 55, 32]]).decode('utf-8'): set(), bytes([_x ^ 83 for _x in [53, 58, 43, 54, 55, 12, 63, 54, 50, 55, 54, 33]]).decode('utf-8'): None, bytes([_x ^ 83 for _x in [63, 54, 50, 55, 54, 33, 12, 38, 58, 55]]).decode('utf-8'): None, bytes([_x ^ 83 for _x in [39, 54, 50, 62, 12, 48, 60, 55, 54]]).decode('utf-8'): None, bytes([_x ^ 83 for _x in [35, 56, 12, 48, 60, 55, 54]]).decode('utf-8'): None, bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 58, 61, 52]]).decode('utf-8'): False, bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 12, 32, 39, 50, 33, 39, 54, 55, 12, 50, 39]]).decode('utf-8'): None, bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8'): 0, bytes([_x ^ 83 for _x in [48, 60, 61, 32, 54, 48, 38, 39, 58, 37, 54, 12, 32, 54, 50, 33, 48, 59, 12, 39, 58, 62, 54, 60, 38, 39, 32]]).decode('utf-8'): 0, bytes([_x ^ 83 for _x in [62, 54, 62, 49, 54, 33, 32]]).decode('utf-8'): set(), bytes([_x ^ 83 for _x in [48, 60, 61, 53, 58, 33, 62, 54, 55, 12, 62, 54, 62, 49, 54, 33, 32]]).decode('utf-8'): set(), bytes([_x ^ 83 for _x in [63, 50, 32, 39, 12, 50, 48, 48, 54, 35, 39]]).decode('utf-8'): {}, bytes([_x ^ 83 for _x in [33, 54, 50, 55, 42, 12, 54, 37, 54, 61, 39]]).decode('utf-8'): None, bytes([_x ^ 83 for _x in [62, 54, 62, 49, 54, 33, 32, 12, 63, 60, 48, 56]]).decode('utf-8'): asyncio.Lock(), bytes([_x ^ 83 for _x in [63, 60, 48, 56]]).decode('utf-8'): asyncio.Lock()}

async def _trigger_squad_restart(ts: dict, reason: str='Squad restart'):
    async with ts['lock']:
        ts['epoch'] = int(ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8'), 0)) + 1
        ts['searching'] = False
        ts['search_started_at'] = None
        ts['team_code'] = None
        ts['pk_code'] = None
        ts['last_accept'] = {}
        if ts.get(bytes([_x ^ 83 for _x in [53, 58, 43, 54, 55, 12, 63, 54, 50, 55, 54, 33]]).decode('utf-8')):
            ts['leader_uid'] = ts['fixed_leader']
        ev = ts.get(bytes([_x ^ 83 for _x in [33, 54, 50, 55, 42, 12, 54, 37, 54, 61, 39]]).decode('utf-8'))
        if ev is not None:
            ev.set()
    await _team_member_reset(keep_leader=False, ts=ts)
    print_warning(f"[SQUAD] {reason} (cycle #{ts['epoch']})")
_team_state = _new_team_state()
_team_states: Dict[str, dict] = {bytes([_x ^ 83 for _x in [55, 54, 53, 50, 38, 63, 39]]).decode('utf-8'): _team_state}

def _get_team_state(group_id: Optional[str]=None) -> dict:
    gid = str(group_id or bytes([_x ^ 83 for _x in [55, 54, 53, 50, 38, 63, 39]]).decode('utf-8'))
    if gid not in _team_states:
        _team_states[gid] = _new_team_state()
    return _team_states[gid]

async def _team_member_join(uid, ts=None, confirmed: bool=False):
    ts = ts or _team_state
    uid = str(uid)
    async with ts['members_lock']:
        before = len(ts['members'])
        ts['members'].add(uid)
        if confirmed:
            ts.setdefault(bytes([_x ^ 83 for _x in [48, 60, 61, 53, 58, 33, 62, 54, 55, 12, 62, 54, 62, 49, 54, 33, 32]]).decode('utf-8'), set()).add(uid)
        after = len(ts['members'])
    if after != before:
        print_success(f'[TEAM]  In team ({after}/{TEAM_SIZE}) | joined: {uid}')
        if after >= TEAM_SIZE:
            ev = ts.get(bytes([_x ^ 83 for _x in [33, 54, 50, 55, 42, 12, 54, 37, 54, 61, 39]]).decode('utf-8'))
            if ev is not None:
                ev.set()
        try:
            for p_uid in list(ts['peers'].keys()):
                role = bytes([_x ^ 83 for _x in [31, 22, 18, 23, 22, 1]]).decode('utf-8') if ts['leader_uid'] == p_uid else bytes([_x ^ 83 for _x in [30, 22, 30, 17, 22, 1]]).decode('utf-8')
                joined = p_uid in ts['members']
                tag = f'IN_TEAM ({after}/{TEAM_SIZE}) [{role}]' if joined else f'JOINING ({after}/{TEAM_SIZE}) [{role}]'
                bot_state.update_status(p_uid, tag, await _get_match_count(p_uid))
        except Exception:
            pass
    return after

async def _team_member_leave(uid, ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        ts['members'].discard(str(uid))
        ts.setdefault(bytes([_x ^ 83 for _x in [48, 60, 61, 53, 58, 33, 62, 54, 55, 12, 62, 54, 62, 49, 54, 33, 32]]).decode('utf-8'), set()).discard(str(uid))

async def _team_member_count(ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        return len(ts['members'])

async def _team_member_reset(keep_leader=True, ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        ts['members'].clear()
        ts.setdefault(bytes([_x ^ 83 for _x in [48, 60, 61, 53, 58, 33, 62, 54, 55, 12, 62, 54, 62, 49, 54, 33, 32]]).decode('utf-8'), set()).clear()
        if keep_leader and ts['leader_uid']:
            ts['members'].add(ts['leader_uid'])
            ts['confirmed_members'].add(ts['leader_uid'])
_token_cache_memo = {}
_token_cache_memo_time = 0.0
_TOKEN_CACHE_MEMO_TTL = 60.0

def _json_serializer(obj):
    if isinstance(obj, (bytes, bytearray)):
        return {bytes([_x ^ 83 for _x in [12, 12, 49, 42, 39, 54, 32, 12, 59, 54, 43, 12, 12]]).decode('utf-8'): bytes(obj).hex()}
    raise TypeError(f'not serializable: {type(obj)}')

def _json_deserializer(obj):
    if isinstance(obj, dict):
        if bytes([_x ^ 83 for _x in [12, 12, 49, 42, 39, 54, 32, 12, 59, 54, 43, 12, 12]]).decode('utf-8') in obj and len(obj) == 1:
            try:
                return bytes.fromhex(obj['__bytes_hex__'])
            except Exception:
                return b''
        return {k: _json_deserializer(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_deserializer(x) for x in obj]
    return obj

def _load_token_cache():
    global _token_cache_memo, _token_cache_memo_time
    now = time.time()
    if _token_cache_memo and now - _token_cache_memo_time < _TOKEN_CACHE_MEMO_TTL:
        return _token_cache_memo
    if not os.path.exists(TOKEN_CACHE_FILE):
        return {}
    try:
        with open(TOKEN_CACHE_FILE, bytes([_x ^ 83 for _x in [33]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as f:
            content = f.read().strip()
        if not content:
            return {}
        data = json.loads(content)
        if not isinstance(data, dict):
            raise ValueError(bytes([_x ^ 83 for _x in [33, 60, 60, 39, 115, 62, 38, 32, 39, 115, 49, 54, 115, 55, 58, 48, 39]]).decode('utf-8'))
        parsed = _json_deserializer(data)
        _token_cache_memo = parsed
        _token_cache_memo_time = now
        return parsed
    except Exception as e:
        print_error(f'Token cache corrupt -> delete: {e}')
        try:
            os.remove(TOKEN_CACHE_FILE)
        except Exception:
            pass
        return {}

def _save_token_cache(cache):
    global _token_cache_memo, _token_cache_memo_time
    try:
        snap = dict(cache)
        _token_cache_memo = snap
        _token_cache_memo_time = time.time()
        payload = json.dumps(snap, separators=(bytes([_x ^ 83 for _x in [127]]).decode('utf-8'), bytes([_x ^ 83 for _x in [105]]).decode('utf-8')), default=_json_serializer)
        threading.Thread(target=_atomic_write_json_sync, args=(TOKEN_CACHE_FILE, payload), daemon=True).start()
    except Exception as e:
        print_error(f'Cache save: {e}')

def cache_get(uid):
    cache = _load_token_cache()
    e = cache.get(str(uid))
    if e:
        ca = float(e.get(bytes([_x ^ 83 for _x in [48, 50, 48, 59, 54, 55, 12, 50, 39]]).decode('utf-8')) or 0)
        if not e.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8')) or (ca > 0 and time.time() - ca > TOKEN_CACHE_TTL):
            cache_invalidate(uid)
            e = None
    if not e:
        if os.path.exists(ACCOUNTS_FILE):
            try:
                with open(ACCOUNTS_FILE, bytes([_x ^ 83 for _x in [33]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as f:
                    accs = json.load(f)
                    for a in accs:
                        if str(a.get(bytes([_x ^ 83 for _x in [38, 58, 55]]).decode('utf-8'))) == str(uid):
                            jwt = a.get(bytes([_x ^ 83 for _x in [57, 36, 39, 12, 39, 60, 56, 54, 61]]).decode('utf-8')) or a.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'))
                            if jwt:
                                e = {bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8')) or uid), bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8')) or a.get(bytes([_x ^ 83 for _x in [61, 50, 62, 54]]).decode('utf-8')) or f'JXE_{str(uid)[-4:]}', bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')), bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), 2) or 2), bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'), 48) or 48), bytes([_x ^ 83 for _x in [63, 58, 56, 54, 32]]).decode('utf-8'): 0, bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'): jwt, bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 39, 58, 62, 54]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 39, 58, 62, 54]]).decode('utf-8')) or time.time()), bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8'): bytes.fromhex(a['aes_ak']) if a.get(bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8')) and isinstance(a['aes_ak'], str) else a.get(bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8')) or AES_KEY, bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8'): bytes.fromhex(a['iv_i']) if a.get(bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8')) and isinstance(a['iv_i'], str) else a.get(bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8')) or AES_IV, bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 106, 103, 105, 96, 106, 101, 106, 106]]).decode('utf-8'), bytes([_x ^ 83 for _x in [58, 61, 53, 60, 33, 62, 50, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [58, 61, 53, 60, 33, 62, 50, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 98, 96, 105, 96, 106, 107, 99, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 59, 60, 32, 39]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 35, 50, 42, 63, 60, 50, 55, 12, 55, 50, 39, 50]]).decode('utf-8'): b'', bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [52, 38, 54, 32, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8'): str(uid), bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'), ''), bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'), ''), bytes([_x ^ 83 for _x in [48, 50, 48, 59, 54, 55, 12, 50, 39]]).decode('utf-8'): time.time()}
                                cache[str(uid)] = e
                                break
            except Exception:
                pass
        if not e and os.path.exists(TEAMS_DIR):
            try:
                for tf in os.listdir(TEAMS_DIR):
                    if tf.startswith(bytes([_x ^ 83 for _x in [52, 33, 60, 38, 35, 12]]).decode('utf-8')) and tf.endswith(bytes([_x ^ 83 for _x in [125, 57, 32, 60, 61]]).decode('utf-8')):
                        try:
                            with open(os.path.join(TEAMS_DIR, tf), bytes([_x ^ 83 for _x in [33]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as tfp:
                                tdata = json.load(tfp)
                                if time.time() - float(tdata.get(bytes([_x ^ 83 for _x in [48, 33, 54, 50, 39, 54, 55, 12, 50, 39]]).decode('utf-8')) or 0) > TOKEN_CACHE_TTL:
                                    continue
                                for a in tdata.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 32]]).decode('utf-8'), []):
                                    if str(a.get(bytes([_x ^ 83 for _x in [38, 58, 55]]).decode('utf-8'))) == str(uid):
                                        jwt = a.get(bytes([_x ^ 83 for _x in [57, 36, 39, 12, 39, 60, 56, 54, 61]]).decode('utf-8')) or a.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'))
                                        if jwt:
                                            e = {bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8')) or uid), bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8')) or a.get(bytes([_x ^ 83 for _x in [61, 50, 62, 54]]).decode('utf-8')) or f'JXE_{str(uid)[-4:]}', bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'): tdata.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')), bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), 2) or 2), bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'), 48) or 48), bytes([_x ^ 83 for _x in [63, 58, 56, 54, 32]]).decode('utf-8'): 0, bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'): jwt, bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 39, 58, 62, 54]]).decode('utf-8'): int(a.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 39, 58, 62, 54]]).decode('utf-8')) or time.time()), bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8'): bytes.fromhex(a['aes_ak']) if a.get(bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8')) and isinstance(a['aes_ak'], str) else a.get(bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8')) or AES_KEY, bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8'): bytes.fromhex(a['iv_i']) if a.get(bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8')) and isinstance(a['iv_i'], str) else a.get(bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8')) or AES_IV, bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 106, 103, 105, 96, 106, 101, 106, 106]]).decode('utf-8'), bytes([_x ^ 83 for _x in [58, 61, 53, 60, 33, 62, 50, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [58, 61, 53, 60, 33, 62, 50, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 98, 96, 105, 96, 106, 107, 99, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 59, 60, 32, 39]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 35, 50, 42, 63, 60, 50, 55, 12, 55, 50, 39, 50]]).decode('utf-8'): b'', bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [52, 38, 54, 32, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8'): str(uid), bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'), ''), bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'): a.get(bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'), ''), bytes([_x ^ 83 for _x in [48, 50, 48, 59, 54, 55, 12, 50, 39]]).decode('utf-8'): time.time()}
                                            cache[str(uid)] = e
                                            break
                                if e:
                                    break
                        except Exception:
                            pass
            except Exception:
                pass
    if not e or not e.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8')):
        return None
    _reg_c = str(e.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
    _srv_c = str(e.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')) or '')
    _faddr_c = str(e.get(bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')) or '')
    if _reg_c == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8') and (bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 125, 58, 61, 55, 125, 53, 33, 54, 54, 53, 58, 33, 54, 62, 60, 49, 58, 63, 54, 125, 48, 60, 62]]).decode('utf-8') in _srv_c or not _faddr_c or _faddr_c == bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 106, 103, 105, 96, 106, 101, 106, 106]]).decode('utf-8')):
        cache_invalidate(uid)
        return None
    e['server_url'] = _normalize_server_url(e.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')), _reg_c)
    e['login_host'] = _normalize_server_url(e.get(bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 59, 60, 32, 39]]).decode('utf-8')) or e['server_url'], _reg_c)
    if str(e.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'), '')).isdigit():
        e['account_id'] = int(e['account_id'])
    if not isinstance(e.get(bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 35, 50, 42, 63, 60, 50, 55, 12, 55, 50, 39, 50]]).decode('utf-8')), (bytes, bytearray)):
        if isinstance(e.get(bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 35, 50, 42, 63, 60, 50, 55, 12, 55, 50, 39, 50]]).decode('utf-8')), str):
            try:
                e['login_payload_data'] = bytes.fromhex(e['login_payload_data'])
            except Exception:
                e['login_payload_data'] = b''
        else:
            e['login_payload_data'] = b''
    if not e.get(bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')):
        e['functional_addrs'] = bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 106, 103, 105, 96, 106, 101, 106, 106]]).decode('utf-8')
    if isinstance(e.get(bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8')), str) and e['aes_ak']:
        try:
            e['aes_ak'] = bytes.fromhex(e['aes_ak'])
        except Exception:
            e['aes_ak'] = AES_KEY
    elif isinstance(e.get(bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8')), dict) and bytes([_x ^ 83 for _x in [12, 12, 49, 42, 39, 54, 32, 12, 59, 54, 43, 12, 12]]).decode('utf-8') in e['aes_ak']:
        try:
            e['aes_ak'] = bytes.fromhex(e['aes_ak']['__bytes_hex__'])
        except Exception:
            e['aes_ak'] = AES_KEY
    elif not isinstance(e.get(bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8')), (bytes, bytearray)):
        e['aes_ak'] = AES_KEY
    if isinstance(e.get(bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8')), str) and e['iv_i']:
        try:
            e['iv_i'] = bytes.fromhex(e['iv_i'])
        except Exception:
            e['iv_i'] = AES_IV
    elif isinstance(e.get(bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8')), dict) and bytes([_x ^ 83 for _x in [12, 12, 49, 42, 39, 54, 32, 12, 59, 54, 43, 12, 12]]).decode('utf-8') in e['iv_i']:
        try:
            e['iv_i'] = bytes.fromhex(e['iv_i']['__bytes_hex__'])
        except Exception:
            e['iv_i'] = AES_IV
    elif not isinstance(e.get(bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8')), (bytes, bytearray)):
        e['iv_i'] = AES_IV
    return e

def cache_set(uid, data):
    cache = _load_token_cache()
    e = dict(data)
    jitter = random.uniform(-TOKEN_CACHE_TTL * 0.2, TOKEN_CACHE_TTL * 0.2)
    e['cached_at'] = time.time() + jitter
    cache[str(uid)] = e
    _save_token_cache(cache)
    if DEBUG_TEAM_PACKETS:
        print_success(f'[CACHE] Saved UID {uid}')

def cache_invalidate(uid):
    cache = _load_token_cache()
    if str(uid) in cache:
        del cache[str(uid)]
        _save_token_cache(cache)

def _update_cache_profile(data, level, exp):
    try:
        keys = []
        if data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')):
            keys.append(str(data['auth_uid']))
        if data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 60, 56, 54, 61]]).decode('utf-8')):
            keys.append(f"tok_{data['auth_token'][:20]}")
        if not keys:
            return
        cache = _load_token_cache()
        ch = False
        for k in keys:
            if k in cache and isinstance(cache[k], dict):
                cache[k]['level'] = level
                cache[k]['exp'] = exp
                ch = True
        if ch:
            _save_token_cache(cache)
    except Exception:
        pass

async def aes_encrypt(payload, key, iv):
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(payload, AES.block_size))

async def get_playstore_version():
    loop = asyncio.get_event_loop()
    res = await loop.run_in_executor(None, lambda: play_scraper(bytes([_x ^ 83 for _x in [48, 60, 62, 125, 55, 39, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 39, 59]]).decode('utf-8'), lang=bytes([_x ^ 83 for _x in [59, 58]]).decode('utf-8'), country=bytes([_x ^ 83 for _x in [58, 55]]).decode('utf-8')))
    return res.get(bytes([_x ^ 83 for _x in [37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'))
_VER_CACHE: Dict[str, Tuple[Tuple, float]] = {}
_VER_CACHE_LOCK = asyncio.Lock()
_VERCFG_SIGN_CACHE: Dict[str, str] = {}
_APP_VER_CACHE: Dict[str, Tuple[str, float]] = {}
DEFAULT_VERCFG_SIGN = bytes([_x ^ 83 for _x in [48, 107, 54, 103, 98, 49, 100, 50, 106, 96, 53, 99, 97, 55, 102, 101, 54, 98, 50, 106, 103, 48, 100, 49, 107, 97, 99, 96, 53, 102, 55, 98]]).decode('utf-8')

def version_config_invalidate():
    _VER_CACHE.clear()
    print_warning(bytes([_x ^ 83 for _x in [8, 5, 22, 1, 0, 26, 28, 29, 14, 115, 16, 50, 48, 59, 54, 115, 58, 61, 37, 50, 63, 58, 55, 50, 39, 54, 55]]).decode('utf-8'))

async def _get_app_version_async(reg: str) -> str:
    now = time.time()
    cached = _APP_VER_CACHE.get(reg)
    if cached and now - cached[1] < 21600.0:
        return cached[0]
    prof = _get_region_profile(reg)
    try:
        ver = await asyncio.wait_for(asyncio.to_thread(get_app_version, reg), timeout=2.5)
        ver = ver or prof['default_client_version']
    except Exception:
        ver = prof['default_client_version']
    _APP_VER_CACHE[reg] = (ver, now)
    return ver

async def version_config(region='ID'):
    reg = str(region or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
    now = time.time()
    if reg in _VER_CACHE and now - _VER_CACHE[reg][1] < 7200.0:
        return _VER_CACHE[reg][0]
    async with _VER_CACHE_LOCK:
        if reg in _VER_CACHE and time.time() - _VER_CACHE[reg][1] < 7200.0:
            return _VER_CACHE[reg][0]
        app_version = await _get_app_version_async(reg)
        lang = REGION_LANG.get(reg, bytes([_x ^ 83 for _x in [54, 61]]).decode('utf-8'))
        url = f'https://version.ggwhitehawk.com/live/ver.php?version={app_version}&lang={lang}&device=android&channel=android&appstore=googleplay&region={reg}&whitelist_version=1.3.0&whitelist_sp_version=1.0.0'
        try:
            r = await client.get(url)
            r.raise_for_status()
            d = r.json()
            su = d.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8'))
            rv = d.get(bytes([_x ^ 83 for _x in [33, 54, 62, 60, 39, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'))
            lr = d.get(bytes([_x ^ 83 for _x in [63, 50, 39, 54, 32, 39, 12, 33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'))
            gops = [u.strip() for u in d.get(bytes([_x ^ 83 for _x in [52, 60, 35, 12, 38, 33, 63]]).decode('utf-8'), '').split(bytes([_x ^ 83 for _x in [104]]).decode('utf-8')) if u.strip()]
            gop_1 = gops[0] if gops else bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 53, 53, 62, 48, 60, 61, 61, 54, 48, 39, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8')
            if d.get(bytes([_x ^ 83 for _x in [37, 54, 33, 48, 53, 52, 12, 32, 58, 52, 61]]).decode('utf-8')):
                _VERCFG_SIGN_CACHE[reg] = str(d['vercfg_sign'])
            if su:
                res = (lr or bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8'), rv or bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8'), su, gop_1, app_version)
                _VER_CACHE[reg] = (res, time.time())
                return res
        except Exception as e:
            print_error(f'[VERCONFIG] {e}')
        fallback = (bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8'), bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 63, 60, 52, 58, 61, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62, 124]]).decode('utf-8'), bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 53, 53, 62, 48, 60, 61, 61, 54, 48, 39, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8'), app_version or bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8'))
        _VER_CACHE[reg] = (fallback, time.time())
        return fallback

async def get_access_token(uid, password):
    url = bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 98, 99, 99, 99, 101, 100, 125, 48, 60, 61, 61, 54, 48, 39, 125, 52, 50, 33, 54, 61, 50, 125, 48, 60, 62, 124, 60, 50, 38, 39, 59, 124, 52, 38, 54, 32, 39, 124, 39, 60, 56, 54, 61, 124, 52, 33, 50, 61, 39]]).decode('utf-8')
    hdrs = {bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 99, 99, 99, 101, 100, 125, 48, 60, 61, 61, 54, 48, 39, 125, 52, 50, 33, 54, 61, 50, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [23, 50, 63, 37, 58, 56, 124, 97, 125, 98, 125, 99, 115, 123, 31, 58, 61, 38, 43, 104, 115, 6, 104, 115, 18, 61, 55, 33, 60, 58, 55, 115, 98, 97, 104, 115, 0, 30, 126, 20, 106, 106, 107, 17, 115, 17, 38, 58, 63, 55, 124, 0, 3, 98, 18, 125, 97, 98, 99, 107, 98, 97, 125, 99, 98, 101, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [52, 41, 58, 35, 127, 115, 55, 54, 53, 63, 50, 39, 54, 127, 115, 49, 33]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 61, 54, 48, 39, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [48, 63, 60, 32, 54]]).decode('utf-8')}
    data = {bytes([_x ^ 83 for _x in [38, 58, 55]]).decode('utf-8'): str(uid), bytes([_x ^ 83 for _x in [35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'): password, bytes([_x ^ 83 for _x in [33, 54, 32, 35, 60, 61, 32, 54, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 32, 54, 48, 33, 54, 39]]).decode('utf-8'): HEX_KEY, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 58, 55]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 99, 99, 99, 101, 100]]).decode('utf-8')}
    _BAN_CODES = {1013, 1014, 1015, 10013, 10014, 10015, 4026531857}
    _BAN_WORDS = (bytes([_x ^ 83 for _x in [49, 50, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 38, 32, 35, 54, 61, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [53, 33, 60, 41, 54, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [53, 33, 54, 54, 41, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [39, 54, 33, 62, 58, 61, 50, 39, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [49, 63, 60, 48, 56, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [55, 58, 32, 50, 49, 63, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [33, 54, 32, 39, 33, 58, 48, 39, 54, 55]]).decode('utf-8'))
    for attempt in range(5):
        try:
            r = await client.post(url, headers=hdrs, data=data)
            if r.status_code == 403:
                print_error(f'[BANNED] Account {uid} HTTP 403')
                return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
            if r.status_code == 200:
                j = r.json()
                oid = j.get(bytes([_x ^ 83 for _x in [60, 35, 54, 61, 12, 58, 55]]).decode('utf-8'))
                at = j.get(bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'))
                pf = j.get(bytes([_x ^ 83 for _x in [35, 63, 50, 39, 53, 60, 33, 62]]).decode('utf-8'), 4)
                if oid and at:
                    return (oid, at, pf)
                ec = j.get(bytes([_x ^ 83 for _x in [54, 33, 33, 60, 33, 12, 48, 60, 55, 54]]).decode('utf-8')) or j.get(bytes([_x ^ 83 for _x in [48, 60, 55, 54]]).decode('utf-8')) or j.get(bytes([_x ^ 83 for _x in [54, 33, 33, 61, 60]]).decode('utf-8'))
                em = str(j.get(bytes([_x ^ 83 for _x in [54, 33, 33, 60, 33, 12, 62, 54, 32, 32, 50, 52, 54]]).decode('utf-8')) or j.get(bytes([_x ^ 83 for _x in [62, 32, 52]]).decode('utf-8')) or '').lower()
                if ec in _BAN_CODES or any((w in em for w in _BAN_WORDS)):
                    print_error(f'[BANNED] Account {uid} banned/suspended (code={ec})')
                    return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
            if r.status_code == 429:
                await asyncio.sleep(2.0 * (attempt + 1) + random.uniform(0.5, 1.5))
                continue
        except Exception:
            pass
        await asyncio.sleep(random.uniform(0.3, 0.8))
    return None

async def parse_results(parsed):
    out = {}
    for r in parsed:
        fd = {bytes([_x ^ 83 for _x in [36, 58, 33, 54, 12, 39, 42, 35, 54]]).decode('utf-8'): r.wire_type}
        if r.wire_type in (bytes([_x ^ 83 for _x in [37, 50, 33, 58, 61, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 39, 33, 58, 61, 52]]).decode('utf-8'), bytes([_x ^ 83 for _x in [49, 42, 39, 54, 32]]).decode('utf-8')):
            fd['data'] = r.data
        elif r.wire_type == bytes([_x ^ 83 for _x in [63, 54, 61, 52, 39, 59, 12, 55, 54, 63, 58, 62, 58, 39, 54, 55]]).decode('utf-8'):
            fd['data'] = await parse_results(r.data.results)
        out[r.field] = fd
    return out

async def decode_protobuf(data):
    parsed = Parser().parse(data)
    return json.dumps(await parse_results(parsed))

def _manual_dict_to_pb(d):
    if not isinstance(d, dict):
        return d
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out[str(k)] = {bytes([_x ^ 83 for _x in [36, 58, 33, 54, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [63, 54, 61, 52, 39, 59, 12, 55, 54, 63, 58, 62, 58, 39, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): _manual_dict_to_pb(v)}
        elif isinstance(v, int):
            out[str(k)] = {bytes([_x ^ 83 for _x in [36, 58, 33, 54, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 50, 33, 58, 61, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): v}
        else:
            out[str(k)] = {bytes([_x ^ 83 for _x in [36, 58, 33, 54, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [32, 39, 33, 58, 61, 52]]).decode('utf-8'), bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): v}
    return out

def decode_protobuf_dict_safe(data):
    try:
        if isinstance(data, (bytes, bytearray, memoryview)):
            raw = bytes(data)
            hex_s = raw.hex()
        else:
            hex_s = str(data)
            raw = bytes.fromhex(hex_s)
        man = _decode_proto_manual(raw)
        if man:
            return _manual_dict_to_pb(man)
        parsed = Parser().parse(hex_s)
        return _recursive_dict(parsed)
    except Exception:
        try:
            hex_s = data.hex() if isinstance(data, (bytes, bytearray, memoryview)) else str(data)
            parsed = Parser().parse(hex_s)
            return _recursive_dict(parsed)
        except Exception:
            return {}

def _recursive_dict(results):
    out = {}
    for r in results:
        fd = {bytes([_x ^ 83 for _x in [36, 58, 33, 54, 12, 39, 42, 35, 54]]).decode('utf-8'): r.wire_type}
        if r.wire_type in (bytes([_x ^ 83 for _x in [37, 50, 33, 58, 61, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 39, 33, 58, 61, 52]]).decode('utf-8'), bytes([_x ^ 83 for _x in [49, 42, 39, 54, 32]]).decode('utf-8')):
            fd['data'] = r.data
        elif r.wire_type == bytes([_x ^ 83 for _x in [63, 54, 61, 52, 39, 59, 12, 55, 54, 63, 58, 62, 58, 39, 54, 55]]).decode('utf-8'):
            if hasattr(r.data, bytes([_x ^ 83 for _x in [33, 54, 32, 38, 63, 39, 32]]).decode('utf-8')):
                fd['data'] = _recursive_dict(r.data.results)
            elif isinstance(r.data, list):
                fd['data'] = _recursive_dict(r.data)
            else:
                fd['data'] = str(r.data)
        out[str(r.field)] = fd
    return out

def _decode_proto_manual(data):
    result = {}
    offset = 0
    data_len = len(data)
    while offset < data_len:
        header = 0
        shift = 0
        while offset < data_len:
            b = data[offset]
            offset += 1
            header |= (b & 127) << shift
            if not b & 128:
                break
            shift += 7
            if shift > 28:
                break
        if header == 0:
            break
        fn = header >> 3
        wt = header & 7
        if fn == 0:
            break
        if wt == 0:
            v = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                v |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
                if shift > 63:
                    break
            result[fn] = v
        elif wt == 2:
            length = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                length |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
                if shift > 28:
                    break
            if length > data_len - offset:
                break
            value = data[offset:offset + length]
            offset += length
            try:
                s = value.decode(bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8'))
                if s and all((31 < ord(c) < 127 or ord(c) in (9, 10, 13) for c in s)):
                    result[fn] = s
                else:
                    nested = _decode_proto_manual(value)
                    result[fn] = nested if nested else value.hex()
            except UnicodeDecodeError:
                nested = _decode_proto_manual(value)
                result[fn] = nested if nested else value.hex()
        elif wt == 5:
            offset += 4
        elif wt == 1:
            offset += 8
        else:
            break
    return result

def encode_varint(n):
    if n < 0:
        return b''
    out = bytearray()
    while True:
        b = n & 127
        n >>= 7
        if n:
            b |= 128
        out.append(b)
        if not n:
            break
    return bytes(out)

def build_proto(fields):
    parts = []
    for k, v in fields.items():
        if isinstance(v, dict):
            nested = build_proto(v)
            parts.append(encode_varint(k << 3 | 2) + encode_varint(len(nested)) + nested)
        elif isinstance(v, int):
            parts.append(encode_varint(k << 3 | 0) + encode_varint(v))
        elif isinstance(v, (str, bytes)):
            ev = v.encode() if isinstance(v, str) else v
            parts.append(encode_varint(k << 3 | 2) + encode_varint(len(ev)) + ev)
    return b''.join(parts)

def encrypt_api(plain_hex):
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(bytes.fromhex(plain_hex), AES.block_size)).hex()

def encrypt_api_bytes(plain_bytes):
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(plain_bytes, AES.block_size))
encrypt_aes = encrypt_api

def _pb_varint(fn, val):
    return encode_varint(fn << 3 | 0) + encode_varint(val)

def _pb_length(fn, val):
    enc = val.encode(bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) if isinstance(val, str) else val
    return encode_varint(fn << 3 | 2) + encode_varint(len(enc)) + enc

def create_proto(fields):
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(field, str):
            field = int(field)
        if isinstance(value, dict):
            packet.extend(_pb_length(field, bytes(create_proto(value))))
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    packet.extend(_pb_length(field, bytes(create_proto(item))))
                elif isinstance(item, str):
                    packet.extend(_pb_length(field, item))
                elif isinstance(item, (bytes, bytearray)):
                    packet.extend(_pb_length(field, bytes(item)))
                elif isinstance(item, bool):
                    packet.extend(_pb_varint(field, 1 if item else 0))
                elif isinstance(item, int):
                    packet.extend(_pb_varint(field, item))
        elif isinstance(value, bool):
            packet.extend(_pb_varint(field, 1 if value else 0))
        elif isinstance(value, int):
            packet.extend(_pb_varint(field, value))
        elif isinstance(value, str):
            packet.extend(_pb_length(field, value))
        elif isinstance(value, (bytes, bytearray)):
            packet.extend(_pb_length(field, bytes(value)))
    return bytes(packet)

def create_packet(Pk, N, K, V):
    if isinstance(K, str):
        K = bytes.fromhex(K) if len(K) == 32 else K.encode()
    if isinstance(V, str):
        V = bytes.fromhex(V) if len(V) == 32 else V.encode()
    PkEnc = AES.new(K, AES.MODE_CBC, V).encrypt(pad(bytes.fromhex(Pk), 16)).hex()
    L = len(PkEnc) // 2
    hexlen = hex(L)[2:]
    if len(hexlen) % 2 != 0:
        hexlen = bytes([_x ^ 83 for _x in [99]]).decode('utf-8') + hexlen
    pad_len = 12 - len(N) - len(hexlen)
    if pad_len < 0:
        pad_len = 0
    return bytes.fromhex(N + bytes([_x ^ 83 for _x in [99]]).decode('utf-8') * pad_len + hexlen + PkEnc)

def _sq_prefix(base, region='BD'):
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    if reg in (bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')):
        return base + bytes([_x ^ 83 for _x in [98, 106]]).decode('utf-8')
    if reg == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8'):
        return base + bytes([_x ^ 83 for _x in [98, 103]]).decode('utf-8')
    return base + bytes([_x ^ 83 for _x in [98, 102]]).decode('utf-8')
OB55_MAP_RESOURCES = [{1: 3, 2: 394}, {1: 4, 2: 391}, {1: 5, 2: 192}, {1: 29, 2: 204}, {1: 22, 2: 120}, {1: 14, 2: 175}, {1: 21}]

def create_team(key, iv, region='BD', game_version='1.132.21', mode=1, match_mode=1):
    region = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    cmd = _sq_prefix(bytes([_x ^ 83 for _x in [99, 102]]).decode('utf-8'), region)
    fields = {1: 1, 2: {2: bytes.fromhex(bytes([_x ^ 83 for _x in [99, 98]]).decode('utf-8')), 3: int(mode), 4: 3, 5: bytes([_x ^ 83 for _x in [54, 61]]).decode('utf-8'), 8: {1: bytes([_x ^ 83 for _x in [26, 23, 16, 96]]).decode('utf-8'), 2: 123, 3: region}, 9: 2, 10: bytes.fromhex(bytes([_x ^ 83 for _x in [99, 98, 99, 106, 99, 50, 99, 49, 98, 97, 98, 106, 97, 99, 97, 100, 97, 106]]).decode('utf-8')), 11: 1, 13: int(match_mode), 14: {1: bytes([_x ^ 83 for _x in [99, 107, 21, 17, 18, 96, 96, 17, 103, 17, 18, 17, 22, 97, 100, 106, 99, 97, 99, 102, 96, 106, 99, 96, 96, 96, 96, 96, 99, 99, 99, 99, 99, 99, 106, 100, 99, 99, 99, 102, 99, 99, 106, 97, 99, 99, 102, 21, 100, 97, 101, 106, 100, 22, 17, 97, 98, 96, 103, 23, 16, 17, 17, 97, 103, 101, 100, 101, 97, 102, 98, 103, 97, 97, 99, 98, 99, 103, 99, 54, 96, 107, 54, 107, 103, 107, 55, 48, 99, 54, 100, 103, 107, 48, 96, 53, 101, 50, 50, 99, 103, 55, 107, 98, 99, 99, 99, 99, 99, 99, 53, 53, 98, 98, 98, 96, 99, 106, 99, 55, 48, 50, 48, 53, 50, 98, 101, 55]]).decode('utf-8'), 2: 478, 3: bytes([_x ^ 83 for _x in [100, 54, 102, 107, 102, 55, 102, 102]]).decode('utf-8'), 4: bytes([_x ^ 83 for _x in [42, 8, 9, 14]]).decode('utf-8'), 6: 12, 7: bytes([_x ^ 83 for _x in [98, 102, 101, 107, 101, 101, 100, 100, 100, 96, 102, 50, 100, 102, 99, 101, 98, 99, 98, 48]]).decode('utf-8'), 8: str(game_version), 9: 3, 10: 1, 11: bytes([_x ^ 83 for _x in [99, 96, 101, 97, 101, 97, 102, 96, 102, 98, 96, 101, 96, 100, 100, 102, 103, 98, 100, 103]]).decode('utf-8')}, 19: 329, 21: bytes.fromhex(bytes([_x ^ 83 for _x in [96, 100, 103, 53, 102, 97, 98, 106, 102, 102]]).decode('utf-8')), 24: OB55_MAP_RESOURCES, 27: bytes([_x ^ 83 for _x in [50, 12, 101, 102, 96, 103, 103, 107, 106, 107, 100, 96, 99, 101, 102, 106, 99, 101, 96, 101, 97]]).decode('utf-8')}}
    return create_packet(create_proto(fields).hex(), cmd, key, iv)

def team_fresh(account_id, key, iv, region='BD'):
    cmd = _sq_prefix(bytes([_x ^ 83 for _x in [99, 102]]).decode('utf-8'), region)
    return create_packet(create_proto({1: 72, 2: {1: int(account_id)}}).hex(), cmd, key, iv)

def invite_player_in_team(target_uid, key, iv, region='BD'):
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    return create_packet(create_proto({1: 2, 2: {1: int(target_uid), 2: reg, 4: 1}}).hex(), _sq_prefix(bytes([_x ^ 83 for _x in [99, 102]]).decode('utf-8'), region), key, iv)

def accept_team_invite(target_uid, group_id, key, iv, region='BD', game_version='1.132.21'):
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    fields = {1: 4, 2: {1: int(target_uid), 3: int(target_uid), 4: bytes.fromhex(bytes([_x ^ 83 for _x in [99, 98, 99, 100, 99, 106, 99, 50, 99, 49, 98, 97, 99, 53, 98, 106, 97, 99, 97, 100, 97, 106]]).decode('utf-8')), 8: 1, 9: {1: bytes([_x ^ 83 for _x in [99, 107, 21, 17, 18, 96, 96, 17, 99, 102, 97, 97, 99, 102, 97, 99, 99, 97, 99, 103, 98, 17, 99, 97, 97, 97, 97, 97, 99, 99, 99, 100, 99, 99, 99, 16, 99, 99, 99, 98, 99, 99, 99, 103, 99, 99, 99, 102, 103, 100, 22, 97, 101, 102, 18, 22, 98, 99, 107, 99, 100, 100, 106, 102, 103, 101, 100, 101, 97, 102, 98, 103, 98, 98, 99, 98, 99, 103, 99, 100, 101, 53, 50, 97, 54, 107, 100, 100, 99, 54, 100, 103, 107, 48, 96, 53, 101, 50, 101, 107, 54, 55, 100, 102, 99, 99, 99, 99, 99, 99, 53, 53, 99, 107, 99, 107, 99, 102, 99, 99, 48, 50, 48, 53, 50, 98, 101, 55]]).decode('utf-8'), 2: 235, 3: {14: 80, 11: 86}, 4: bytes([_x ^ 83 for _x in [40, 10, 15, 1]]).decode('utf-8'), 6: 13, 7: {2: 4}, 8: str(game_version or bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8')), 9: 2, 10: 1, 11: bytes([_x ^ 83 for _x in [99, 96, 101, 97, 101, 97, 102, 96, 102, 98]]).decode('utf-8')}, 10: str(group_id), 11: {bytes([_x ^ 83 for _x in [98]]).decode('utf-8'): bytes([_x ^ 83 for _x in [26, 23, 16, 96]]).decode('utf-8'), bytes([_x ^ 83 for _x in [97]]).decode('utf-8'): 107, bytes([_x ^ 83 for _x in [96]]).decode('utf-8'): reg}, 13: bytes([_x ^ 83 for _x in [54, 61]]).decode('utf-8'), 16: bytes([_x ^ 83 for _x in [96, 100, 103, 53, 102, 97, 98, 106]]).decode('utf-8'), 20: {1: 21}, 23: bytes([_x ^ 83 for _x in [50, 12, 101, 102, 96, 103, 103, 107, 106, 107, 100, 96, 99, 101, 102, 106, 99, 101, 96, 101, 97]]).decode('utf-8'), 24: bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 55, 63, 126, 32, 52, 126, 35, 33, 60, 55, 38, 48, 39, 58, 60, 61, 125, 53, 33, 54, 54, 53, 58, 33, 54, 62, 60, 49, 58, 63, 54, 125, 48, 60, 62, 124]]).decode('utf-8'), 27: {1: 2, 2: 4}}}
    return create_packet(create_proto(fields).hex(), _sq_prefix(bytes([_x ^ 83 for _x in [99, 102]]).decode('utf-8'), region), key, iv)

def start_match_team(account_id, key, iv, region='BD', mode=1, match_mode=1):
    cmd = _sq_prefix(bytes([_x ^ 83 for _x in [99, 102]]).decode('utf-8'), region)
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    fields = {1: 9, 2: {1: int(account_id), 3: int(mode), 4: 3, 7: {1: bytes([_x ^ 83 for _x in [26, 23, 16, 96]]).decode('utf-8'), 2: 410, 3: reg}, 8: int(match_mode), 13: int(match_mode), 14: int(match_mode)}}
    return create_packet(create_proto(fields).hex(), cmd, key, iv)

def ready_for_game(uid, key, iv, region='BD'):
    cmd = _sq_prefix(bytes([_x ^ 83 for _x in [99, 102]]).decode('utf-8'), region)
    return create_packet(create_proto({1: 15, 2: {1: int(uid), 2: 1}}).hex(), cmd, key, iv)
REGION_PROFILES: Dict[str, Dict[str, Any]] = {bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8'): {bytes([_x ^ 83 for _x in [35, 56, 52, 12, 61, 50, 62, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [48, 60, 62, 125, 52, 50, 33, 54, 61, 50, 125, 52, 50, 62, 54, 125, 53, 53, 58]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 35, 56, 12, 59, 50, 32, 59]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 55, 106, 55, 103, 48, 98, 100, 103, 54, 99, 103, 100, 97, 55, 96, 103, 49, 100, 53, 55, 96, 103, 49, 55, 102, 106, 97, 103, 49, 48, 106]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 35, 35, 12, 55, 58, 33]]).decode('utf-8'): bytes([_x ^ 83 for _x in [124, 55, 50, 39, 50, 124, 50, 35, 35, 124, 45, 45, 28, 63, 25, 62, 26, 4, 126, 10, 41, 63, 126, 103, 103, 43, 97, 4, 61, 25, 3, 103, 29, 36, 110, 110, 124, 48, 60, 62, 125, 52, 50, 33, 54, 61, 50, 125, 52, 50, 62, 54, 125, 53, 53, 58, 126, 12, 54, 23, 56, 12, 35, 2, 2, 30, 58, 21, 56, 98, 10, 6, 54, 34, 36, 25, 17, 37, 2, 110, 110]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 58, 49, 12, 50, 33, 48, 59]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 33, 62, 101, 103]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 58, 49, 12, 53, 58, 54, 63, 55, 12, 100, 96]]).decode('utf-8'): 3, bytes([_x ^ 83 for _x in [63, 58, 49, 12, 53, 58, 54, 63, 55, 12, 100, 101]]).decode('utf-8'): 3, bytes([_x ^ 83 for _x in [48, 35, 38, 12, 50, 33, 48, 59, 12, 53, 58, 54, 63, 55, 12, 107, 98]]).decode('utf-8'): bytes([_x ^ 83 for _x in [101, 103]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 35, 38, 12, 55, 54, 39, 50, 58, 63, 32]]).decode('utf-8'): bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103, 115, 21, 3, 115, 18, 0, 26, 30, 23, 115, 18, 22, 0, 115, 47, 115, 97, 97, 99, 99, 115, 47, 115, 107]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 36]]).decode('utf-8'): 2340, bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 59]]).decode('utf-8'): 1080, bytes([_x ^ 83 for _x in [55, 35, 58]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 106, 102]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 54, 62, 12, 53, 58, 54, 63, 55, 12, 98, 101]]).decode('utf-8'): 5586, bytes([_x ^ 83 for _x in [52, 35, 38, 12, 33, 54, 61, 55, 54, 33, 54, 33]]).decode('utf-8'): bytes([_x ^ 83 for _x in [30, 50, 63, 58, 126, 20, 102, 100, 115, 30, 16, 97]]).decode('utf-8'), bytes([_x ^ 83 for _x in [52, 35, 38, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [28, 35, 54, 61, 20, 31, 115, 22, 0, 115, 96, 125, 97, 115, 37, 98, 125, 33, 96, 107, 35, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 60, 55, 54, 63]]).decode('utf-8'): bytes([_x ^ 83 for _x in [32, 50, 62, 32, 38, 61, 52, 115, 0, 30, 126, 18, 98, 102, 102, 21]]).decode('utf-8'), bytes([_x ^ 83 for _x in [60, 32, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 103, 115, 124, 115, 18, 3, 26, 126, 96, 103, 115, 123, 6, 3, 98, 18, 125, 97, 96, 98, 99, 99, 102, 125, 99, 99, 100, 124, 22, 98, 102, 101, 17, 11, 11, 0, 101, 18, 10, 23, 103, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 50, 33, 33, 58, 54, 33]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 58, 33, 39, 54, 63]]).decode('utf-8'), bytes([_x ^ 83 for _x in [61, 54, 39, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [16, 50, 33, 33, 58, 54, 33, 23, 50, 39, 50, 29, 54, 39, 36, 60, 33, 56]]).decode('utf-8'), bytes([_x ^ 83 for _x in [61, 54, 39, 12, 50, 35, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 58, 33, 39, 54, 63]]).decode('utf-8'), bytes([_x ^ 83 for _x in [61, 54, 39, 12, 52, 54, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [103, 20]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 58, 39, 42]]).decode('utf-8'): bytes([_x ^ 83 for _x in [16, 60, 58, 62, 49, 50, 39, 60, 33, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 39, 50, 39, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [7, 29]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61, 12, 48, 60, 55, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 106, 98, 97, 98, 97, 101, 106]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 54, 62, 60, 33, 42, 12, 32, 58, 52, 12, 106, 103]]).decode('utf-8'): bytes([_x ^ 83 for _x in [24, 34, 32, 27, 7, 102, 103, 57, 28, 29, 101, 49, 43, 26, 7, 62, 63, 33, 1, 42, 28, 33, 11, 4, 17, 34, 24, 34, 9, 103, 17, 60, 34, 3, 41, 7, 124, 62, 59, 39, 33, 58, 18, 53, 1, 39, 97, 55, 39, 100, 52, 16, 107, 35, 61, 18, 25, 53, 57, 98, 98, 50, 63, 48, 22, 6, 18, 102, 32, 23, 107, 17, 32, 59, 0, 10, 2, 59, 43, 11, 7, 106, 1, 21, 62, 6, 101, 10, 41, 48, 26, 98, 21, 24, 24, 103, 30, 36, 43, 25, 48, 21, 103, 120, 56, 37, 54, 63, 3, 23, 98, 27]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 39, 60, 33, 50, 52, 54, 12, 106, 102]]).decode('utf-8'): 111207, bytes([_x ^ 83 for _x in [59, 60, 39, 53, 58, 43, 12, 98, 99, 101]]).decode('utf-8'): bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 55, 63, 126, 39, 50, 39, 50, 125, 53, 33, 54, 54, 53, 58, 33, 54, 58, 61, 55, 125, 58, 61, 124, 63, 58, 37, 54, 124, 18, 17, 27, 60, 39, 6, 35, 55, 50, 39, 54, 32, 124, 47, 59, 39, 39, 35, 32, 105, 124, 124, 48, 60, 33, 54, 126, 39, 50, 39, 50, 125, 53, 33, 54, 54, 53, 58, 33, 54, 58, 61, 55, 125, 58, 61, 124, 63, 58, 37, 54, 124, 18, 17, 27, 60, 39, 6, 35, 55, 50, 39, 54, 32, 124, 47, 55, 53, 53, 106, 103, 98, 55, 103, 98, 54, 101, 54, 96, 50, 106, 54, 100, 101, 53, 99, 102, 54, 55, 100, 98, 53, 55, 48, 107, 55, 107, 100]]).decode('utf-8'), bytes([_x ^ 83 for _x in [59, 60, 39, 53, 58, 43, 12, 59, 50, 32, 59, 12, 98, 99, 100]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 125, 101, 98, 101, 107, 101, 97, 97, 54, 99, 107, 101, 107, 55, 55, 49, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 99]]).decode('utf-8'): 108009, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 98]]).decode('utf-8'): 3859, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 97]]).decode('utf-8'): 5023, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 103]]).decode('utf-8'): 3987, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 102]]).decode('utf-8'): 108009, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 101]]).decode('utf-8'): 3987, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 100]]).decode('utf-8'): 108009, bytes([_x ^ 83 for _x in [53, 58, 54, 63, 55, 12, 100, 99]]).decode('utf-8'): 4, bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61, 12, 48, 60, 55, 54, 12, 97, 101]]).decode('utf-8'): bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [53, 58, 54, 63, 55, 12, 98, 99, 103]]).decode('utf-8'): 11921, bytes([_x ^ 83 for _x in [55, 54, 53, 50, 38, 63, 39, 12, 48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 125, 98, 96, 103, 125, 98, 103]]).decode('utf-8'), bytes([_x ^ 83 for _x in [35, 63, 50, 42, 12, 35, 56, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [48, 60, 62, 125, 52, 50, 33, 54, 61, 50, 125, 52, 50, 62, 54, 125, 53, 53, 58]]).decode('utf-8')}, bytes([_x ^ 83 for _x in [23, 22, 21, 18, 6, 31, 7]]).decode('utf-8'): {bytes([_x ^ 83 for _x in [35, 56, 52, 12, 61, 50, 62, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [48, 60, 62, 125, 55, 39, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 39, 59]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 35, 56, 12, 59, 50, 32, 59]]).decode('utf-8'): bytes([_x ^ 83 for _x in [49, 107, 54, 99, 48, 55, 102, 54, 97, 106, 102, 54, 54, 54, 103, 97, 53, 102, 107, 101, 99, 55, 96, 48, 107, 101, 54, 103, 107, 96, 55, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 35, 35, 12, 55, 58, 33]]).decode('utf-8'): bytes([_x ^ 83 for _x in [124, 55, 50, 39, 50, 124, 50, 35, 35, 124, 45, 45, 42, 18, 16, 32, 5, 107, 2, 28, 56, 106, 28, 54, 43, 52, 50, 57, 4, 2, 3, 96, 99, 18, 110, 110, 124, 48, 60, 62, 125, 55, 39, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 39, 59, 126, 17, 58, 12, 36, 3, 5, 33, 33, 59, 10, 30, 97, 61, 10, 61, 48, 48, 97, 106, 34, 100, 2, 110, 110]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 58, 49, 12, 50, 33, 48, 59]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 33, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [63, 58, 49, 12, 53, 58, 54, 63, 55, 12, 100, 96]]).decode('utf-8'): 2, bytes([_x ^ 83 for _x in [63, 58, 49, 12, 53, 58, 54, 63, 55, 12, 100, 101]]).decode('utf-8'): 1, bytes([_x ^ 83 for _x in [48, 35, 38, 12, 50, 33, 48, 59, 12, 53, 58, 54, 63, 55, 12, 107, 98]]).decode('utf-8'): bytes([_x ^ 83 for _x in [96, 97]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 35, 38, 12, 55, 54, 39, 50, 58, 63, 32]]).decode('utf-8'): bytes([_x ^ 83 for _x in [18, 1, 30, 37, 100, 115, 5, 21, 3, 37, 96, 115, 29, 22, 28, 29, 115, 47, 115, 97, 99, 99, 97, 115, 47, 115, 107]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 36]]).decode('utf-8'): 1672, bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 59]]).decode('utf-8'): 750, bytes([_x ^ 83 for _x in [55, 35, 58]]).decode('utf-8'): bytes([_x ^ 83 for _x in [96, 96, 107]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 54, 62, 12, 53, 58, 54, 63, 55, 12, 98, 101]]).decode('utf-8'): 3702, bytes([_x ^ 83 for _x in [52, 35, 38, 12, 33, 54, 61, 55, 54, 33, 54, 33]]).decode('utf-8'): bytes([_x ^ 83 for _x in [30, 50, 63, 58, 126, 20, 102, 97]]).decode('utf-8'), bytes([_x ^ 83 for _x in [52, 35, 38, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [28, 35, 54, 61, 20, 31, 115, 22, 0, 115, 96, 125, 97, 115, 37, 98, 125, 33, 96, 107, 35, 98, 126, 99, 98, 49, 54, 39, 99, 126, 62, 49, 32, 97, 37, 103, 98, 12, 99, 125, 101, 55, 97, 99, 54, 48, 99, 103, 98, 54, 102, 98, 49, 97, 53, 97, 55, 97, 102, 55, 53, 48, 97, 101, 102, 102, 107, 101, 54, 49, 54, 107]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 60, 55, 54, 63]]).decode('utf-8'): bytes([_x ^ 83 for _x in [32, 50, 62, 32, 38, 61, 52, 115, 0, 30, 126, 22, 98, 96, 102, 21]]).decode('utf-8'), bytes([_x ^ 83 for _x in [60, 32, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 103, 115, 124, 115, 18, 3, 26, 126, 96, 103, 115, 123, 6, 3, 98, 18, 125, 97, 96, 98, 99, 99, 102, 125, 99, 99, 100, 124, 22, 98, 96, 102, 21, 11, 11, 0, 22, 22, 9, 22, 97, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 50, 33, 33, 58, 54, 33]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 58, 33, 39, 54, 63]]).decode('utf-8'), bytes([_x ^ 83 for _x in [61, 54, 39, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [16, 50, 33, 33, 58, 54, 33, 23, 50, 39, 50, 29, 54, 39, 36, 60, 33, 56]]).decode('utf-8'), bytes([_x ^ 83 for _x in [61, 54, 39, 12, 50, 35, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 58, 33, 39, 54, 63]]).decode('utf-8'), bytes([_x ^ 83 for _x in [61, 54, 39, 12, 52, 54, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [16, 54, 63, 63, 38, 63, 50, 33]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 58, 39, 42]]).decode('utf-8'): bytes([_x ^ 83 for _x in [24, 59, 38, 63, 61, 50]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 39, 50, 39, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61, 12, 48, 60, 55, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 106, 98, 97, 98, 97, 97, 106]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 54, 62, 60, 33, 42, 12, 32, 58, 52, 12, 106, 103]]).decode('utf-8'): bytes([_x ^ 83 for _x in [24, 34, 32, 27, 7, 96, 10, 54, 34, 60, 96, 1, 31, 1, 63, 107, 54, 53, 29, 58, 31, 96, 50, 31, 124, 98, 0, 27, 36, 63, 0, 33, 39, 24, 99, 23, 36, 29, 18, 34, 55, 56, 29, 17, 2, 41, 100, 99, 7, 54, 5, 42, 120, 58, 48, 50, 26, 36, 38, 1, 96, 6, 24, 103, 49, 101, 102, 6, 53, 96, 26, 20, 102, 43, 17, 21, 22, 37, 99, 38, 38, 120, 57, 2, 9, 26, 120, 33, 28, 10, 16, 62, 29, 16, 32, 11, 57, 25, 7, 103, 2, 48, 9, 50, 10, 52, 60, 50, 50, 6, 20, 20]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 39, 60, 33, 50, 52, 54, 12, 106, 102]]).decode('utf-8'): 111107, bytes([_x ^ 83 for _x in [59, 60, 39, 53, 58, 43, 12, 98, 99, 101]]).decode('utf-8'): bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 55, 63, 126, 49, 32, 125, 52, 52, 35, 60, 63, 50, 33, 49, 54, 50, 33, 125, 48, 60, 62, 124, 63, 58, 37, 54, 124, 18, 17, 27, 60, 39, 6, 35, 55, 50, 39, 54, 32, 124, 47, 59, 39, 39, 35, 32, 105, 124, 124, 48, 60, 33, 54, 126, 49, 32, 125, 52, 52, 35, 60, 63, 50, 33, 49, 54, 50, 33, 125, 48, 60, 62, 124, 63, 58, 37, 54, 124, 18, 17, 27, 60, 39, 6, 35, 55, 50, 39, 54, 32, 124, 47, 101, 49, 97, 99, 100, 107, 55, 49, 106, 55, 97, 97, 55, 55, 106, 107, 53, 107, 54, 106, 96, 107, 101, 50, 96, 106, 50, 53, 107, 103, 101, 97]]).decode('utf-8'), bytes([_x ^ 83 for _x in [59, 60, 39, 53, 58, 43, 12, 59, 50, 32, 59, 12, 98, 99, 100]]).decode('utf-8'): bytes([_x ^ 83 for _x in [48, 107, 54, 103, 98, 49, 100, 50, 106, 96, 53, 99, 97, 55, 102, 101, 54, 98, 50, 106, 103, 48, 100, 49, 107, 97, 99, 96, 53, 102, 55, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 99]]).decode('utf-8'): 52037, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 98]]).decode('utf-8'): 5355, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 97]]).decode('utf-8'): 3723, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 103]]).decode('utf-8'): 5483, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 102]]).decode('utf-8'): 52037, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 101]]).decode('utf-8'): 5483, bytes([_x ^ 83 for _x in [62, 54, 62, 12, 101, 100]]).decode('utf-8'): 52037, bytes([_x ^ 83 for _x in [53, 58, 54, 63, 55, 12, 100, 99]]).decode('utf-8'): 2, bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61, 12, 48, 60, 55, 54, 12, 97, 101]]).decode('utf-8'): bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [53, 58, 54, 63, 55, 12, 98, 99, 103]]).decode('utf-8'): 53792, bytes([_x ^ 83 for _x in [55, 54, 53, 50, 38, 63, 39, 12, 48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [35, 63, 50, 42, 12, 35, 56, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [48, 60, 62, 125, 55, 39, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 39, 59]]).decode('utf-8')}}

def _get_region_profile(region: str) -> Dict[str, Any]:
    return REGION_PROFILES.get((region or bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8')).upper(), REGION_PROFILES['DEFAULT'])

def get_app_version(region: str='ID') -> str:
    prof = _get_region_profile(region)
    try:
        return play_scraper(prof['play_pkg']).get(bytes([_x ^ 83 for _x in [37, 54, 33, 32, 58, 60, 61]]).decode('utf-8')) or prof['default_client_version']
    except Exception:
        return prof['default_client_version']
_BRR_14_1 = bytes([_x ^ 83 for _x in [99, 107, 107, 17, 107, 97, 96, 21, 102, 22, 18, 23, 18, 101, 98, 22, 99, 97, 99, 98, 99, 98, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 98, 96, 99, 99, 99, 97, 99, 99, 98, 98, 99, 99, 99, 98, 103, 21, 100, 96, 97, 107, 17, 101, 99, 21, 99, 99, 99, 99, 99, 99, 103, 101, 100, 101, 97, 102, 98, 103, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 53, 53, 99, 99, 99, 99, 99, 99, 99, 99, 48, 50, 48, 53, 50, 98, 101, 55]]).decode('utf-8')
_BRR_14_3 = '7e585b531407064e5c060f5c545605510454060e0f565a0855000f5700035a530501545107070f061109074b7d5c47424e1e061e091f1409034b0651787401576e46627e7d644e407464567f730e770f637c047f7f051506447b5a645670557f4279637f76515773704f597657585a5b565764410b115e59594c1e647e1a714642094a606a66470644425348544360134b7f4e400f6f7d705d426a1e410e0a150701447c7d404954417d7c43047e42537d64797c07467f780c5c6e0e797e0b140e4a460f6618536265196d0f7241625c4453437e5d4e1d7819574e44790c14044b1d704a5c70461740565e78586c404f455a5a03070f634e0640517f0a1b084b734f02707b5b4f79080300447a664575624c725b7d5552565b5c02051506004d060f475f4e737f7d5f0c677342414c7066536701705f70615d4c510f1b054b701a0652646507764e1d055e055f600257431957057013771c61070b150644504e7f50407c6e770763610345696871036442551d4b4c007f74720b1404064e49710113505e4479517a405363634a434207004e78014d5f784f700a15024a59444b5f7f5e5f5c774554435f1362705041547c6641190b6c6c4005'
_BRR_14_7 = bytes([_x ^ 83 for _x in [98, 48, 99, 100, 103, 103, 103, 49, 103, 97, 99, 102, 99, 102, 99, 102, 99, 102, 99, 100, 98, 101, 98, 48, 101, 97, 100, 53, 100, 98, 101, 96, 100, 96, 101, 106, 100, 49, 102, 53, 102, 103, 100, 98, 102, 99, 102, 96, 102, 103, 102, 96]]).decode('utf-8')
_BRR_14_11 = 'bbSQ68RnTqvPAtV2KyoVlUpGpMXJXdsTiFVIfJ+7BSOgmZQUjUvIfl0abSNF8A1HaobXTtLCKIlke271rUesYIqWs6tBxcqptWSENyp+OpIiHEebgPPkp8mJfTKx7/xyTOd5+r5nUtDiWOsvk4x70kFRzYYsXslFyxgcs7i+Gd8pistEh4oIKBhK/pqObAPonP2MRfykXVlwr2aqYNWaiKvwg160yg5QMrxBhKPEktDUEREOLOOqTn7BgyPCchOSmO3O8665pTjHzZx4wKV+Hz7KcuPNqZMWBrsFwcw8/eACZfvSWDZKhXivvchspGQatFjdQV83z+czsP+ALOPx2Rvf1Yw1LAp5PgOw2clCOQ9hOxyyv8mq4RDK1cJDGOT/L8xrv08eZpExjA7g5P6uf0B8To3U8sKTKHevbdoRAC/lUfWL9PaS6jLp9cN9VLgpe1/xpLkc8dw9X4PpGswKOeeuR2Vm8oX15lhOWj3oLMfzgXssimHxrAQrRG/nHre5Nn4cXhnA/MAG3SrDErspw+lquHeq4ZGjUpxo+fjKk2SymcYgAO2RW0IsyV9b9vJ5j771OZd2PJs05ThGtVgFA/hWg/tAmYv5S0y4y52b1AOiaqtkmp6HNjguqYIaE90v5uOmlBOBeMwMD/Lb3mRs9vQRTZNxN3nsQ/2FZwMbt52n3pUNmSvfLyacmJ1nZy2LDTIXAbRXgk561x4='

def jxe_br_create_team(key, iv, game_version='1.132.21', region='BD'):
    reg = str(region or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
    fields = {1: 1, 2: {2: bytes.fromhex(bytes([_x ^ 83 for _x in [99, 98]]).decode('utf-8')), 3: 1, 4: 3, 5: bytes([_x ^ 83 for _x in [54, 61]]).decode('utf-8'), 8: [{1: bytes([_x ^ 83 for _x in [26, 23, 16, 97]]).decode('utf-8'), 3: reg}, {1: bytes([_x ^ 83 for _x in [26, 23, 16, 96]]).decode('utf-8'), 3: reg}, {1: bytes([_x ^ 83 for _x in [26, 23, 16, 98]]).decode('utf-8'), 3: reg}], 9: 2, 10: bytes.fromhex(bytes([_x ^ 83 for _x in [99, 98, 99, 106, 99, 50, 99, 49, 98, 97, 98, 106, 97, 99, 97, 100, 97, 106]]).decode('utf-8')), 11: 1, 13: 1, 14: {1: _BRR_14_1, 2: 181, 3: bytes.fromhex(_BRR_14_3), 4: bytes([_x ^ 83 for _x in [37, 10, 10, 14]]).decode('utf-8'), 6: 12, 7: bytes.fromhex(_BRR_14_7), 8: str(game_version or bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8')), 9: 6, 10: 1, 11: b'\x03' + _BRR_14_11.encode()}, 19: 329, 21: bytes.fromhex(bytes([_x ^ 83 for _x in [96, 100, 103, 53, 102, 97, 98, 106, 102, 102]]).decode('utf-8')), 24: OB55_MAP_RESOURCES}}
    return jxe_br_create_packet(jxe_br_create_proto(fields).hex(), _jxe_br_prefix(reg), key, iv)

def jxe_br_create_proto(fields):
    return create_proto(fields)

def jxe_br_create_packet(hex_data, prefix, key, iv):
    return create_packet(hex_data, prefix, key, iv)

def _jxe_br_prefix(region='BD'):
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    if reg == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8'):
        return bytes([_x ^ 83 for _x in [99, 102, 98, 103]]).decode('utf-8')
    if reg == bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8'):
        return bytes([_x ^ 83 for _x in [99, 102, 98, 106]]).decode('utf-8')
    return bytes([_x ^ 83 for _x in [99, 102, 98, 102]]).decode('utf-8')

def jxe_br_join_match(account_id, group_id, key, iv, region='BD', game_version='1.132.21'):
    reg = str(region or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
    fields = {1: 4, 2: {1: int(account_id), 3: int(account_id), 4: bytes.fromhex(bytes([_x ^ 83 for _x in [99, 98, 99, 100, 99, 106, 99, 50, 99, 49, 98, 97, 99, 53, 98, 106, 97, 99, 97, 100, 97, 106]]).decode('utf-8')), 8: 1, 9: {1: bytes([_x ^ 83 for _x in [99, 107, 21, 17, 18, 96, 96, 17, 99, 102, 97, 97, 99, 102, 97, 99, 99, 97, 99, 103, 98, 17, 99, 97, 97, 97, 97, 97, 99, 99, 99, 100, 99, 99, 99, 16, 99, 99, 99, 98, 99, 99, 99, 103, 99, 99, 99, 102, 103, 100, 22, 97, 101, 102, 18, 22, 98, 99, 107, 99, 100, 100, 106, 102, 103, 101, 100, 101, 97, 102, 98, 103, 98, 98, 99, 98, 99, 103, 99, 100, 101, 53, 50, 97, 54, 107, 100, 100, 99, 54, 100, 103, 107, 48, 96, 53, 101, 50, 101, 107, 54, 55, 100, 102, 99, 99, 99, 99, 99, 99, 53, 53, 99, 107, 99, 107, 99, 102, 99, 99, 48, 50, 48, 53, 50, 98, 101, 55]]).decode('utf-8'), 2: 235, 3: {14: 80, 11: 86}, 4: bytes([_x ^ 83 for _x in [40, 10, 15, 1]]).decode('utf-8'), 6: 13, 7: {2: 4}, 8: str(game_version), 9: 2, 10: 1, 11: bytes([_x ^ 83 for _x in [99, 96, 101, 97, 101, 97, 102, 96, 102, 98]]).decode('utf-8')}, 10: str(group_id), 11: {1: bytes([_x ^ 83 for _x in [26, 23, 16, 96]]).decode('utf-8'), 2: 107, 3: reg}, 13: bytes([_x ^ 83 for _x in [54, 61]]).decode('utf-8'), 16: bytes([_x ^ 83 for _x in [96, 100, 103, 53, 102, 97, 98, 106]]).decode('utf-8'), 20: {1: 21}, 23: bytes([_x ^ 83 for _x in [50, 12, 101, 102, 96, 103, 103, 107, 106, 107, 100, 96, 99, 101, 102, 106, 99, 101, 96, 101, 97]]).decode('utf-8'), 24: bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 55, 63, 126, 32, 52, 126, 35, 33, 60, 55, 38, 48, 39, 58, 60, 61, 125, 53, 33, 54, 54, 53, 58, 33, 54, 62, 60, 49, 58, 63, 54, 125, 48, 60, 62, 124]]).decode('utf-8'), 27: {1: 2, 2: 4}}}
    return jxe_br_create_packet(jxe_br_create_proto(fields).hex(), _jxe_br_prefix(reg), key, iv)

def jxe_br_start_match(account_id, key, iv, region='BD'):
    reg = str(region or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
    fields = {1: 9, 2: {1: int(account_id), 7: {1: bytes([_x ^ 83 for _x in [26, 23, 16, 96]]).decode('utf-8'), 2: 410, 3: reg}}}
    return jxe_br_create_packet(jxe_br_create_proto(fields).hex(), _jxe_br_prefix(reg), key, iv)

def jxe_br_get_team(account_id, key, iv):
    return jxe_br_create_packet(jxe_br_create_proto({1: 72, 2: {1: int(account_id)}}).hex(), bytes([_x ^ 83 for _x in [99, 102, 98, 102]]).decode('utf-8'), key, iv)
KaWsAr_create_team = jxe_br_create_team
KaWsAr_create_proto = jxe_br_create_proto
KaWsAr_create_packet = jxe_br_create_packet
_KaWsAr_br_prefix = _jxe_br_prefix
KaWsAr_join_match = jxe_br_join_match
KaWsAr_start_match = jxe_br_start_match
KaWsAr_get_team = jxe_br_get_team
_REAL_CLIENT_PROFILE = {8: bytes([_x ^ 83 for _x in [18, 61, 55, 33, 60, 58, 55, 115, 28, 0, 115, 98, 103, 115, 124, 115, 18, 3, 26, 126, 96, 103, 115, 123, 6, 3, 98, 18, 125, 97, 96, 98, 99, 99, 102, 125, 99, 99, 100, 124, 22, 98, 96, 102, 21, 11, 11, 0, 22, 22, 9, 22, 97, 122]]).decode('utf-8'), 9: bytes([_x ^ 83 for _x in [27, 50, 61, 55, 59, 54, 63, 55]]).decode('utf-8'), 12: 1672, 13: 750, 14: bytes([_x ^ 83 for _x in [96, 96, 107]]).decode('utf-8'), 15: bytes([_x ^ 83 for _x in [18, 1, 30, 37, 100, 115, 5, 21, 3, 37, 96, 115, 29, 22, 28, 29, 115, 47, 115, 97, 99, 99, 97, 115, 47, 115, 107]]).decode('utf-8'), 16: 3702, 17: bytes([_x ^ 83 for _x in [30, 50, 63, 58, 126, 20, 102, 97]]).decode('utf-8'), 18: bytes([_x ^ 83 for _x in [28, 35, 54, 61, 20, 31, 115, 22, 0, 115, 96, 125, 97, 115, 37, 98, 125, 33, 96, 107, 35, 98, 126, 99, 98, 49, 54, 39, 99, 126, 62, 49, 32, 97, 37, 103, 98, 12, 99, 125, 101, 55, 97, 99, 54, 48, 99, 103, 98, 54, 102, 98, 49, 97, 53, 97, 55, 97, 102, 55, 53, 48, 97, 101, 102, 102, 107, 101, 54, 49, 54, 107]]).decode('utf-8'), 24: bytes([_x ^ 83 for _x in [27, 50, 61, 55, 59, 54, 63, 55]]).decode('utf-8'), 25: bytes([_x ^ 83 for _x in [32, 50, 62, 32, 38, 61, 52, 115, 0, 30, 126, 22, 98, 96, 102, 21]]).decode('utf-8'), 57: bytes([_x ^ 83 for _x in [100, 103, 97, 107, 49, 97, 102, 96, 55, 54, 53, 48, 98, 101, 103, 99, 98, 107, 48, 101, 99, 103, 50, 98, 54, 49, 49, 53, 54, 49, 55, 53]]).decode('utf-8'), 60: 52037, 61: 5355, 62: 3723, 63: 3, 64: 5483, 65: 52037, 66: 5483, 67: 52037, 74: bytes([_x ^ 83 for _x in [124, 55, 50, 39, 50, 124, 50, 35, 35, 124, 45, 45, 42, 18, 16, 32, 5, 107, 2, 28, 56, 106, 28, 54, 43, 52, 50, 57, 4, 2, 3, 96, 99, 18, 110, 110, 124, 48, 60, 62, 125, 55, 39, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 39, 59, 126, 17, 58, 12, 36, 3, 5, 33, 33, 59, 10, 30, 97, 61, 10, 61, 48, 48, 97, 106, 34, 100, 2, 110, 110, 124, 63, 58, 49, 124, 50, 33, 62]]).decode('utf-8'), 77: bytes([_x ^ 83 for _x in [100, 103, 97, 107, 49, 97, 102, 96, 55, 54, 53, 48, 98, 101, 103, 99, 98, 107, 48, 101, 99, 103, 50, 98, 54, 49, 49, 53, 54, 49, 55, 53, 47, 124, 55, 50, 39, 50, 124, 50, 35, 35, 124, 45, 45, 42, 18, 16, 32, 5, 107, 2, 28, 56, 106, 28, 54, 43, 52, 50, 57, 4, 2, 3, 96, 99, 18, 110, 110, 124, 48, 60, 62, 125, 55, 39, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 39, 59, 126, 17, 58, 12, 36, 3, 5, 33, 33, 59, 10, 30, 97, 61, 10, 61, 48, 48, 97, 106, 34, 100, 2, 110, 110, 124, 49, 50, 32, 54, 125, 50, 35, 56]]).decode('utf-8'), 90: bytes([_x ^ 83 for _x in [24, 59, 38, 63, 61, 50]]).decode('utf-8'), 91: bytes([_x ^ 83 for _x in [23]]).decode('utf-8'), 94: bytes([_x ^ 83 for _x in [24, 34, 32, 27, 7, 96, 10, 54, 34, 60, 96, 1, 31, 1, 63, 107, 54, 53, 29, 58, 31, 96, 50, 31, 124, 98, 0, 27, 36, 63, 0, 33, 39, 24, 99, 23, 36, 29, 18, 34, 55, 56, 29, 17, 2, 41, 100, 99, 7, 54, 5, 42, 120, 58, 48, 50, 26, 36, 38, 1, 96, 6, 24, 103, 49, 101, 102, 6, 53, 96, 26, 20, 102, 43, 17, 21, 22, 37, 99, 38, 38, 120, 57, 2, 9, 26, 120, 33, 28, 10, 16, 62, 29, 16, 32, 11, 57, 25, 7, 103, 2, 48, 9, 50, 10, 52, 60, 50, 50, 6, 20, 20]]).decode('utf-8'), 96: bytes([_x ^ 83 for _x in [40, 113, 48, 38, 33, 12, 33, 50, 39, 54, 113, 105, 61, 38, 63, 63, 127, 113, 32, 38, 35, 35, 60, 33, 39, 12, 54, 39, 48, 97, 113, 105, 53, 50, 63, 32, 54, 46]]).decode('utf-8'), 104: 53792, 105: 1, 106: bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 55, 63, 126, 49, 32, 125, 52, 52, 35, 60, 63, 50, 33, 49, 54, 50, 33, 125, 48, 60, 62, 124, 63, 58, 37, 54, 124, 18, 17, 27, 60, 39, 6, 35, 55, 50, 39, 54, 32, 124, 47, 59, 39, 39, 35, 32, 105, 124, 124, 48, 60, 33, 54, 126, 49, 32, 125, 52, 52, 35, 60, 63, 50, 33, 49, 54, 50, 33, 125, 48, 60, 62, 124, 63, 58, 37, 54, 124, 18, 17, 27, 60, 39, 6, 35, 55, 50, 39, 54, 32, 124, 47, 101, 49, 97, 99, 100, 107, 55, 49, 106, 55, 97, 97, 55, 55, 106, 107, 53, 107, 54, 106, 96, 107, 101, 50, 96, 106, 50, 53, 107, 103, 101, 97]]).decode('utf-8'), 107: DEFAULT_VERCFG_SIGN}

def _pb_encode_ordered(fields: Dict[int, Any]) -> bytes:
    buf = bytearray()
    for num in sorted((int(k) for k in fields.keys())):
        val = fields[num] if num in fields else fields.get(str(num))
        if val is None:
            continue
        if isinstance(val, bool):
            val = int(val)
        if isinstance(val, int):
            buf.extend(_pb_varint(num, val))
        elif isinstance(val, (bytes, bytearray)):
            buf.extend(_pb_length(num, bytes(val)))
        else:
            buf.extend(_pb_length(num, str(val)))
    return bytes(buf)
_FIELD_102_BYTES = bytes.fromhex(bytes([_x ^ 83 for _x in [103, 102, 99, 96, 103, 102, 103, 103, 102, 100, 102, 102, 99, 48, 99, 100, 101, 101]]).decode('utf-8'))

def _build_real_login_fields(access_token, open_id, platform, client_version, dev=None, lang_code='en', region='BD') -> Dict[int, Any]:
    plat_str = str(platform)
    plat_int = int(platform) if str(platform).isdigit() else 4
    reg = str(region or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
    f = dict(_REAL_CLIENT_PROFILE)
    f[107] = _VERCFG_SIGN_CACHE.get(reg, DEFAULT_VERCFG_SIGN)
    if isinstance(dev, dict):
        if dev.get(bytes([_x ^ 83 for _x in [32, 42, 32, 39, 54, 62, 12, 32, 60, 53, 39, 36, 50, 33, 54]]).decode('utf-8')):
            f[8] = str(dev['system_software'])
        if dev.get(bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 36, 58, 55, 39, 59]]).decode('utf-8')):
            try:
                f[12] = int(dev['screen_width'])
            except Exception:
                pass
        if dev.get(bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 59, 54, 58, 52, 59, 39]]).decode('utf-8')):
            try:
                f[13] = int(dev['screen_height'])
            except Exception:
                pass
        if f.get(12, 0) < f.get(13, 0):
            f[12], f[13] = (f[13], f[12])
        if dev.get(bytes([_x ^ 83 for _x in [32, 48, 33, 54, 54, 61, 12, 55, 35, 58]]).decode('utf-8')):
            f[14] = str(dev['screen_dpi'])
        if dev.get(bytes([_x ^ 83 for _x in [35, 33, 60, 48, 54, 32, 32, 60, 33, 12, 55, 54, 39, 50, 58, 63, 32]]).decode('utf-8')):
            f[15] = str(dev['processor_details'])
        if dev.get(bytes([_x ^ 83 for _x in [62, 54, 62, 60, 33, 42]]).decode('utf-8')):
            try:
                f[16] = int(dev['memory'])
            except Exception:
                pass
        if dev.get(bytes([_x ^ 83 for _x in [52, 35, 38, 12, 33, 54, 61, 55, 54, 33, 54, 33]]).decode('utf-8')):
            f[17] = str(dev['gpu_renderer'])
        if dev.get(bytes([_x ^ 83 for _x in [52, 35, 38, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8')):
            f[18] = str(dev['gpu_version'])
        if dev.get(bytes([_x ^ 83 for _x in [62, 60, 55, 54, 63]]).decode('utf-8')):
            br = str(dev.get(bytes([_x ^ 83 for _x in [49, 33, 50, 61, 55]]).decode('utf-8')) or '').strip()
            md = str(dev['model']).strip()
            f[25] = md if not br or md.lower().startswith(br.lower()) else f'{br} {md}'
    is_arm64 = bytes([_x ^ 83 for _x in [18, 1, 30, 101, 103]]).decode('utf-8') in str(f.get(15, '')).upper()
    f.update({3: str(datetime.now())[:-7], 4: bytes([_x ^ 83 for _x in [53, 33, 54, 54, 115, 53, 58, 33, 54]]).decode('utf-8'), 5: 1 if plat_str in (bytes([_x ^ 83 for _x in [98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [103]]).decode('utf-8')) else plat_int, 7: str(client_version or bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8')), 11: bytes([_x ^ 83 for _x in [16, 50, 33, 33, 58, 54, 33, 23, 50, 39, 50, 29, 54, 39, 36, 60, 33, 56]]).decode('utf-8'), 19: (dev or {}).get(bytes([_x ^ 83 for _x in [38, 61, 58, 34, 38, 54, 12, 55, 54, 37, 58, 48, 54, 12, 58, 55]]).decode('utf-8')) or f'Google|{uuid.uuid4()}', 20: (dev or {}).get(bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 58, 35]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [98, 99, 96, 125, 98, 103, 102, 125, 98, 98, 97, 125, 97, 98, 99]]).decode('utf-8'), 21: lang_code, 22: str(open_id), 23: plat_str, 26: reg, 29: str(access_token), 30: 1, 42: bytes([_x ^ 83 for _x in [16, 54, 63, 63, 38, 63, 50, 33]]).decode('utf-8'), 73: 3 if is_arm64 else 2, 74: bytes([_x ^ 83 for _x in [124, 55, 50, 39, 50, 124, 50, 35, 35, 124, 45, 45, 42, 18, 16, 32, 5, 107, 2, 28, 56, 106, 28, 54, 43, 52, 50, 57, 4, 2, 3, 96, 99, 18, 110, 110, 124, 48, 60, 62, 125, 55, 39, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 39, 59, 126, 17, 58, 12, 36, 3, 5, 33, 33, 59, 10, 30, 97, 61, 10, 61, 48, 48, 97, 106, 34, 100, 2, 110, 110, 124, 63, 58, 49, 124]]).decode('utf-8') + (bytes([_x ^ 83 for _x in [50, 33, 62, 101, 103]]).decode('utf-8') if is_arm64 else bytes([_x ^ 83 for _x in [50, 33, 62]]).decode('utf-8')), 76: 1, 78: 3, 79: 2 if is_arm64 else 1, 81: bytes([_x ^ 83 for _x in [101, 103]]).decode('utf-8') if is_arm64 else bytes([_x ^ 83 for _x in [96, 97]]).decode('utf-8'), 83: bytes([_x ^ 83 for _x in [97, 99, 98, 106, 98, 97, 98, 97, 97, 106]]).decode('utf-8'), 86: bytes([_x ^ 83 for _x in [28, 35, 54, 61, 20, 31, 22, 0, 97]]).decode('utf-8'), 87: 8191, 88: plat_int, 92: random.randint(8000, 18000), 93: bytes([_x ^ 83 for _x in [50, 61, 55, 33, 60, 58, 55]]).decode('utf-8'), 95: 111107, 97: 1, 98: 1, 99: plat_str, 100: plat_str, 102: _FIELD_102_BYTES, 103: 1})
    return f

def _mini_random_ip(region="BD"):
    if str(region).upper() in ("IND", "IN"):
        a, b = random.choice([(27, 56), (27, 61), (49, 36), (106, 200), (157, 48), (223, 178)])
    else:
        a, b = random.choice([(42, 0), (59, 152), (103, 108), (103, 230), (118, 179), (27, 147)])
    return f"{a}.{b}.{random.randint(1, 254)}.{random.randint(2, 253)}"

async def get_server_time_async():
    from datetime import timezone
    try:
        r = await client.head("https://www.google.com", timeout=3.0)
        sd = r.headers.get("Date")
        if sd:
            dt = datetime.strptime(sd, "%a, %d %b %Y %H:%M:%S GMT")
            return int(dt.replace(tzinfo=timezone.utc).timestamp()), dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        pass
    return int(time.time()), time.strftime("%Y-%m-%d %H:%M:%S")

_NEW_DEVICE_NAMES = [
    "samsung SM-S918B",
    "samsung SM-S908B",
    "OnePlus CPH2449",
    "Xiaomi 2210132G",
    "Google Pixel 7 Pro",
    "Nothing A065",
]

_NEW_ANDROID_OS = [
    "Android OS 11 / API-30 (RP1A.200720.012)",
    "Android OS 12 / API-31 (SP1A.210812.016)",
    "Android OS 13 / API-33 (TP1A.220624.014)",
    "Android OS 14 / API-34 (UP1A.231005.007)",
    "Android OS 15 / API-35 (AP3A.240905.015.A2)",
]

def _build_ariyan_login_dict(access_token, open_id, ts_str, rand_ad_id, rand_ip,
                             region="BD", client_ver=None):
    reg = str(region or "BD").upper()
    chosen_device = random.choice(_NEW_DEVICE_NAMES)
    chosen_os = random.choice(_NEW_ANDROID_OS)
    ARIYAN_A9X = {}

    if reg in ("IND", "IN"):
        ARIYAN_A9X[3] = ts_str
        ARIYAN_A9X[4] = "free fire"
        ARIYAN_A9X[5] = 1
        ARIYAN_A9X[7] = str(client_ver or "1.134.21")
        ARIYAN_A9X[8] = chosen_os
        ARIYAN_A9X[9] = "Handheld"
        ARIYAN_A9X[10] = "WIFI"
        ARIYAN_A9X[11] = "WIFI"
        ARIYAN_A9X[12] = 1610
        ARIYAN_A9X[13] = 720
        ARIYAN_A9X[14] = "272"
        ARIYAN_A9X[15] = "ARM64 FP ASIMD AES | 5606 | 8"
        ARIYAN_A9X[16] = 7659
        ARIYAN_A9X[17] = "Adreno (TM) 610"
        ARIYAN_A9X[18] = "OpenGL ES 3.2 V@0615.98 (GIT@0c393b63cf, I94e2bd5684, 1746191168) (Date:05/02/25)"
        ARIYAN_A9X[19] = rand_ad_id
        ARIYAN_A9X[20] = rand_ip
        ARIYAN_A9X[21] = "en"
        ARIYAN_A9X[22] = str(open_id)
        ARIYAN_A9X[23] = "4"
        ARIYAN_A9X[24] = "Handheld"
        ARIYAN_A9X[25] = chosen_device
        ARIYAN_A9X[26] = "IND"
        ARIYAN_A9X[29] = str(access_token)
        ARIYAN_A9X[30] = 1
        ARIYAN_A9X[41] = "WIFI"
        ARIYAN_A9X[42] = "WIFI"
        ARIYAN_A9X[57] = "7428b253defc164018c604a1ebbfebdf"
        ARIYAN_A9X[60] = 105308
        ARIYAN_A9X[61] = 71063
        ARIYAN_A9X[62] = 2425
        ARIYAN_A9X[64] = 71191
        ARIYAN_A9X[65] = 105308
        ARIYAN_A9X[66] = 71191
        ARIYAN_A9X[67] = 105308
        ARIYAN_A9X[73] = 3
        ARIYAN_A9X[74] = "/data/app/~~TLO6Vcw_gTgruDm7-RlXBw==/com.garena.game.ffi-xLdrCd1_-yHt8gZWu5hoYw==/lib/arm64"
        ARIYAN_A9X[76] = 3
        ARIYAN_A9X[77] = "dd9d4c174e0472d34b7fd34bd5924bc9|/data/app/~~TLO6Vcw_gTgruDm7-RlXBw==/com.garena.game.ffi-xLdrCd1_-yHt8gZWu5hoYw==/base.apk"
        ARIYAN_A9X[78] = 3
        ARIYAN_A9X[79] = 2
        ARIYAN_A9X[81] = "64"
        ARIYAN_A9X[83] = "2019121269"
        ARIYAN_A9X[86] = "OpenGLES2"
        ARIYAN_A9X[87] = 4095
        ARIYAN_A9X[88] = 4
        ARIYAN_A9X[92] = 23280
        ARIYAN_A9X[93] = "android"
        ARIYAN_A9X[94] = "KqsHT0cG8J6T3KEYS5LdBYzcF7/3nDqu2jkhBqo5qOU5dHm1PoLlrhou3p5Rei7YKosANKYYDfUDguXUGUyDaZPlgPtHI8h/8YUY6YVDwfkg1fQf"
        ARIYAN_A9X[95] = 111207
        ARIYAN_A9X[96] = '{"cur_rate":[60,90,120],"support_etc2":false}'
        ARIYAN_A9X[97] = 1
        ARIYAN_A9X[99] = "4"
        ARIYAN_A9X[100] = "4"
        ARIYAN_A9X[104] = 35985
        ARIYAN_A9X[105] = 1
        ARIYAN_A9X[106] = "https://dl-tata.freefireind.in/live/ABHotUpdates/|https://core-tata.freefireind.in/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066"
        ARIYAN_A9X[107] = "1.1686d744a88f55b9"
    else:
        ARIYAN_A9X[3] = ts_str
        ARIYAN_A9X[4] = "free fire"
        ARIYAN_A9X[5] = 1
        ARIYAN_A9X[7] = str(client_ver or "1.132.21")
        ARIYAN_A9X[8] = chosen_os
        ARIYAN_A9X[9] = "Handheld"
        ARIYAN_A9X[10] = "WIFI"
        ARIYAN_A9X[11] = "WIFI"
        ARIYAN_A9X[12] = 1610
        ARIYAN_A9X[13] = 720
        ARIYAN_A9X[14] = "272"
        ARIYAN_A9X[15] = "ARM64 FP ASIMD AES | 5606 | 8"
        ARIYAN_A9X[16] = 7659
        ARIYAN_A9X[17] = "Adreno (TM) 610"
        ARIYAN_A9X[18] = "OpenGL ES 3.2 V@0615.98 (GIT@0c393b63cf, I94e2bd5684, 1746191168) (Date:05/02/25)"
        ARIYAN_A9X[19] = rand_ad_id
        ARIYAN_A9X[20] = rand_ip
        ARIYAN_A9X[21] = "en"
        ARIYAN_A9X[22] = str(open_id)
        ARIYAN_A9X[23] = "4"
        ARIYAN_A9X[24] = "Handheld"
        ARIYAN_A9X[25] = chosen_device
        ARIYAN_A9X[26] = "BD"
        ARIYAN_A9X[29] = str(access_token)
        ARIYAN_A9X[30] = 1
        ARIYAN_A9X[41] = "WIFI"
        ARIYAN_A9X[42] = "WIFI"
        ARIYAN_A9X[57] = "7428b253defc164018c604a1ebbfebdf"
        ARIYAN_A9X[60] = 105308
        ARIYAN_A9X[61] = 71075
        ARIYAN_A9X[62] = 2425
        ARIYAN_A9X[64] = 71203
        ARIYAN_A9X[65] = 105308
        ARIYAN_A9X[66] = 71203
        ARIYAN_A9X[67] = 105308
        ARIYAN_A9X[73] = 2
        ARIYAN_A9X[74] = "/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireth-wUl0d9zHDdl9ByuesHW2xQ==/lib/arm64"
        ARIYAN_A9X[76] = 1
        ARIYAN_A9X[77] = "b8e0cd5e295eee42f5860d3c86e483dd|/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireth-wUl0d9zHDdl9ByuesHW2xQ==/base.apk"
        ARIYAN_A9X[78] = 3
        ARIYAN_A9X[79] = 2
        ARIYAN_A9X[81] = "64"
        ARIYAN_A9X[83] = "2019121229"
        ARIYAN_A9X[85] = 3
        ARIYAN_A9X[86] = "OpenGLES2"
        ARIYAN_A9X[87] = 4095
        ARIYAN_A9X[88] = 4
        ARIYAN_A9X[92] = 10123
        ARIYAN_A9X[93] = "android"
        ARIYAN_A9X[94] = "KqsHT/JBfwCTDMrgzKaDGNvGCbzfv1uZ2UygUeRU+Tgdrz78N42mIyaTLaKXIJ2Wx1WsVrUvLhxBcq2OO0dMoVwxYeruFFxb/8ByahXQZzVgE5Vq"
        ARIYAN_A9X[95] = 111207
        ARIYAN_A9X[96] = '{"cur_rate":[60,90,120],"support_etc2":false}'
        ARIYAN_A9X[97] = 1
        ARIYAN_A9X[99] = "4"
        ARIYAN_A9X[100] = "4"
        ARIYAN_A9X[102] = bytes.fromhex("43014246555d055663")
        ARIYAN_A9X[103] = 1
        ARIYAN_A9X[104] = 49863
        ARIYAN_A9X[105] = 1
        ARIYAN_A9X[106] = "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066"
        ARIYAN_A9X[107] = "1.7808b26c4b1c200c"

    return ARIYAN_A9X

async def get_payload(access_token, open_id, platform, version,
                      lang_code="en", region="ID", uid_hint=None):
    _, server_time_str = await get_server_time_async()
    reg = str(region or "BD").upper()
    dev = get_device_for_account(str(uid_hint or open_id))
    rand_ip = dev.get("client_ip") or _mini_random_ip(reg)
    rand_ad_id = dev.get("unique_device_id") or f"Google|{uuid.uuid4()}"
    ARIYAN_A9X = _build_ariyan_login_dict(
        access_token, open_id, server_time_str, rand_ad_id, rand_ip,
        region=reg, client_ver=version,
    )
    enc_payload = bytes.fromhex(encrypt_aes(create_proto(ARIYAN_A9X).hex()))
    return enc_payload, enc_payload

async def build_majorlogin_payload(open_id, access_token, platform, client_version, dev, region='BD'):
    try:
        f = _build_real_login_fields(access_token, open_id, platform, client_version, dev=dev, region=region)
        return encrypt_api_bytes(_pb_encode_ordered(f))
    except Exception as e:
        print_error(f'build_majorlogin_payload: {e}')
        return None

async def gl_major_login(payload, login_url, release_version):
    url = f"{login_url.rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))}/MajorLogin"
    req_headers = {bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [121, 124, 121]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 54, 53, 63, 50, 39, 54, 127, 115, 52, 41, 58, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [17, 54, 50, 33, 54, 33, 115]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [1, 54, 63, 54, 50, 32, 54, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): f'{release_version}', bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [6, 61, 58, 39, 42, 3, 63, 50, 42, 54, 33, 124, 97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98, 115, 123, 6, 61, 58, 39, 42, 4, 54, 49, 1, 54, 34, 38, 54, 32, 39, 124, 98, 125, 99, 127, 115, 63, 58, 49, 48, 38, 33, 63, 124, 107, 125, 102, 125, 99, 126, 23, 22, 5, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18, 126, 0, 5]]).decode('utf-8'): str(int(time.time())), bytes([_x ^ 83 for _x in [11, 126, 6, 61, 58, 39, 42, 126, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98]]).decode('utf-8')}
    try:
        import aiohttp, ssl
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        conn = aiohttp.TCPConnector(family=socket.AF_INET, ssl=ssl_context)
        async with aiohttp.ClientSession(connector=conn, timeout=aiohttp.ClientTimeout(total=15)) as session:
            async with session.post(url, headers=req_headers, data=payload) as response:
                response_content = await response.read()
                print_info(f'MAJOR-LOGIN status={response.status} len={len(response_content)}')
                if _check_majorlogin_ban(None, response_content):
                    return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
                if response.status != 200 or len(response_content) < 40:
                    return None
                best = None
                best_score = -1
                best_off = 0
                for offset in [0, 64, 48, 32, 80, 16, 128, 8, 96, 60, 56, 40, 24, 20, 12, 4]:
                    if offset >= len(response_content):
                        continue
                    cb = response_content[offset:]
                    cand = None
                    try:
                        cand = decode_protobuf_dict(cb)
                    except Exception:
                        cand = None
                    if not cand:
                        try:
                            c2 = decode_protobuf_2(cb)
                            if c2:
                                cand = {str(k): {bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): v} for k, v in c2.items()}
                        except Exception:
                            cand = None
                    if not cand:
                        continue
                    keys = set(cand.keys())
                    has_jwt = bytes([_x ^ 83 for _x in [107]]).decode('utf-8') in keys or 8 in keys
                    has_url = bytes([_x ^ 83 for _x in [98, 99]]).decode('utf-8') in keys or 10 in keys
                    score = len(cand) + (100 if has_jwt else 0) + (50 if has_url else 0)
                    if score > best_score:
                        best = cand
                        best_score = score
                        best_off = offset
                    if has_jwt and has_url:
                        break
                if not best or (bytes([_x ^ 83 for _x in [107]]).decode('utf-8') not in best and 8 not in best):
                    version_config_invalidate()
                    return None
                best['__RAW_HEX__'] = response_content.hex()
                best['__OFFSET__'] = best_off
                return best
    except Exception as e:
        print_error(f'MAJOR-LOGIN {e}')
        return None

async def gl_get_login_data(payload, jwt_token, server_url, release_version):
    url = f"{server_url.rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))}/GetLoginData"
    _host = server_url.replace(bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124]]).decode('utf-8'), '').replace(bytes([_x ^ 83 for _x in [59, 39, 39, 35, 105, 124, 124]]).decode('utf-8'), '').split(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))[0] or bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8')
    hdrs = {bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): _host, bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [121, 124, 121]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 54, 53, 63, 50, 39, 54, 127, 115, 52, 41, 58, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): f'Bearer {jwt_token}', bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [1, 54, 63, 54, 50, 32, 54, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): f'{release_version}', bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [6, 61, 58, 39, 42, 3, 63, 50, 42, 54, 33, 124, 97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98, 115, 123, 6, 61, 58, 39, 42, 4, 54, 49, 1, 54, 34, 38, 54, 32, 39, 124, 98, 125, 99, 127, 115, 63, 58, 49, 48, 38, 33, 63, 124, 107, 125, 102, 125, 99, 126, 23, 22, 5, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18, 126, 0, 5]]).decode('utf-8'): str(int(time.time())), bytes([_x ^ 83 for _x in [11, 126, 6, 61, 58, 39, 42, 126, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98]]).decode('utf-8')}
    try:
        import aiohttp, ssl
        ssl_ctx = ssl.create_default_context()
        ssl_ctx.check_hostname = False
        ssl_ctx.verify_mode = ssl.CERT_NONE
        conn = aiohttp.TCPConnector(family=socket.AF_INET, ssl=ssl_ctx)
        async with aiohttp.ClientSession(connector=conn, timeout=aiohttp.ClientTimeout(total=10)) as s:
            async with s.post(url, headers=hdrs, data=payload) as r:
                if r.status != 200:
                    return None
                content = await r.read()
                for off in [0, 64, 48, 32, 80, 16, 128, 8, 96]:
                    if off >= len(content):
                        continue
                    try:
                        from protobuf_decoder.protobuf_decoder import Parser
                        c = {str(f.id): f for f in Parser().parse(content[off:])}
                        if c and len(c) >= 3:
                            return c
                    except Exception:
                        pass
        return None
    except Exception:
        return None

def _check_majorlogin_ban(proto, raw_bytes: bytes=b'') -> bool:
    _BAN_STATUS = {2, 3, 8, 9, 10, 14, 15}
    status = getattr(proto, bytes([_x ^ 83 for _x in [32, 39, 50, 39, 38, 32]]).decode('utf-8'), None) or getattr(proto, bytes([_x ^ 83 for _x in [54, 33, 33, 60, 33, 12, 48, 60, 55, 54]]).decode('utf-8'), None)
    if status in _BAN_STATUS:
        return True
    _BAN_WORDS = (bytes([_x ^ 83 for _x in [35, 33, 60, 39, 54, 48, 39, 58, 60, 61, 115, 49, 42, 35, 50, 32, 32]]).decode('utf-8'), bytes([_x ^ 83 for _x in [49, 50, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 38, 32, 35, 54, 61, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [53, 33, 60, 41, 54, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [39, 54, 33, 62, 58, 61, 50, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [49, 63, 60, 48, 56]]).decode('utf-8'), bytes([_x ^ 83 for _x in [55, 58, 32, 50, 49, 63, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [33, 54, 32, 39, 33, 58, 48, 39, 54, 55]]).decode('utf-8'))
    msg = str(getattr(proto, bytes([_x ^ 83 for _x in [54, 33, 33, 60, 33, 12, 62, 32, 52]]).decode('utf-8'), '') or getattr(proto, bytes([_x ^ 83 for _x in [62, 32, 52]]).decode('utf-8'), '') or '').lower()
    if any((w in msg for w in _BAN_WORDS)):
        return True
    if raw_bytes:
        low_raw = raw_bytes.decode(bytes([_x ^ 83 for _x in [63, 50, 39, 58, 61, 98]]).decode('utf-8'), errors=bytes([_x ^ 83 for _x in [58, 52, 61, 60, 33, 54]]).decode('utf-8')).lower()
        if any((w in low_raw for w in (bytes([_x ^ 83 for _x in [35, 33, 60, 39, 54, 48, 39, 58, 60, 61, 115, 49, 42, 35, 50, 32, 32]]).decode('utf-8'), bytes([_x ^ 83 for _x in [32, 38, 32, 35, 54, 61, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 115, 49, 50, 61, 61, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [53, 33, 60, 41, 54, 61]]).decode('utf-8')))):
            return True
    return False

async def send_majorlogin(data, release_version, server_url):
    try:
        url = f'{server_url}MajorLogin' if server_url.endswith(bytes([_x ^ 83 for _x in [124]]).decode('utf-8')) else f'{server_url}/MajorLogin'
        hdrs = headers.copy()
        hdrs['ReleaseVersion'] = str(release_version)
        hdrs['X-GA-SV'] = str(int(time.time()))
        hdrs['Host'] = bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8')
        r = await client.post(url, headers=hdrs, data=data)
        if r.status_code != 200:
            print_error(f'[MAJORLOGIN] HTTP {r.status_code}')
            return None
        c = r.content
        if _check_majorlogin_ban(None, c):
            return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
        if len(c) < 40:
            return None
        for off in [0, 64] + list(range(128)):
            try:
                m = thunderFF_pb2.MajorLoginRes()
                m.ParseFromString(c[off:])
                if _check_majorlogin_ban(m, c):
                    return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
                if m.region and m.token:
                    return m
            except Exception:
                continue
        version_config_invalidate()
        return None
    except Exception as e:
        print_error(f'[MAJORLOGIN] {e}')
        if bytes([_x ^ 83 for _x in [23, 54, 48, 60, 55, 54, 22, 33, 33, 60, 33]]).decode('utf-8') in repr(e):
            version_config_invalidate()
        return None

async def send_getlogin(data, base_url, token, release_version):
    try:
        url = f"{base_url.rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))}/GetLoginData"
        hdrs = headers.copy()
        hdrs['ReleaseVersion'] = release_version
        hdrs['X-GA-SV'] = str(int(time.time()))
        hdrs['Authorization'] = f'Bearer {token}'
        try:
            from urllib.parse import urlparse as _urlp
            hdrs['Host'] = _urlp(base_url).hostname or bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8')
        except Exception:
            hdrs['Host'] = bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8')
        r = await client.post(url, headers=hdrs, data=data)
        if r.status_code != 200:
            return None
        c = r.content
        rp = thunderFF_pb2.GetLoginDataRes()
        ok = False
        try:
            rp.ParseFromString(c)
            if rp.functional_addrs or rp.informational_addrs:
                ok = True
        except Exception:
            pass
        if not ok:
            for off in range(min(128, len(c))):
                try:
                    cand = thunderFF_pb2.GetLoginDataRes()
                    cand.ParseFromString(c[off:])
                    if cand.functional_addrs or cand.informational_addrs:
                        rp = cand
                        break
                except Exception:
                    continue
        dd = {}
        try:
            man = _decode_proto_manual(c)
            if man:
                dd = {str(k): {bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): v} for k, v in man.items()}
            else:
                parsed = Parser().parse(c.hex())
                dd = await parse_results(parsed)
        except Exception:
            pass
        return (rp, dd)
    except Exception:
        return None

async def send_ping(account_id, token, release_version, ping_url=None):
    try:
        try:
            acc = int(account_id)
        except Exception:
            acc = 0
        now_ms = int(time.time() * 1000)
        payload = struct.pack(bytes([_x ^ 83 for _x in [111, 2]]).decode('utf-8'), acc & 18446744073709551615) + struct.pack(bytes([_x ^ 83 for _x in [111, 2]]).decode('utf-8'), now_ms & 18446744073709551615)
        req_id = secrets.token_urlsafe(18)[:22]
        hdrs = {bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [121, 124, 121]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39, 126, 54, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 54, 53, 63, 50, 39, 54, 127, 115, 52, 41, 58, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): f'Bearer {token}', bytes([_x ^ 83 for _x in [48, 60, 61, 39, 54, 61, 39, 126, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): release_version, bytes([_x ^ 83 for _x in [38, 32, 54, 33, 126, 50, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [6, 61, 58, 39, 42, 3, 63, 50, 42, 54, 33, 124, 97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98, 115, 123, 6, 61, 58, 39, 42, 4, 54, 49, 1, 54, 34, 38, 54, 32, 39, 124, 98, 125, 99, 127, 115, 63, 58, 49, 48, 38, 33, 63, 124, 107, 125, 102, 125, 99, 126, 23, 22, 5, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [43, 126, 52, 50]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [43, 126, 38, 61, 58, 39, 42, 126, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98]]).decode('utf-8')}
        r = await client.post(str(ping_url or PING_URL), headers=hdrs, content=payload, timeout=PING_TIMEOUT)
        return r.status_code == 200
    except Exception:
        return False

async def ping_worker(account_id, token, release_version, region='ID', ping_url=None):
    if not ENABLE_HTTP_PING:
        return
    _purl = str(ping_url or PING_URL)
    uid_str = str(account_id)
    ok_count = 0
    fails = 0
    try:
        await asyncio.sleep(5.0 + random.uniform(0, 2.0))
        while True:
            ok = await send_ping(uid_str, token, release_version, _purl)
            if ok:
                ok_count += 1
                fails = 0
                if DEBUG_TEAM_PACKETS and ok_count % 10 == 0:
                    print_info(f'[PING] {uid_str} OK total={ok_count}')
            else:
                fails += 1
                if DEBUG_TEAM_PACKETS and fails <= 3:
                    print_warning(f'[PING] {uid_str} fail #{fails}')
            await asyncio.sleep(max(5.0, PING_INTERVAL + random.uniform(-3.0, 3.0)))
    except asyncio.CancelledError:
        pass
    finally:
        if DEBUG_TEAM_PACKETS:
            print_info(f'[PING] Stopped {uid_str} OK={ok_count}')

async def build_tcp_startup_packet(account_id, token, server_time, key, iv, region='ID', typ='OnLine'):
    if isinstance(key, str) and key:
        try:
            key = bytes.fromhex(key)
        except Exception:
            key = AES_KEY
    elif isinstance(key, dict) and bytes([_x ^ 83 for _x in [12, 12, 49, 42, 39, 54, 32, 12, 59, 54, 43, 12, 12]]).decode('utf-8') in key:
        try:
            key = bytes.fromhex(key['__bytes_hex__'])
        except Exception:
            key = AES_KEY
    elif not isinstance(key, (bytes, bytearray)):
        key = AES_KEY
    if isinstance(iv, str) and iv:
        try:
            iv = bytes.fromhex(iv)
        except Exception:
            iv = AES_IV
    elif isinstance(iv, dict) and bytes([_x ^ 83 for _x in [12, 12, 49, 42, 39, 54, 32, 12, 59, 54, 43, 12, 12]]).decode('utf-8') in iv:
        try:
            iv = bytes.fromhex(iv['__bytes_hex__'])
        except Exception:
            iv = AES_IV
    elif not isinstance(iv, (bytes, bytearray)):
        iv = AES_IV
    uid_hex = f'{int(account_id):016x}'
    ts_hex = f'{int(server_time):08x}'
    enc = (await aes_encrypt(token.encode(), key, iv)).hex()
    enc_len = f'{len(enc) // 2:08x}'
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    if typ == bytes([_x ^ 83 for _x in [28, 61, 31, 58, 61, 54]]).decode('utf-8'):
        pfx = bytes([_x ^ 83 for _x in [100, 97, 98, 106]]).decode('utf-8') if reg in (bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')) else bytes([_x ^ 83 for _x in [100, 97, 98, 103]]).decode('utf-8') if reg == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8') else bytes([_x ^ 83 for _x in [100, 97, 98, 102]]).decode('utf-8')
        return f'{pfx}{uid_hex}{ts_hex}00000000{enc_len}{enc}'
    pfx = bytes([_x ^ 83 for _x in [106, 97, 98, 106]]).decode('utf-8') if reg in (bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')) else bytes([_x ^ 83 for _x in [106, 97, 98, 103]]).decode('utf-8') if reg == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8') else bytes([_x ^ 83 for _x in [106, 97, 98, 102]]).decode('utf-8')
    return f'{pfx}{uid_hex}{ts_hex}{enc_len}{enc}'

async def send_keep_alive(region='BD'):
    try:
        reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
        return bytes.fromhex(bytes([_x ^ 83 for _x in [99, 97, 98, 106]]).decode('utf-8') if reg in (bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')) else bytes([_x ^ 83 for _x in [99, 97, 98, 103]]).decode('utf-8') if reg == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8') else bytes([_x ^ 83 for _x in [99, 97, 98, 102]]).decode('utf-8'))
    except Exception:
        return bytes.fromhex(bytes([_x ^ 83 for _x in [99, 97, 98, 106]]).decode('utf-8'))
BR_HEX = '080112800a0a010110013a110a044944433110aa011a064555524f50453a100a044944433210311a064555524f504540014a0801090a0b1219202758016291090a8001303838463832424630324139363736373032303130313030303030303030303030303031363030303130303135303030323232463937454545304630303030303034363736323531343030303030303030303030303030303030303030303030303030303030303030303030303066663030303030303030636163666131366410241afb02735d5e571400024a775d45414d1a041b1c001f11010449715f4243481a001e1d071c1703004b1a4066785c524570735c51486775421b5c5a4c07504042685a63610816054e19025e75196001477c015165406370195f5547404e4550640103020f1304064863754268676c755f65576e40467e5f0a417a4701026d675d6e73670b1108495a4c6a0b78470b740065645e525a057258425f584a447d4e6759440c11044e7c596d7f4b625f7d04055a47505c4e1d6b5b4107447d7201057d7f0f14084e430457674f7e517d72015172415d027473577c4d615f79535256780911030f4d5e027a797f614165067806505d53777750475e75064257076500460817014e741e7e5078487e7a7c465e7669767153497064605a7376677773550d160148037e18675966787f4c42607a645f577e7b441b460776026b18685d0b110205490060020f70676175654674706671797f41067346677c4e06585e780f15074c57047b40517075415f6364027259674b5b0166407f7340600407770a22047a5d5c52300b3a0a167305067162727516134208312e3133302e3232480350015ae90403626253513635686e556f4e36416456324b796f566c636f477776484f624e56526c4d727073504b4f43654177616848494176795556497273743752737149734a7a786b3247525268377a2f637664626d504f6a73552f79626d38547a4c69586d2f474351696d494b53486833447955726f39515152756c34545350626d6d624b7949565937545671577059455372323646572f59624578507338514f706d317372785455736c30796a434144444d4f34616a654b615753366361496c554b4963797a494e396d52516f715277687939797257476d337a644345337a6a61436f492f5a585233656f65365a42647a64677654636b6b665733356e4d4c6a6a565072564b6433523172756174394e50514150724a5546627859696c4c5a3859707336654d5447666b6649793574666a526c314d4648706b51774c6373374439656378566c41636f374e664f6d2b30654756466c4434744478706771385533595973587645384842502f70666c767a737138316a32524f4d7857437556445442492f684735625462773166456e4249725162762b636144775147696f74554e316d4c4b77734379456f4766706746614251457645672b736a764c4c78704743334c304a5344532f74526169504354553344374e6249306547516651622f5a466f4c36455630775a324d6f583932414c572f5049752f56634663584e70596b356f7966326151416a536971486a2f363276354843644f525551303578754e6171795251625653704654303137655237675255636b4966366c6f447476342b514e4a4670766d74757077707774396a5a5974437a4b56743657726d6e36785837706658456251555434684f3758a201050803108703a201050804108103a20105080510c001a20105081d10cc01a2010408161078a20105080e10af01a201020815'

async def start_game_battle_royale(region, client_version, writer, key, iv):
    packet = bytes.fromhex(BR_HEX)
    try:
        proto = JXE_X.StartMatch()
        proto.ParseFromString(packet)
        if hasattr(proto.main, bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61, 12, 63, 58, 32, 39]]).decode('utf-8')) and len(proto.main.region_list) > 0:
            proto.main.region_list[0].region = region
            if len(proto.main.region_list) > 1:
                proto.main.region_list[1].region = region
        if hasattr(proto.main, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8')):
            proto.main.client_version.remote_version = client_version
        packet = proto.SerializeToString()
    except Exception:
        pass
    enc = (await aes_encrypt(packet, key, iv)).hex()
    plen = len(enc) // 2
    hl = hex(plen)[2:]
    hl = hl if len(hl) > 1 else bytes([_x ^ 83 for _x in [99]]).decode('utf-8') + hl
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
    pfx = bytes([_x ^ 83 for _x in [99, 96, 98, 106, 99, 99]]).decode('utf-8') if reg in (bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8'), bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8')) else bytes([_x ^ 83 for _x in [99, 96, 98, 103, 99, 99]]).decode('utf-8') if reg == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8') else bytes([_x ^ 83 for _x in [99, 96, 98, 102, 99, 99]]).decode('utf-8')
    final = pfx + bytes([_x ^ 83 for _x in [99]]).decode('utf-8') * (6 - len(hl)) + hl + enc
    writer.write(bytes.fromhex(final))
    await writer.drain()
    print_info(f'[BR] search sent ({plen}B) R={reg}')

def _udp_send(loop, sock_or_transport, data: bytes, addr):
    if hasattr(sock_or_transport, bytes([_x ^ 83 for _x in [32, 54, 61, 55, 39, 60]]).decode('utf-8')) and (not isinstance(sock_or_transport, socket.socket)):
        sock_or_transport.sendto(data, addr)
        return None
    return loop.sock_sendto(sock_or_transport, data, addr)

def _sync_has_ssan_zig(n):
    z = n << 1 & 18446744073709551615
    out = bytearray()
    while z >= 128:
        out.append(z & 127 | 128)
        z >>= 7
    out.append(z)
    return bytes(out)

async def has_ssan_zig(n):
    return _sync_has_ssan_zig(n)

def _uleb_raw(n):
    out = bytearray()
    while True:
        b = n & 127
        n >>= 7
        if n:
            out.append(b | 128)
        else:
            out.append(b)
            break
    return bytes(out)
_ULEB_SMALL = tuple((_uleb_raw(i) for i in range(4096)))

def _sync_uleb_encode(n):
    if 0 <= n < 4096:
        return _ULEB_SMALL[n]
    return _uleb_raw(n)

async def uleb_encode(n):
    return _sync_uleb_encode(n)

def _sync_zigzag_encode_signed(n):
    try:
        n = int(n)
    except Exception:
        n = 0
    zz = n << 1 ^ n >> 63
    if zz < 0:
        zz = -zz
    out = bytearray()
    while True:
        b = zz & 127
        zz >>= 7
        if zz:
            b |= 128
        out.append(b)
        if not zz:
            break
    return bytes(out)

async def zigzag_encode_signed(n):
    return _sync_zigzag_encode_signed(n)

def _sync_tea_enc(v0, v1, k0, k1, k2, k3):
    s = 0
    delta = _DELTA
    for _ in range(_ROUNDS):
        s = s + delta & 4294967295
        v0 = v0 + ((v1 << 4 & 4294967295) + k0 & 4294967295 ^ v1 + s & 4294967295 ^ (v1 >> 5) + k1 & 4294967295) & 4294967295
        v1 = v1 + ((v0 << 4 & 4294967295) + k2 & 4294967295 ^ v0 + s & 4294967295 ^ (v0 >> 5) + k3 & 4294967295) & 4294967295
    return (v0, v1)

async def tea_enc(v0, v1, k0, k1, k2, k3):
    return _sync_tea_enc(v0, v1, k0, k1, k2, k3)

def _sync_tea_dec(v0, v1, k0, k1, k2, k3):
    delta = _DELTA
    s = delta * _ROUNDS & 4294967295
    for _ in range(_ROUNDS):
        v1 = v1 - ((v0 << 4 & 4294967295) + k2 & 4294967295 ^ v0 + s & 4294967295 ^ (v0 >> 5) + k3 & 4294967295) & 4294967295
        v0 = v0 - ((v1 << 4 & 4294967295) + k0 & 4294967295 ^ v1 + s & 4294967295 ^ (v1 >> 5) + k1 & 4294967295) & 4294967295
        s = s - delta & 4294967295
    return (v0, v1)

async def tea_dec(v0, v1, k0, k1, k2, k3):
    return _sync_tea_dec(v0, v1, k0, k1, k2, k3)

def _sync_tea_cbc_encrypt(padded, key_bytes):
    k0, k1, k2, k3 = struct.unpack_from(bytes([_x ^ 83 for _x in [111, 103, 26]]).decode('utf-8'), key_bytes, 0)
    n = len(padded)
    out = bytearray(n)
    unpack_2I = struct.unpack_from
    pack_2I = struct.pack_into
    pc0 = pc1 = 0
    pi0 = pi1 = 0
    delta = _DELTA
    rounds = _ROUNDS
    M = 4294967295
    for i in range(0, n, 8):
        p0, p1 = unpack_2I(bytes([_x ^ 83 for _x in [111, 97, 26]]).decode('utf-8'), padded, i)
        x0 = p0 ^ pc0
        x1 = p1 ^ pc1
        v0, v1 = (x0, x1)
        s = 0
        for _ in range(rounds):
            s = s + delta & M
            v0 = v0 + ((v1 << 4 & M) + k0 & M ^ v1 + s & M ^ (v1 >> 5) + k1 & M) & M
            v1 = v1 + ((v0 << 4 & M) + k2 & M ^ v0 + s & M ^ (v0 >> 5) + k3 & M) & M
        o0 = v0 ^ pi0
        o1 = v1 ^ pi1
        pack_2I(bytes([_x ^ 83 for _x in [111, 97, 26]]).decode('utf-8'), out, i, o0, o1)
        pc0, pc1 = (o0, o1)
        pi0, pi1 = (x0, x1)
    return bytes(out)

async def tea_cbc_encrypt(padded, key_bytes):
    return _sync_tea_cbc_encrypt(padded, key_bytes)

def _sync_tea_cbc_decrypt(body, key_bytes):
    k0, k1, k2, k3 = struct.unpack_from(bytes([_x ^ 83 for _x in [111, 103, 26]]).decode('utf-8'), key_bytes, 0)
    n = len(body)
    out = bytearray(n)
    unpack_2I = struct.unpack_from
    pack_2I = struct.pack_into
    pi0 = pi1 = 0
    pc0 = pc1 = 0
    delta = _DELTA
    rounds = _ROUNDS
    M = 4294967295
    s_init = delta * rounds & M
    for i in range(0, n, 8):
        b0, b1 = unpack_2I(bytes([_x ^ 83 for _x in [111, 97, 26]]).decode('utf-8'), body, i)
        v0 = b0 ^ pi0
        v1 = b1 ^ pi1
        s = s_init
        for _ in range(rounds):
            v1 = v1 - ((v0 << 4 & M) + k2 & M ^ v0 + s & M ^ (v0 >> 5) + k3 & M) & M
            v0 = v0 - ((v1 << 4 & M) + k0 & M ^ v1 + s & M ^ (v1 >> 5) + k1 & M) & M
            s = s - delta & M
        pack_2I(bytes([_x ^ 83 for _x in [111, 97, 26]]).decode('utf-8'), out, i, v0 ^ pc0, v1 ^ pc1)
        pc0, pc1 = (b0, b1)
        pi0, pi1 = (v0, v1)
    return bytes(out)

async def tea_cbc_decrypt(body, key_bytes):
    return _sync_tea_cbc_decrypt(body, key_bytes)

def _sync_build_padded(content):
    pad_len = (8 - (len(content) + 10) % 8) % 8
    return bytes([pad_len, 0, 0]) + b'\x00' * pad_len + content + b'\x00' * 7

async def build_padded(content):
    return _sync_build_padded(content)

def _sync_encode_header(layout, so, cmd, oid, flags, length, k, v80):
    out = bytearray()
    for code in layout:
        if code == 0:
            val = so
        elif code == 1:
            val = cmd
        elif code == 2:
            val = oid
        elif code == 3:
            val = flags
        else:
            val = length
        if _FIELD_SIZES[code] == 1:
            out.append(val & 255 ^ k)
        else:
            v = (val & 65535 ^ v80) & 65535
            out.append(v & 255)
            out.append(v >> 8 & 255)
    return bytes(out)

async def encode_header(layout, so, cmd, oid, flags, length, k, v80):
    return _sync_encode_header(layout, so, cmd, oid, flags, length, k, v80)

def _sync_crc7_buff(crc, buf):
    c = crc & 127
    tbl = CRC7_TABLE
    for b in buf:
        c = tbl[(c << 1 ^ b) & 255]
    return c & 127

async def crc7_buff(crc, buf):
    return _sync_crc7_buff(crc, buf)

def _sync_sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    k = key[0]
    v80 = (k << 8 | k) & 65535
    body = _sync_tea_cbc_encrypt(_sync_build_padded(content), key) if encrypted else content
    hdr = _sync_encode_header(layout, so, cmd, oid, flags, len(body), k, v80)
    pkt = bytearray(2 + len(hdr) + len(body))
    pkt[0] = msg_key
    pkt[2:2 + len(hdr)] = hdr
    pkt[2 + len(hdr):] = body
    pkt[1] = _sync_crc7_buff(0, memoryview(pkt)[2:]) & 127
    return bytes(pkt)

async def sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    return _sync_sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=encrypted)

def _sync_build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    k = key[0]
    v80 = (k << 8 | k) & 65535
    body = _sync_tea_cbc_encrypt(_sync_build_padded(content), key) if encrypted else content
    hdr = _sync_encode_header(layout, so, cmd, oid, flags, len(body), k, v80)
    pkt = bytearray(2 + len(hdr) + len(body))
    pkt[0] = msg_key
    pkt[2:2 + len(hdr)] = hdr
    pkt[2 + len(hdr):] = body
    pkt[1] = _sync_crc7_buff(0, memoryview(pkt)[2:]) & 127
    return bytes(pkt)

async def build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    return _sync_build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=encrypted)
_LAYOUT_CACHE: Dict[str, Tuple[list, list]] = {}

def _sync_layouts_from_mask(mask):
    ms = str(mask).strip()
    cached = _LAYOUT_CACHE.get(ms)
    if cached is not None:
        return cached
    ru = [int(c) for c in ms]
    nr = [c for c in ru if c != 2]
    res = (ru, nr)
    if len(_LAYOUT_CACHE) < 1024:
        _LAYOUT_CACHE[ms] = res
    return res

async def layouts_from_mask(mask):
    return _sync_layouts_from_mask(mask)

def _sync_build_hello_packet(text, key, layout):
    data = text.encode(bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8'))
    if len(data) > 25:
        raise ValueError(bytes([_x ^ 83 for _x in [39, 60, 60, 115, 63, 60, 61, 52]]).decode('utf-8'))
    content = b'\x10\x00\x00\x00' + data + b'\x00' * (29 - 4 - len(data))
    k = key[0] if key else 10
    v80 = (k << 8 | k) & 65535
    layout = [int(c) for c in str(layout).strip()] if isinstance(layout, str) else list(layout)
    padded = _sync_build_padded(content)
    enc_body = _sync_tea_cbc_encrypt(padded, key)
    hdr = _sync_encode_header(layout, 1, 1, 0, 1, len(enc_body), k, v80)
    pkt = bytearray(2 + len(hdr) + len(enc_body))
    pkt[0] = 99
    pkt[2:2 + len(hdr)] = hdr
    pkt[2 + len(hdr):] = enc_body
    pkt[1] = _sync_crc7_buff(0, memoryview(pkt)[2:]) & 127
    return bytes(pkt).hex()

async def build_hello_packet(text, key, layout):
    return _sync_build_hello_packet(text, key, layout)

def _sync_classify(frame):
    cmd = frame['cmd']
    name = MESSAGE_ID_TO_NAME.get(cmd, f'UNKNOWN_{cmd}')
    if name == bytes([_x ^ 83 for _x in [6, 23, 3, 12, 27, 22, 31, 31, 28]]).decode('utf-8'):
        return bytes([_x ^ 83 for _x in [27, 22, 31, 31, 28]]).decode('utf-8')
    if name == bytes([_x ^ 83 for _x in [6, 23, 3, 12, 18, 16, 24]]).decode('utf-8'):
        return bytes([_x ^ 83 for _x in [18, 16, 24]]).decode('utf-8')
    if name == bytes([_x ^ 83 for _x in [6, 23, 3, 12, 3, 26, 29, 20]]).decode('utf-8'):
        return bytes([_x ^ 83 for _x in [3, 26, 29, 20]]).decode('utf-8')
    if name == bytes([_x ^ 83 for _x in [1, 6, 23, 3, 12, 25, 28, 26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8'):
        return bytes([_x ^ 83 for _x in [25, 28, 26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8')
    if name.startswith(bytes([_x ^ 83 for _x in [1, 6, 23, 3, 12]]).decode('utf-8')):
        return name
    if name.startswith(bytes([_x ^ 83 for _x in [6, 23, 3, 12]]).decode('utf-8')):
        return name
    return bytes([_x ^ 83 for _x in [23, 18, 7, 18]]).decode('utf-8')

async def classify(frame):
    return _sync_classify(frame)

def _sync_reply_for(frame, key, mask, ack_key=104, ping_key=109, hello_key=91, ack_style='short'):
    _, nr = _sync_layouts_from_mask(mask)
    typ = _sync_classify(frame)
    if typ == bytes([_x ^ 83 for _x in [27, 22, 31, 31, 28]]).decode('utf-8'):
        if ack_style == bytes([_x ^ 83 for _x in [54, 48, 59, 60]]).decode('utf-8'):
            content = frame['content'] if frame['content'] else b'\x10\x00\x00\x00'
            return (typ, _sync_build_packet(hello_key, nr, 1, 1, None, 1, content, key))
        return (typ, _sync_build_packet(ack_key, nr, 0, 2, None, 1, b'\x01\x00', key))
    if typ == bytes([_x ^ 83 for _x in [18, 16, 24]]).decode('utf-8'):
        content = frame['content'] if frame['content'] else b'\x01\x00'
        return (typ, _sync_build_packet(ack_key, nr, 0, 2, None, 1, content, key))
    if typ == bytes([_x ^ 83 for _x in [3, 26, 29, 20]]).decode('utf-8'):
        c = frame['content']
        counter = c[:4] if len(c) >= 4 else c
        return (typ, _sync_build_packet(ping_key, nr, 0, 3, None, 0, counter + b'\x00\x00\x00', key, encrypted=False))
    if typ == bytes([_x ^ 83 for _x in [25, 28, 26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8'):
        return (typ, _sync_build_packet(ack_key, nr, 0, 2, None, 1, b'\x02\x00', key))
    return (typ, None)

async def reply_for(frame, key, mask, ack_key=104, ping_key=109, hello_key=91, ack_style='short'):
    return _sync_reply_for(frame, key, mask, ack_key=ack_key, ping_key=ping_key, hello_key=hello_key, ack_style=ack_style)
_PROC_T0 = time.monotonic()

async def keepalive_ping(sock, ip, port, key_bytes, mask, stop_event):
    nr = _sync_layouts_from_mask(mask)[1]
    ping_keys = [102, 109, 105, 108, 107, 110, 111, 112]
    loop = asyncio.get_running_loop()
    i = 0
    while not stop_event.is_set():
        pk = ping_keys[i % len(ping_keys)]
        counter = int((time.monotonic() - _PROC_T0) * 1000) + 120000 & 4294967295
        pkt = _sync_build_packet(pk, nr, 0, 3, None, 0, struct.pack(bytes([_x ^ 83 for _x in [111, 26]]).decode('utf-8'), counter) + b'\x00\x00', key_bytes, encrypted=False)
        try:
            res = _udp_send(loop, sock, pkt, (ip, port))
            if res is not None:
                await res
        except Exception:
            pass
        i += 1
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=bypass_packet_jitter(3.0, 0.4))
        except asyncio.TimeoutError:
            pass

def _sync_try_header(buf, layout, k, v80):
    off = 2
    n = len(buf)
    out = {}
    for code in layout:
        size = _FIELD_SIZES[code]
        if off + size > n:
            return None
        out[_FIELD_NAMES[code]] = buf[off] ^ k if size == 1 else ((buf[off] | buf[off + 1] << 8) ^ v80) & 65535
        off += size
    out['headerLen'] = off
    return out

async def try_header(buf, layout, k, v80):
    return _sync_try_header(buf, layout, k, v80)

def _sync_oicq_unpad(padded):
    if not padded or len(padded) < 8:
        return None
    if padded[-7:] != b'\x00\x00\x00\x00\x00\x00\x00':
        return None
    pad_len = padded[0] & 7
    s = 3 + pad_len
    e = len(padded) - 7
    return padded[s:e] if s < e else b''

async def oicq_unpad(padded):
    return _sync_oicq_unpad(padded)

def _sync_decode_packet(packet, key, mask=None, needed_cmds=None):
    data = bytes(packet) if isinstance(packet, (bytes, bytearray, memoryview)) else bytes.fromhex(packet)
    n = len(data)
    if n < 8:
        return None
    k = key[0]
    v80 = (k << 8 | k) & 65535
    crc_ok = None
    candidates = []
    if mask:
        ru, nr = _sync_layouts_from_mask(mask)
        layouts = ((bytes([_x ^ 83 for _x in [1, 6, 23, 3]]).decode('utf-8'), ru), (bytes([_x ^ 83 for _x in [61, 60, 61, 1, 6, 23, 3]]).decode('utf-8'), nr))
    else:
        layouts = [(bytes([_x ^ 83 for _x in [1, 6, 23, 3]]).decode('utf-8'), list(p)) for p in itertools.permutations([0, 1, 2, 3, 4])]
        layouts += [(bytes([_x ^ 83 for _x in [61, 60, 61, 1, 6, 23, 3]]).decode('utf-8'), list(p)) for p in itertools.permutations([0, 1, 3, 4])]
    for kind, layout in layouts:
        f = _sync_try_header(data, layout, k, v80)
        if not f:
            continue
        if f['flags'] > 7 or f['sendOption'] > 7:
            continue
        if f['flags'] & 4:
            if f['headerLen'] + 3 > n:
                continue
            ack_ext = 3 + (data[f['headerLen'] + 2] ^ k)
        else:
            ack_ext = 0
        hdr_len = f['headerLen'] + ack_ext
        if hdr_len + f['length'] != n:
            continue
        cmd = f['cmd']
        if needed_cmds is not None:
            if cmd not in needed_cmds:
                return {bytes([_x ^ 83 for _x in [56, 58, 61, 55]]).decode('utf-8'): kind, bytes([_x ^ 83 for _x in [63, 50, 42, 60, 38, 39]]).decode('utf-8'): layout, bytes([_x ^ 83 for _x in [59, 54, 50, 55, 54, 33, 31, 54, 61]]).decode('utf-8'): hdr_len, bytes([_x ^ 83 for _x in [62, 32, 52, 24, 54, 42]]).decode('utf-8'): data[0], bytes([_x ^ 83 for _x in [48, 62, 55]]).decode('utf-8'): cmd, bytes([_x ^ 83 for _x in [53, 63, 50, 52, 32]]).decode('utf-8'): f['flags'], bytes([_x ^ 83 for _x in [32, 54, 61, 55, 28, 35, 39, 58, 60, 61]]).decode('utf-8'): f['sendOption'], bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8'): f.get(bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8')), bytes([_x ^ 83 for _x in [63, 54, 61, 52, 39, 59]]).decode('utf-8'): f['length'], bytes([_x ^ 83 for _x in [48, 60, 61, 39, 54, 61, 39]]).decode('utf-8'): b'', bytes([_x ^ 83 for _x in [48, 33, 48, 28, 56]]).decode('utf-8'): True, bytes([_x ^ 83 for _x in [32, 48, 60, 33, 54]]).decode('utf-8'): 2, bytes([_x ^ 83 for _x in [39, 60, 39, 50, 63]]).decode('utf-8'): n}
            if cmd == MSG_PLAYER_STATE_SYNC and (not f['flags'] & 1):
                flen = f['length']
                if flen < 16 or data[hdr_len] != 0 or data[hdr_len + 1] != 2:
                    return {bytes([_x ^ 83 for _x in [56, 58, 61, 55]]).decode('utf-8'): kind, bytes([_x ^ 83 for _x in [63, 50, 42, 60, 38, 39]]).decode('utf-8'): layout, bytes([_x ^ 83 for _x in [59, 54, 50, 55, 54, 33, 31, 54, 61]]).decode('utf-8'): hdr_len, bytes([_x ^ 83 for _x in [62, 32, 52, 24, 54, 42]]).decode('utf-8'): data[0], bytes([_x ^ 83 for _x in [48, 62, 55]]).decode('utf-8'): cmd, bytes([_x ^ 83 for _x in [53, 63, 50, 52, 32]]).decode('utf-8'): f['flags'], bytes([_x ^ 83 for _x in [32, 54, 61, 55, 28, 35, 39, 58, 60, 61]]).decode('utf-8'): f['sendOption'], bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8'): f.get(bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8')), bytes([_x ^ 83 for _x in [63, 54, 61, 52, 39, 59]]).decode('utf-8'): flen, bytes([_x ^ 83 for _x in [48, 60, 61, 39, 54, 61, 39]]).decode('utf-8'): b'', bytes([_x ^ 83 for _x in [48, 33, 48, 28, 56]]).decode('utf-8'): True, bytes([_x ^ 83 for _x in [32, 48, 60, 33, 54]]).decode('utf-8'): 2, bytes([_x ^ 83 for _x in [39, 60, 39, 50, 63]]).decode('utf-8'): n}
        if crc_ok is None:
            crc_ok = data[1] & 127 == _sync_crc7_buff(0, memoryview(data)[2:])
        body = data[hdr_len:hdr_len + f['length']]
        if f['flags'] & 1:
            if needed_cmds is not None and cmd not in needed_cmds:
                content = b''
            else:
                if len(body) < 8 or len(body) % 8 != 0:
                    continue
                padded = _sync_tea_cbc_decrypt(body, key)
                content = _sync_oicq_unpad(padded)
                if content is None:
                    continue
        else:
            content = body
        score = (1 if crc_ok else 0) + (1 if content is not None else 0)
        cand = {bytes([_x ^ 83 for _x in [56, 58, 61, 55]]).decode('utf-8'): kind, bytes([_x ^ 83 for _x in [63, 50, 42, 60, 38, 39]]).decode('utf-8'): layout, bytes([_x ^ 83 for _x in [59, 54, 50, 55, 54, 33, 31, 54, 61]]).decode('utf-8'): hdr_len, bytes([_x ^ 83 for _x in [62, 32, 52, 24, 54, 42]]).decode('utf-8'): data[0], bytes([_x ^ 83 for _x in [48, 62, 55]]).decode('utf-8'): cmd, bytes([_x ^ 83 for _x in [53, 63, 50, 52, 32]]).decode('utf-8'): f['flags'], bytes([_x ^ 83 for _x in [32, 54, 61, 55, 28, 35, 39, 58, 60, 61]]).decode('utf-8'): f['sendOption'], bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8'): f.get(bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8')), bytes([_x ^ 83 for _x in [63, 54, 61, 52, 39, 59]]).decode('utf-8'): f['length'], bytes([_x ^ 83 for _x in [48, 60, 61, 39, 54, 61, 39]]).decode('utf-8'): content, bytes([_x ^ 83 for _x in [48, 33, 48, 28, 56]]).decode('utf-8'): crc_ok, bytes([_x ^ 83 for _x in [32, 48, 60, 33, 54]]).decode('utf-8'): score, bytes([_x ^ 83 for _x in [39, 60, 39, 50, 63]]).decode('utf-8'): n}
        if mask and crc_ok:
            return cand
        candidates.append(cand)
    if not candidates:
        return None
    if len(candidates) > 1:
        candidates.sort(key=lambda c: c['score'], reverse=True)
    return candidates[0]

async def decode_packet(packet, key, mask=None):
    return _sync_decode_packet(packet, key, mask=mask)

async def build_match_startup_packets(token, udp_key, match_code, account_id, block_val, server_ip='', region='ID', client_version='1.132.21', client_version_code='2019121229', access_token='', mode_id=BR_MODE_ID, map_id=BR_MAP_ID, client_launch_ticks=None):
    token = token.strip()
    udp_key = bytes.fromhex(udp_key)
    match_code = [int(ch) for ch in str(match_code).strip()]
    thunder_jwt = token[:660] if len(token) > 660 else token
    sharma_jwt = token[660:] if len(token) > 660 else ''
    eth = thunder_jwt.encode() if isinstance(thunder_jwt, str) else thunder_jwt
    esh = sharma_jwt.encode() if isinstance(sharma_jwt, str) else sharma_jwt
    garena420 = _sync_has_ssan_zig(len(eth)) + eth
    reg = str(region).upper() if region else bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8')
    if client_launch_ticks is None:
        client_launch_ticks = int((time.time() - random.uniform(25.0, 90.0)) * 10000000) + 621355968000000000
    csoversea_block = bytes.fromhex('ca0163736f7665727365612e7374726f6e67686f6c642e66726565666972656d6f62696c652e636f6d3b302e302e302e303b33342e3132362e37362e34353b33342e38372e3137372e31343b33342e38372e3137302e3233303b33352e3138352e3138332e3537000000000000010000000000000000000000000100000000000100000000030200') + _sync_has_ssan_zig(int(client_launch_ticks)) + b'\x02\x00'
    mid = bytes.fromhex(bytes([_x ^ 83 for _x in [99, 99, 99, 99, 99, 99, 99, 99, 99, 98, 99, 98, 99, 98, 99, 98, 99, 96, 99, 98, 99, 98]]).decode('utf-8')) + _sync_has_ssan_zig(len(reg)) + reg.encode()
    mid += bytes.fromhex(bytes([_x ^ 83 for _x in [99, 99, 99, 98, 99, 96, 99, 99, 99, 98, 99, 99, 99, 99, 99, 103]]).decode('utf-8'))
    mid += _sync_has_ssan_zig(len(client_version)) + client_version.encode()
    mid += _sync_has_ssan_zig(len(client_version_code)) + client_version_code.encode()
    mid += csoversea_block
    clean_ip = server_ip.split(bytes([_x ^ 83 for _x in [105]]).decode('utf-8'))[0] if server_ip else bytes([_x ^ 83 for _x in [99, 125, 99, 125, 99, 125, 99]]).decode('utf-8')
    mid += _sync_has_ssan_zig(len(clean_ip)) + clean_ip.encode()
    if access_token:
        clean_acc = access_token.strip()
        mid += _sync_has_ssan_zig(len(clean_acc)) + clean_acc.encode()
    mid += _sync_has_ssan_zig(len(esh)) + esh
    tg = _sync_uleb_encode(int(account_id)) + _sync_uleb_encode(int(block_val)) + _sync_uleb_encode(1) + _sync_uleb_encode(int(mode_id)) + _sync_uleb_encode(int(block_val)) + _sync_uleb_encode(int(map_id)) + mid
    process = _sync_sv_frame(94, match_code, 2, 447, 0, 1, garena420, udp_key)
    loading = _sync_sv_frame(90, match_code, 2, 448, 1, 1, tg, udp_key)
    return (process.hex(), loading.hex())

async def build_movement_packet_2001(key_bytes, msg_key, player_state, x, y, z, tick, counter, move_state, account_uid, room_code, phase='arena'):
    if phase == bytes([_x ^ 83 for _x in [52, 50, 62, 54]]).decode('utf-8'):
        TAIL = b'\x00' * 7 + b'\x93\xca\xd5\xf9\x0b' + b'\x8e\xfe\xfc\xf7\x0b' + b'\xf4\xe0\xfe\xf7\x03' + b'\x00\x00'
    else:
        TAIL = b'\x00' * 7 + b'\xbd\xb6\xe1\xf3\x03' + b'\x00' + b'\xc4\xb6\xe1\xfb\x0b' + b'\x00\x00'
    body = bytearray()
    body += await uleb_encode(int(account_uid))
    body += await uleb_encode(int(player_state))
    body += await zigzag_encode_signed(int(x))
    body += await zigzag_encode_signed(int(y))
    body += await zigzag_encode_signed(int(z))
    body += b'\x00'
    body += await uleb_encode(int(move_state))
    body += TAIL
    body += await uleb_encode(int(tick))
    body += b'\x00\x00\x00'
    body += await uleb_encode(int(counter))
    body = bytes(body)
    k = key_bytes[0]
    v80 = (k << 8 | k) & 65535
    h = bytearray()
    h.append(msg_key & 255)
    h.append(0)
    h.append(0 ^ k)
    h += ((2001 ^ v80) & 65535).to_bytes(2, bytes([_x ^ 83 for _x in [63, 58, 39, 39, 63, 54]]).decode('utf-8'))
    h += ((len(body) ^ v80) & 65535).to_bytes(2, bytes([_x ^ 83 for _x in [63, 58, 39, 39, 63, 54]]).decode('utf-8'))
    h.append(0 ^ k)
    h[1] = await crc7_buff(0, bytes(h[2:]) + body) & 127
    return bytes(h) + body

class MovementTracker:
    PLAYER_STATE = {bytes([_x ^ 83 for _x in [58, 55, 63, 54]]).decode('utf-8'): 0, bytes([_x ^ 83 for _x in [36, 50, 63, 56]]).decode('utf-8'): 1, bytes([_x ^ 83 for _x in [33, 38, 61]]).decode('utf-8'): 2, bytes([_x ^ 83 for _x in [32, 35, 33, 58, 61, 39]]).decode('utf-8'): 3, bytes([_x ^ 83 for _x in [57, 38, 62, 35]]).decode('utf-8'): 4, bytes([_x ^ 83 for _x in [48, 33, 60, 38, 48, 59]]).decode('utf-8'): 5, bytes([_x ^ 83 for _x in [35, 33, 60, 61, 54]]).decode('utf-8'): 6}

    def __init__(self, pattern='circle', radius=180):
        self.pattern = pattern
        self.radius = int(radius)
        self.tick = 0
        self.counter = 0
        self.angle = random.uniform(0, 6.2832)
        self.speed_multiplier = 1.0
        self.dir_flip = 1
        self._next_speed_roll = time.time()
        self.state = bytes([_x ^ 83 for _x in [36, 50, 63, 56]]).decode('utf-8')
        self.state_start = time.time()
        self.state_duration = random.uniform(2.0, 4.0)
        self._roll_new_speed()

    def _roll_new_speed(self):
        try:
            lo, hi = (float(MOVEMENT_SPEED_MIN), float(MOVEMENT_SPEED_MAX))
            if hi < lo:
                lo, hi = (hi, lo)
            self.speed_multiplier = round(random.uniform(lo, hi), 2)
        except Exception:
            self.speed_multiplier = 1.0
        self._next_speed_roll = time.time() + MOVEMENT_UPDATE_SPEED_EVERY

    def _pick_next_state(self):
        r = random.random()
        ci = MOVEMENT_STATE_IDLE_CHANCE
        cw = ci + MOVEMENT_STATE_WALK_CHANCE
        cr = cw + MOVEMENT_STATE_RUN_CHANCE
        cs = cr + MOVEMENT_STATE_SPRINT_CHANCE
        cj = cs + MOVEMENT_STATE_JUMP_CHANCE
        cc = cj + MOVEMENT_STATE_CROUCH_CHANCE
        if r < ci:
            return (bytes([_x ^ 83 for _x in [58, 55, 63, 54]]).decode('utf-8'), random.uniform(0.6, 1.6))
        elif r < cw:
            return (bytes([_x ^ 83 for _x in [36, 50, 63, 56]]).decode('utf-8'), random.uniform(1.6, 3.0))
        elif r < cr:
            return (bytes([_x ^ 83 for _x in [33, 38, 61]]).decode('utf-8'), random.uniform(2.0, 4.0))
        elif r < cs:
            return (bytes([_x ^ 83 for _x in [32, 35, 33, 58, 61, 39]]).decode('utf-8'), random.uniform(1.2, 2.5))
        elif r < cj:
            return (bytes([_x ^ 83 for _x in [57, 38, 62, 35]]).decode('utf-8'), random.uniform(0.35, 0.65))
        elif r < cc:
            return (bytes([_x ^ 83 for _x in [48, 33, 60, 38, 48, 59]]).decode('utf-8'), random.uniform(1.2, 2.5))
        else:
            return (bytes([_x ^ 83 for _x in [35, 33, 60, 61, 54]]).decode('utf-8'), random.uniform(1.5, 3.5))

    def _generate_movement(self):
        p = (self.pattern or bytes([_x ^ 83 for _x in [48, 58, 33, 48, 63, 54]]).decode('utf-8')).lower()
        x = y = z = 0
        ms = 0
        if p == bytes([_x ^ 83 for _x in [48, 58, 33, 48, 63, 54]]).decode('utf-8'):
            self.angle += 0.35 * self.dir_flip
            if self.angle > 6.2832:
                self.angle -= 6.2832
            elif self.angle < 0:
                self.angle += 6.2832
            x = int(self.radius * random.uniform(0.9, 1.1) * (1.0 if self.angle % 3.14 < 1.57 else -1.0))
            y = int(self.radius * random.uniform(0.4, 0.6))
            z = int(self.radius * random.uniform(0.9, 1.1) * (1.0 if self.angle % 6.28 < 3.14 else -1.0))
            ms = 15
        else:
            x = random.randint(-self.radius, self.radius)
            y = random.randint(-40, 40)
            z = random.randint(-self.radius, self.radius)
            ms = random.choice([1, 2, 4, 8, 15])
        return (x, y, z, ms)

    def next(self):
        now = time.time()
        if now >= self._next_speed_roll:
            self._roll_new_speed()
        if now - self.state_start > self.state_duration:
            old = self.state
            self.state, self.state_duration = self._pick_next_state()
            self.state_start = now
            if old != self.state:
                print_info(f'[MOVE] {old} -> {self.state} ({self.state_duration:.2f}s)')
        self.tick = self.tick + 1 & 4294967295
        self.counter = self.counter + 1 & 4294967295
        ps = self.PLAYER_STATE.get(self.state, 1)
        if self.state in (bytes([_x ^ 83 for _x in [58, 55, 63, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 33, 60, 38, 48, 59]]).decode('utf-8'), bytes([_x ^ 83 for _x in [35, 33, 60, 61, 54]]).decode('utf-8')):
            x = y = z = 0
            move_state = 0
        else:
            x, y, z, move_state = self._generate_movement()
        return (ps, x, y, z, move_state, self.tick, self.counter, self.speed_multiplier, self.state)

async def movement_worker(sock, ip, port, udp_key_bytes, match_code, account_id, stop_event, match_index):
    loop = asyncio.get_event_loop()
    addr = (ip, port)
    tracker = MovementTracker(pattern=MOVEMENT_PATTERN, radius=MOVEMENT_RADIUS)
    sent = 0
    try:
        await asyncio.sleep(bypass_jitter(3.0, 0.5))
        while not stop_event.is_set():
            try:
                ps, x, y, z, ms, tick, cnt, sm, st = tracker.next()
                pkt = await build_movement_packet_2001(udp_key_bytes, 107, ps, x, y, z, tick, cnt, ms, account_id, match_code, phase=bytes([_x ^ 83 for _x in [50, 33, 54, 61, 50]]).decode('utf-8'))
                await loop.sock_sendto(sock, pkt, addr)
                sent += 1
                if sent % 30 == 0:
                    print_info(f'[MOVE] #{match_index} sent={sent} {st}({ps}) rate={sm}x')
                base = MOVEMENT_TICK_MS / 1000.0
                try:
                    smx = max(0.7, min(float(sm), 1.6))
                except Exception:
                    smx = 1.0
                wait = max(0.1, min(base / smx, 0.4))
                wait = bypass_packet_jitter(wait, 0.2)
                try:
                    await asyncio.wait_for(stop_event.wait(), timeout=wait)
                    break
                except asyncio.TimeoutError:
                    pass
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(0.5)
    except asyncio.CancelledError:
        pass
    finally:
        print_info(f'[MOVE] #{match_index} stopped sent={sent}')

async def send_anti_afk_fire(sock, addr, udp_key_bytes, match_code, account_id):
    try:
        _, nr = _sync_layouts_from_mask(match_code)
        try:
            pid = int(account_id)
        except Exception:
            pid = 0
        ts = int(time.time() * 1000) & 4294967295
        wid = random.choice([101, 102, 103, 201, 202])
        fire = struct.pack(bytes([_x ^ 83 for _x in [111, 26, 26, 27, 17]]).decode('utf-8'), pid & 4294967295, ts, wid, 1)
        fp = _sync_build_packet(104, nr, 0, 104, None, 0, fire, udp_key_bytes, encrypted=False)
        loop = asyncio.get_running_loop()
        res = _udp_send(loop, sock, fp, addr)
        if res is not None:
            await res
        await asyncio.sleep(bypass_jitter(random.uniform(0.15, 0.3), 0.05))
        stop = struct.pack(bytes([_x ^ 83 for _x in [111, 26, 26, 27, 17]]).decode('utf-8'), pid & 4294967295, ts + 200, wid, 0)
        sp = _sync_build_packet(104, nr, 0, 105, None, 0, stop, udp_key_bytes, encrypted=False)
        res2 = _udp_send(loop, sock, sp, addr)
        if res2 is not None:
            await res2
        return True
    except Exception:
        return False

async def anti_afk_worker(sock, ip, port, udp_key_bytes, match_code, account_id, stop_event, match_index):
    addr = (ip, port)
    fires = 0
    try:
        await asyncio.sleep(bypass_jitter(6.0, 0.8))
        while not stop_event.is_set():
            try:
                if await send_anti_afk_fire(sock, addr, udp_key_bytes, match_code, account_id):
                    fires += 1
                w = random.uniform(ANTI_AFK_MIN_INTERVAL, ANTI_AFK_MAX_INTERVAL)
                w = bypass_packet_jitter(w, 0.25)
                try:
                    await asyncio.wait_for(stop_event.wait(), timeout=w)
                    break
                except asyncio.TimeoutError:
                    pass
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(1.0)
    except asyncio.CancelledError:
        pass
    finally:
        if DEBUG_TEAM_PACKETS and fires > 0:
            print_info(f'[AFK] #{match_index} Fires={fires}')

def read_varint(data: bytes, offset: int) -> Tuple[int, int]:
    r, s = (0, 0)
    while True:
        if offset >= len(data):
            raise IndexError(bytes([_x ^ 83 for _x in [60, 53, 53, 32, 54, 39, 115, 60, 38, 39, 115, 60, 53, 115, 49, 60, 38, 61, 55, 32]]).decode('utf-8'))
        b = data[offset]
        offset += 1
        r |= (b & 127) << s
        if not b & 128:
            break
        s += 7
    return (r, offset)
MSG_PLAYER_STATE_SYNC = next((mid for mid, name in MESSAGE_ID_TO_NAME.items() if name == bytes([_x ^ 83 for _x in [6, 23, 3, 12, 3, 31, 18, 10, 22, 1, 12, 0, 7, 18, 7, 22, 12, 0, 10, 29, 16]]).decode('utf-8')), 2001)
_ZIGZAG_SMALL = tuple((_sync_uleb_encode((i << 1 ^ i >> 63) & 18446744073709551615) for i in range(-2048, 2048)))

def _sync_zigzag_encode(n):
    if -2048 <= n < 2048:
        return _ZIGZAG_SMALL[n + 2048]
    z = (n << 1 ^ n >> 63) & 18446744073709551615
    return _sync_uleb_encode(z)

async def zigzag_encode(n):
    return _sync_zigzag_encode(n)

def zigzag_decode(n):
    return n >> 1 ^ -(n & 1)

def read_varints(buf):
    out = []
    off = 0
    while off < len(buf):
        v, off = read_varint(buf, off)
        out.append(v)
    return out

def float_to_u32(f):
    return struct.unpack(bytes([_x ^ 83 for _x in [111, 26]]).decode('utf-8'), struct.pack(bytes([_x ^ 83 for _x in [111, 53]]).decode('utf-8'), float(f) + 0.0))[0]
AUTO_MOVE_SPAWN_TIMEOUT = 15.0
AUTO_MOVE_TICK_INTERVAL = 0.16
AUTO_MOVE_DEFAULT_RTT = 45
AUTO_MOVE_MSG_KEYS = [100, 101, 102, 103, 104, 105, 106, 107, 108, 109]
AUTO_MOVE_RUN_SPEED = 450.0
AUTO_MOVE_TURN_PER_TICK = 18.0
AUTO_MOVE_RADIUS = 2500.0
ENABLE_LEGACY_ANTI_AFK_FIRE = False

class MoveState:

    def __init__(self):
        self.session_start = time.time()
        self.slot = None
        self.server_pos = None
        self.server_physx_state = None
        self.server_vel_y = 0
        self.server_update_seq = 0
        self.pending_ack = None
        self.rtt_ms = None
        self.ping_sent = {}
        self.cmd_counts = collections.Counter()
        self.undecoded = 0
        self.last_2001_head = None
        self.owner_uid = None

    def diagnostics(self):
        top = bytes([_x ^ 83 for _x in [127, 115]]).decode('utf-8').join((f'{c}x{n}' for c, n in self.cmd_counts.most_common(10))) or bytes([_x ^ 83 for _x in [61, 60, 61, 54]]).decode('utf-8')
        return f'cmds[{top}] | undecoded {self.undecoded} | 2001 seq {self.server_update_seq} | slot {self.slot}'

    def on_server_frame(self, frame):
        self.cmd_counts[frame['cmd']] += 1
        if frame.get(bytes([_x ^ 83 for _x in [56, 58, 61, 55]]).decode('utf-8')) == bytes([_x ^ 83 for _x in [1, 6, 23, 3]]).decode('utf-8') and frame.get(bytes([_x ^ 83 for _x in [60, 33, 55, 54, 33, 26, 55]]).decode('utf-8')) is not None:
            oid = frame['orderId']
            if self.pending_ack is None or oid - self.pending_ack & 65535 < 32768:
                self.pending_ack = oid
        if frame['cmd'] == MSG_PLAYER_STATE_SYNC:
            self._on_own_state(frame['content'] or b'')
        elif frame['cmd'] == 3:
            c = frame['content'] or b''
            if len(c) >= 4:
                sent = self.ping_sent.pop(struct.unpack_from(bytes([_x ^ 83 for _x in [111, 26]]).decode('utf-8'), c, 0)[0], None)
                if sent is not None:
                    self.rtt_ms = int((time.time() - sent) * 1000)

    def _on_own_state(self, content):
        if not content or len(content) < 16 or content[0] != 0 or (content[1] != 2):
            return
        try:
            v = read_varints(content)
        except Exception:
            self.last_2001_head = f'unparseable {content[:12].hex()}'
            return
        self.last_2001_head = v[:4]
        if len(v) < 16 or v[0] != 0 or v[1] != 2:
            return
        self.slot = v[2]
        self.server_pos = (zigzag_decode(v[3]), zigzag_decode(v[4]), zigzag_decode(v[5]))
        self.server_vel_y = zigzag_decode(v[12])
        self.server_physx_state = v[14]
        self.server_update_seq += 1
_LIVE_UDP_GAMES = 0
_UDP_NEEDED_CMDS = frozenset((1, 2, 3, 100, 101, 103, 107, MSG_PLAYER_STATE_SYNC))

def _adaptive_move_interval() -> float:
    n = _LIVE_UDP_GAMES
    if _IS_LOW_CORE_ENV:
        if n <= 14:
            return AUTO_MOVE_TICK_INTERVAL
        return min(0.36, AUTO_MOVE_TICK_INTERVAL + (n - 14) * 0.005)
    if n <= 24:
        return AUTO_MOVE_TICK_INTERVAL
    return min(0.32, AUTO_MOVE_TICK_INTERVAL + (n - 24) * 0.004)

def _sync_build_player_state_sync_2001(key_bytes, mask, msg_key, slot, pos, stick, move_input, vel, physx_state, physx_pose, facing, net_tick, counter_ms, ack_order=None):
    body = bytearray()
    body += _sync_uleb_encode(5 << 24 | int(slot))
    for value in (*pos, *stick, *move_input, *vel):
        body += _sync_zigzag_encode(int(round(value)))
    body += _sync_uleb_encode(int(physx_state))
    body += _sync_uleb_encode(int(physx_pose))
    body += struct.pack(bytes([_x ^ 83 for _x in [111, 26]]).decode('utf-8'), float_to_u32(facing[0]))
    body += struct.pack(bytes([_x ^ 83 for _x in [111, 26]]).decode('utf-8'), float_to_u32(facing[2]))
    body += _sync_uleb_encode(int(net_tick))
    body += b'\x00\x00\x00'
    body += _sync_uleb_encode(int(counter_ms))
    k = key_bytes[0]
    v80 = (k << 8 | k) & 65535
    flags = 4 if ack_order is not None else 0
    nr = _sync_layouts_from_mask(mask)[1]
    hdr = bytearray([msg_key & 255, 0])
    hdr += _sync_encode_header(nr, 0, MSG_PLAYER_STATE_SYNC, None, flags, len(body), k, v80)
    if ack_order is not None:
        a = (int(ack_order) & 65535 ^ v80) & 65535
        hdr += bytes([a & 255, a >> 8, k])
    packet = bytearray(hdr) + body
    packet[1] = _sync_crc7_buff(0, memoryview(packet)[2:]) & 127
    return bytes(packet)

async def build_player_state_sync_2001(key_bytes, mask, msg_key, slot, pos, stick, move_input, vel, physx_state, physx_pose, facing, net_tick, counter_ms, ack_order=None):
    return _sync_build_player_state_sync_2001(key_bytes, mask, msg_key, slot, pos, stick, move_input, vel, physx_state, physx_pose, facing, net_tick, counter_ms, ack_order=ack_order)

async def phase_tick_2000_worker(sock, ip, port, key_bytes, mask, state, stop_event):
    loop = asyncio.get_running_loop()
    nr = _sync_layouts_from_mask(mask)[1]
    tick_val = 60
    prev_physx = None
    try:
        while not stop_event.is_set():
            if state.slot is not None:
                cur_px = state.server_physx_state
                if prev_physx is not None and prev_physx != cur_px and (cur_px in (3, 4)):
                    tick_val = 60
                prev_physx = cur_px
                tick_val += 60
                body = _sync_uleb_encode(tick_val)
                ack_ord = None
                if state.pending_ack is not None:
                    ack_ord, state.pending_ack = (state.pending_ack, None)
                flags = 4 if ack_ord is not None else 0
                k = key_bytes[0]
                v80 = (k << 8 | k) & 65535
                hdr = bytearray([random.choice(AUTO_MOVE_MSG_KEYS) & 255, 0])
                hdr += _sync_encode_header(nr, 0, 2000, None, flags, len(body), k, v80)
                if ack_ord is not None:
                    a = (int(ack_ord) & 65535 ^ v80) & 65535
                    hdr += bytes([a & 255, a >> 8, k])
                pkt = bytearray(hdr) + body
                pkt[1] = _sync_crc7_buff(0, memoryview(pkt)[2:]) & 127
                try:
                    res = _udp_send(loop, sock, bytes(pkt), (ip, port))
                    if res is not None:
                        await res
                except Exception:
                    pass
            try:
                await asyncio.wait_for(stop_event.wait(), timeout=bypass_packet_jitter(1.85, 0.15))
                return
            except asyncio.TimeoutError:
                pass
    except asyncio.CancelledError:
        pass

async def auto_move_loop(sock, ip, port, key_bytes, mask, state, stop_event, label=''):
    loop = asyncio.get_running_loop()

    async def wait(seconds):
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=seconds)
            return True
        except asyncio.TimeoutError:
            return False
    next_report = time.time() + AUTO_MOVE_SPAWN_TIMEOUT
    while state.slot is None or state.server_pos is None:
        if time.time() > next_report and DEBUG_TEAM_PACKETS:
            print_warning(f'[MOVE]{label} waiting own-state: {state.diagnostics()}')
            next_report = time.time() + AUTO_MOVE_SPAWN_TIMEOUT
        if await wait(0.15):
            return
    pos = list(state.server_pos)
    seen_seq = state.server_update_seq
    heading = random.uniform(-math.pi, math.pi)
    anchor = list(pos)
    target = None
    target_set_at = 0.0
    last_send = time.time()
    while not stop_event.is_set():
        now = time.time()
        dt_ms = max(10.0, (now - last_send) * 1000.0)
        last_send = now
        if state.server_update_seq != seen_seq and state.server_pos:
            seen_seq = state.server_update_seq
            sx, sy, sz = state.server_pos
            if (state.server_physx_state or 0) != 0 or math.hypot(sx - pos[0], sz - pos[2]) > 800.0 or abs(sy - pos[1]) > 300.0:
                pos = [sx, sy, sz]
                if (state.server_physx_state or 0) == 0:
                    anchor = list(pos)
        px_state = int(state.server_physx_state or 0)
        ux, uz = (math.sin(heading), math.cos(heading))
        stick = (round(ux * 100), 0.0, round(uz * 100))
        if px_state != 0:
            move_input = (-71, 71) if px_state in (2, 4) else (0, 0)
            vel = (0, int(state.server_vel_y or 0), 0)
            pose = 5 if px_state == 4 else 0
            heading += random.uniform(-0.08, 0.08)
        else:
            if target is None or now - target_set_at > 8.0:
                ang = random.uniform(-math.pi, math.pi)
                dist = random.uniform(400.0, AUTO_MOVE_RADIUS)
                target = (anchor[0] + math.sin(ang) * dist, pos[1], anchor[2] + math.cos(ang) * dist)
                target_set_at = now
            dx = target[0] - pos[0]
            dz = target[2] - pos[2]
            if math.hypot(dx, dz) < 120.0:
                target = None
                move_input = (0, 0)
                vel = (0, 0, 0)
                pose = 0
            else:
                want = math.atan2(dx, dz)
                diff = (want - heading + math.pi) % (2 * math.pi) - math.pi
                max_turn = math.radians(AUTO_MOVE_TURN_PER_TICK)
                heading += max(-max_turn, min(max_turn, diff))
                ux, uz = (math.sin(heading), math.cos(heading))
                stick = (ux * 100, 0.0, uz * 100)
                move_input = (stick[0], stick[2])
                speed = AUTO_MOVE_RUN_SPEED * random.uniform(0.85, 1.05)
                step = speed * dt_ms / 100.0
                vel = (ux * speed, 0, uz * speed)
                pose = 2
                pos[0] += ux * step
                pos[2] += uz * step
        facing = (math.sin(heading), 0.0, math.cos(heading))
        rtt = state.rtt_ms if state.rtt_ms is not None else AUTO_MOVE_DEFAULT_RTT
        ack = None
        if state.pending_ack is not None:
            ack, state.pending_ack = (state.pending_ack, None)
        try:
            pkt = _sync_build_player_state_sync_2001(key_bytes, mask, random.choice(AUTO_MOVE_MSG_KEYS), state.slot, pos, stick, move_input, vel, px_state, pose, facing, max(10, min(1000, rtt)), int((now - state.session_start) * 1000), ack_order=ack)
            res = _udp_send(loop, sock, pkt, (ip, port))
            if res is not None:
                await res
        except Exception as e:
            if DEBUG_TEAM_PACKETS:
                print_warning(f'[MOVE]{label} send err: {e}')
        if await wait(bypass_packet_jitter(_adaptive_move_interval(), 0.2)):
            return

class _MatchUDPProtocol(asyncio.DatagramProtocol):

    def __init__(self, on_pkt, on_err):
        self.on_pkt = on_pkt
        self.on_err = on_err
        self.transport = None

    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data, addr):
        self.on_pkt(data, addr)

    def error_received(self, exc):
        self.on_err(exc)

async def play_game(server_ip_port, thunder, sharma, udp_key, match_code, account_id, player_region, client_version, key, iv, match_index, on_match_complete=None, bot_uid=None):
    global _LIVE_UDP_GAMES
    _LIVE_UDP_GAMES += 1
    t0 = time.time()
    ping_task = anti_task = move_task = tick_task = None
    transport = None
    ping_stop = asyncio.Event()
    anti_stop = asyncio.Event()
    move_stop = asyncio.Event()
    wake_event = asyncio.Event()
    uid_str = str(account_id)
    stat_uid = str(bot_uid or account_id)
    move_state = MoveState()
    move_state.owner_uid = uid_str
    completed = False
    try:
        ip, port = server_ip_port.split(bytes([_x ^ 83 for _x in [105]]).decode('utf-8'))
        port = int(port)
        rip = await resolve_host_cloudflare(ip)
        loop = asyncio.get_running_loop()
        udp_key_bytes = bytes.fromhex(udp_key)
        _, nr_mask = _sync_layouts_from_mask(match_code)
        ack_state = bytes([_x ^ 83 for _x in [36, 50, 58, 39, 58, 61, 52, 12, 53, 60, 33, 12, 59, 54, 63, 63, 60, 12, 33, 54, 35, 63, 42]]).decode('utf-8')
        thunder_sent = False
        join_match_rcv = False
        local_closed = False
        send_lock = asyncio.Lock()
        anti_started = False
        last_activity = time.time()
        consecutive_resets = 0
        thunder_bytes = bytes.fromhex(thunder)
        sharma_bytes = bytes.fromhex(sharma)

        def _on_datagram(resp, saddr):
            nonlocal last_activity, consecutive_resets, ack_state, join_match_rcv, completed, local_closed
            if local_closed or not resp:
                return
            last_activity = time.time()
            consecutive_resets = 0
            frame = _sync_decode_packet(resp, udp_key_bytes, match_code, needed_cmds=_UDP_NEEDED_CMDS)
            if not frame:
                return
            try:
                move_state.on_server_frame(frame)
            except Exception:
                pass
            cmd = frame['cmd']
            if cmd in (103, 107):
                print_success(f'[MATCH #{match_index}] END cmd={cmd}')
                completed = True
                local_closed = True
                anti_stop.set()
                move_stop.set()
                ping_stop.set()
                if transport is not None:
                    try:
                        transport.close()
                    except Exception:
                        pass
                wake_event.set()
                return
            if cmd == 101:
                try:
                    a = _sync_build_packet(104, nr_mask, 0, 2, None, 1, b'\x01\x00', udp_key_bytes)
                    if transport is not None:
                        transport.sendto(a, saddr)
                except Exception:
                    pass
                return
            pt = _sync_classify(frame)
            if pt in (bytes([_x ^ 83 for _x in [18, 16, 24]]).decode('utf-8'), bytes([_x ^ 83 for _x in [3, 26, 29, 20]]).decode('utf-8'), bytes([_x ^ 83 for _x in [27, 22, 31, 31, 28]]).decode('utf-8'), bytes([_x ^ 83 for _x in [25, 28, 26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8')):
                if pt == bytes([_x ^ 83 for _x in [27, 22, 31, 31, 28]]).decode('utf-8') and ack_state == bytes([_x ^ 83 for _x in [36, 50, 58, 39, 58, 61, 52, 12, 53, 60, 33, 12, 59, 54, 63, 63, 60, 12, 33, 54, 35, 63, 42]]).decode('utf-8'):
                    _, r = _sync_reply_for(frame, udp_key_bytes, match_code, ack_style=bytes([_x ^ 83 for _x in [32, 59, 60, 33, 39]]).decode('utf-8'))
                    if r and transport is not None:
                        transport.sendto(r, saddr)
                    ack_state = bytes([_x ^ 83 for _x in [50, 48, 56, 12, 32, 54, 61, 39, 12, 36, 50, 58, 39, 58, 61, 52]]).decode('utf-8')
                elif pt == bytes([_x ^ 83 for _x in [18, 16, 24]]).decode('utf-8'):
                    if ack_state == bytes([_x ^ 83 for _x in [36, 50, 58, 39, 58, 61, 52, 12, 53, 60, 33, 12, 59, 54, 63, 63, 60, 12, 33, 54, 35, 63, 42]]).decode('utf-8'):
                        _, r = _sync_reply_for(frame, udp_key_bytes, match_code)
                        if r and transport is not None:
                            transport.sendto(r, saddr)
                        ack_state = bytes([_x ^ 83 for _x in [33, 54, 50, 55, 42, 12, 39, 60, 12, 32, 54, 61, 55, 12, 39, 59, 38, 61, 55, 54, 33]]).decode('utf-8')
                        wake_event.set()
                    elif ack_state == bytes([_x ^ 83 for _x in [50, 48, 56, 12, 32, 54, 61, 39, 12, 36, 50, 58, 39, 58, 61, 52]]).decode('utf-8'):
                        ack_state = bytes([_x ^ 83 for _x in [33, 54, 50, 55, 42, 12, 39, 60, 12, 32, 54, 61, 55, 12, 39, 59, 38, 61, 55, 54, 33]]).decode('utf-8')
                        wake_event.set()
                    else:
                        _, r = _sync_reply_for(frame, udp_key_bytes, match_code)
                        if r and transport is not None:
                            transport.sendto(r, saddr)
                elif pt == bytes([_x ^ 83 for _x in [3, 26, 29, 20]]).decode('utf-8'):
                    _, r = _sync_reply_for(frame, udp_key_bytes, match_code)
                    if r and transport is not None:
                        transport.sendto(r, saddr)
                elif pt == bytes([_x ^ 83 for _x in [25, 28, 26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8') and (not join_match_rcv):
                    _, r = _sync_reply_for(frame, udp_key_bytes, match_code)
                    if r and transport is not None:
                        transport.sendto(r, saddr)
                        join_match_rcv = True

        def _on_udp_err(exc):
            nonlocal consecutive_resets
            is_reset = isinstance(exc, ConnectionResetError) or getattr(exc, bytes([_x ^ 83 for _x in [36, 58, 61, 54, 33, 33, 60, 33]]).decode('utf-8'), 0) in (10054, 10053, 10052) or getattr(exc, bytes([_x ^ 83 for _x in [54, 33, 33, 61, 60]]).decode('utf-8'), 0) in (111, 104)
            if is_reset:
                consecutive_resets += 1
                if ack_state == bytes([_x ^ 83 for _x in [39, 59, 38, 61, 55, 54, 33, 12, 32, 59, 50, 33, 62, 50, 12, 32, 54, 61, 39]]).decode('utf-8') and consecutive_resets >= 3 and (time.time() - t0 >= 20.0):
                    wake_event.set()
                elif consecutive_resets >= 6 and time.time() - t0 >= 20.0:
                    wake_event.set()
        transport, _ = await loop.create_datagram_endpoint(lambda: _MatchUDPProtocol(_on_datagram, _on_udp_err), local_addr=(bytes([_x ^ 83 for _x in [99, 125, 99, 125, 99, 125, 99]]).decode('utf-8'), 0))
        raw_udp_sock = transport.get_extra_info(bytes([_x ^ 83 for _x in [32, 60, 48, 56, 54, 39]]).decode('utf-8'))
        if raw_udp_sock:
            optimize_udp_socket(raw_udp_sock)
        await asyncio.sleep(bypass_hello_delay())
        hello_tag = f'{account_id}_{random.randint(1000, 9999)}'
        hello = _sync_build_hello_packet(hello_tag, udp_key_bytes, match_code)
        transport.sendto(bytes.fromhex(hello), (rip, port))
        ping_task = asyncio.create_task(keepalive_ping(transport, rip, port, udp_key_bytes, match_code, ping_stop))
        last_activity = time.time()
        print_info(f'[MATCH #{match_index}] UDP Handshake -> {server_ip_port}')

        async def start_workers():
            nonlocal anti_task, move_task, tick_task, anti_started
            if anti_started:
                return
            anti_started = True
            tick_task = asyncio.create_task(phase_tick_2000_worker(transport, rip, port, udp_key_bytes, match_code, move_state, move_stop))
            move_task = asyncio.create_task(auto_move_loop(transport, rip, port, udp_key_bytes, match_code, move_state, move_stop, label=f' #{match_index}'))
            if ENABLE_LEGACY_ANTI_AFK_FIRE:
                anti_task = asyncio.create_task(anti_afk_worker(transport, rip, port, udp_key_bytes, match_code, account_id, anti_stop, match_index))
                if DEBUG_TEAM_PACKETS:
                    print_success(f'[AFK] Worker #{match_index}')

        async def send_startup():
            nonlocal ack_state, thunder_sent
            if thunder_sent:
                return
            async with send_lock:
                if thunder_sent:
                    return
                try:
                    transport.sendto(thunder_bytes, (rip, port))
                    thunder_sent = True
                    await asyncio.sleep(bypass_jitter(0.02, 0.01))
                    ack = _sync_build_packet(104, nr_mask, 0, 2, None, 1, b'\x01\x00', udp_key_bytes)
                    transport.sendto(ack, (rip, port))
                    await asyncio.sleep(bypass_jitter(0.04, 0.01))
                    transport.sendto(sharma_bytes, (rip, port))
                    ack_state = bytes([_x ^ 83 for _x in [39, 59, 38, 61, 55, 54, 33, 12, 32, 59, 50, 33, 62, 50, 12, 32, 54, 61, 39]]).decode('utf-8')
                    print_success(f'[MATCH #{match_index}] Startup delivered')
                    await start_workers()
                except Exception as e:
                    print_error(f'[MATCH #{match_index}] startup: {e}')
        while not local_closed:
            now = time.time()
            if now - t0 > MAX_MATCH_DURATION:
                break
            if bot_state.is_paused(stat_uid):
                break
            if ack_state == bytes([_x ^ 83 for _x in [33, 54, 50, 55, 42, 12, 39, 60, 12, 32, 54, 61, 55, 12, 39, 59, 38, 61, 55, 54, 33]]).decode('utf-8') and (not thunder_sent):
                await start_startup_safe(send_startup)
            elif ack_state == bytes([_x ^ 83 for _x in [36, 50, 58, 39, 58, 61, 52, 12, 53, 60, 33, 12, 59, 54, 63, 63, 60, 12, 33, 54, 35, 63, 42]]).decode('utf-8'):
                if now - last_activity > 5.0:
                    try:
                        hp = _sync_build_hello_packet(hello_tag, udp_key_bytes, match_code)
                        transport.sendto(bytes.fromhex(hp), (rip, port))
                    except Exception:
                        pass
                    last_activity = now
                if now - t0 > 25.0:
                    print_warning(f'[MATCH #{match_index}] Handshake timeout')
                    break
            elif ack_state == bytes([_x ^ 83 for _x in [39, 59, 38, 61, 55, 54, 33, 12, 32, 59, 50, 33, 62, 50, 12, 32, 54, 61, 39]]).decode('utf-8'):
                if consecutive_resets >= 3 and now - t0 >= 20.0 or now - last_activity > MATCH_IDLE_TIMEOUT:
                    reason = f'UDP closed {int(now - t0)}s' if consecutive_resets >= 3 else bytes([_x ^ 83 for _x in [6, 23, 3, 115, 58, 55, 63, 54]]).decode('utf-8')
                    print_success(f'[MATCH #{match_index}] Finished naturally ({reason})')
                    completed = True
                    break
            elif consecutive_resets >= 6 and now - t0 >= 20.0:
                break
            wake_event.clear()
            if local_closed:
                break
            if ack_state == bytes([_x ^ 83 for _x in [33, 54, 50, 55, 42, 12, 39, 60, 12, 32, 54, 61, 55, 12, 39, 59, 38, 61, 55, 54, 33]]).decode('utf-8') and (not thunder_sent):
                continue
            try:
                await asyncio.wait_for(wake_event.wait(), timeout=1.0)
            except asyncio.TimeoutError:
                pass
        if completed:
            try:
                await add_glory(1)
            except Exception:
                pass
        return f'match #{match_index} finished'
    except Exception as e:
        print_error(f'[MATCH #{match_index}] {e}')
        return f'match #{match_index} error'
    finally:
        _LIVE_UDP_GAMES = max(0, _LIVE_UDP_GAMES - 1)
        if completed:
            try:
                bot_state.increment_match(stat_uid)
            except Exception:
                pass
            if on_match_complete:
                try:
                    asyncio.create_task(on_match_complete())
                except Exception:
                    pass
        if transport is not None:
            try:
                transport.close()
            except Exception:
                pass
        anti_stop.set()
        move_stop.set()
        ping_stop.set()
        _to_cancel = [t for t in (anti_task, move_task, tick_task, ping_task) if t and (not t.done())]
        for t in _to_cancel:
            t.cancel()
        if _to_cancel:
            try:
                await asyncio.gather(*_to_cancel, return_exceptions=True)
            except Exception:
                pass
        rem = await _dec_match(stat_uid)
        _cap_txt = f'{rem}/{MAX_CONCURRENT_MATCHES}' if MAX_CONCURRENT_MATCHES > 0 else f'{rem} live'
        if completed:
            print_success(f'[MATCH #{match_index}] Complete | UID: {stat_uid} | Active: {_cap_txt} · Next slot ready')
        else:
            total = await _get_total_match_count()
            print_success(f'[MATCH #{match_index}] Match Closed | Active: {_cap_txt} | Total Live: {total}')
        try:
            bot_state.update_status(stat_uid, bytes([_x ^ 83 for _x in [26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8') if rem > 0 else bytes([_x ^ 83 for _x in [28, 29, 31, 26, 29, 22]]).decode('utf-8'), rem)
        except Exception:
            pass

async def start_startup_safe(fn):
    try:
        await fn()
    except Exception:
        pass

def _get_region_from_jwt(jwt_token):
    try:
        p = jwt_token.split(bytes([_x ^ 83 for _x in [125]]).decode('utf-8'))[1]
        p += bytes([_x ^ 83 for _x in [110]]).decode('utf-8') * (-len(p) % 4)
        d = json.loads(base64.urlsafe_b64decode(p))
        return (d.get(bytes([_x ^ 83 for _x in [63, 60, 48, 56, 12, 33, 54, 52, 58, 60, 61]]).decode('utf-8')) or d.get(bytes([_x ^ 83 for _x in [61, 60, 39, 58, 12, 33, 54, 52, 58, 60, 61]]).decode('utf-8')) or bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8')).upper()
    except Exception:
        return bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8')

def _get_region_url(region):
    r = str(region or '').upper()
    if r == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8'):
        return bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 49, 35, 125, 53, 33, 54, 54, 53, 58, 33, 54, 58, 61, 55, 125, 58, 61]]).decode('utf-8')
    if r in (bytes([_x ^ 83 for _x in [17, 1]]).decode('utf-8'), bytes([_x ^ 83 for _x in [6, 0]]).decode('utf-8'), bytes([_x ^ 83 for _x in [29, 18]]).decode('utf-8')):
        return bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 125, 38, 32, 125, 53, 33, 54, 54, 53, 58, 33, 54, 62, 60, 49, 58, 63, 54, 125, 48, 60, 62]]).decode('utf-8')
    return bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 49, 35, 125, 35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8')

def _normalize_server_url(url, region=''):
    r = str(region or '').upper()
    u = str(url or '').strip().rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))
    if r == bytes([_x ^ 83 for _x in [26, 29, 23]]).decode('utf-8'):
        if not u or bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 125, 58, 61, 55, 125, 53, 33, 54, 54, 53, 58, 33, 54, 62, 60, 49, 58, 63, 54, 125, 48, 60, 62]]).decode('utf-8') in u or bytes([_x ^ 83 for _x in [35, 35, 62, 50, 58, 61, 54, 48, 60, 60, 61, 52, 59, 57, 125, 48, 60, 62]]).decode('utf-8') in u:
            return bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124, 48, 63, 58, 54, 61, 39, 49, 35, 125, 53, 33, 54, 54, 53, 58, 33, 54, 58, 61, 55, 125, 58, 61]]).decode('utf-8')
    return u or _get_region_url(r)

def _create_clan_payload(clan_id):
    try:
        raw = encode_varint(8) + encode_varint(int(clan_id))
        return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(raw, AES.block_size))
    except Exception:
        return None

async def join_clan(jwt_token, clan_id, region_hint=None, server_url=None):
    try:
        region = (str(region_hint or '').strip() or _get_region_from_jwt(jwt_token)).upper()
        base_url = _normalize_server_url(server_url or _get_region_url(region), region)
        payload = _create_clan_payload(clan_id)
        if not payload:
            return (False, bytes([_x ^ 83 for _x in [35, 50, 42, 63, 60, 50, 55, 115, 49, 38, 58, 63, 55, 115, 53, 50, 58, 63, 54, 55]]).decode('utf-8'))
        hdrs = {bytes([_x ^ 83 for _x in [22, 43, 35, 54, 48, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [98, 99, 99, 126, 48, 60, 61, 39, 58, 61, 38, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): f'Bearer {jwt_token}', bytes([_x ^ 83 for _x in [11, 126, 6, 61, 58, 39, 42, 126, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [11, 126, 20, 18]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [1, 54, 63, 54, 50, 32, 54, 5, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8'), bytes([_x ^ 83 for _x in [16, 60, 61, 39, 54, 61, 39, 126, 7, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 60, 48, 39, 54, 39, 126, 32, 39, 33, 54, 50, 62]]).decode('utf-8'), bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [6, 61, 58, 39, 42, 3, 63, 50, 42, 54, 33, 124, 97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98, 115, 123, 6, 61, 58, 39, 42, 4, 54, 49, 1, 54, 34, 38, 54, 32, 39, 124, 98, 125, 99, 127, 115, 63, 58, 49, 48, 38, 33, 63, 124, 107, 125, 102, 125, 99, 126, 23, 22, 5, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [27, 60, 32, 39]]).decode('utf-8'): base_url.replace(bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124]]).decode('utf-8'), '').split(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))[0], bytes([_x ^ 83 for _x in [16, 60, 61, 61, 54, 48, 39, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [24, 54, 54, 35, 126, 18, 63, 58, 37, 54]]).decode('utf-8'), bytes([_x ^ 83 for _x in [18, 48, 48, 54, 35, 39, 126, 22, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [52, 41, 58, 35]]).decode('utf-8')}
        r = await client.post(base_url.rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8')) + bytes([_x ^ 83 for _x in [124, 1, 54, 34, 38, 54, 32, 39, 25, 60, 58, 61, 16, 63, 50, 61]]).decode('utf-8'), headers=hdrs, content=payload, timeout=15.0)
        print_info(f'[CLAN] Join status: {r.status_code} | Region: {region} | Host: {base_url}')
        if r.status_code == 200:
            print_success(f'[CLAN] Join request sent for clan {clan_id}')
            return (True, '')
        return (False, r.text.strip()[:120])
    except Exception as e:
        print_error(f'[CLAN] Join error: {e}')
        return (False, str(e))

async def _process_social_packet(raw_bytes, account_data, tag='MAIN'):
    try:
        hex_data = raw_bytes.hex()
        candidates = []
        if len(raw_bytes) >= 6:
            plen = raw_bytes[4]
            if 0 < plen <= len(raw_bytes) - 5:
                try:
                    inner = bytes(raw_bytes[5:5 + plen])
                    d0 = decode_protobuf_dict_safe(inner) or _wrap_manual(inner)
                    if d0:
                        candidates.append((5, d0))
                except Exception:
                    pass
        for off in [5, 6, 10, 8, 12, 4, 0]:
            if off >= len(hex_data):
                continue
            try:
                inner = bytes.fromhex(hex_data[off:])
            except Exception:
                continue
            decoded = decode_protobuf_dict_safe(inner) or _wrap_manual(inner)
            if decoded:
                candidates.append((off, decoded))
        if not candidates:
            return
        candidates.sort(key=lambda x: len(x[1]) if isinstance(x[1], dict) else 0, reverse=True)
        best_off, decoded = candidates[0]

        def _v(c, k):
            if not isinstance(c, dict):
                return None
            v = c.get(k) if k in c else c.get(str(k))
            if isinstance(v, dict) and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in v:
                return v['data']
            return v
        f5w = decoded.get(bytes([_x ^ 83 for _x in [102]]).decode('utf-8')) or decoded.get(5) if isinstance(decoded, dict) else None
        f5 = f5w['data'] if isinstance(f5w, dict) and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in f5w else f5w
        target = None
        if isinstance(f5, dict):
            for fk in [1, 2, 3, 4, 6]:
                c = _v(f5, fk)
                if c and str(c).isdigit() and (6 <= len(str(c)) <= 15):
                    target = str(c)
                    break
        if not target:
            return
        own = str(account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'), '')) if account_data else ''
        if own and target == own:
            return
        if not _accept_friend_request or not account_data:
            return
        jwt = account_data.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'))
        srv = account_data.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8'))
        rel = account_data.get(bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'))
        own_id = account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))
        if not (jwt and srv and rel and own_id):
            return
        url = f"{srv.rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))}/ConfirmFriendRequest"
        fields = {bytes([_x ^ 83 for _x in [98]]).decode('utf-8'): int(target), bytes([_x ^ 83 for _x in [97]]).decode('utf-8'): int(own_id)}
        try:
            payload = bytes.fromhex(encrypt_api(create_proto(fields).hex()))
            hdrs = {bytes([_x ^ 83 for _x in [50, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): f'Bearer {jwt}', bytes([_x ^ 83 for _x in [59, 60, 32, 39]]).decode('utf-8'): srv.replace(bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124]]).decode('utf-8'), '').replace(bytes([_x ^ 83 for _x in [59, 39, 39, 35, 105, 124, 124]]).decode('utf-8'), '').split(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))[0], bytes([_x ^ 83 for _x in [43, 126, 52, 50]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 60, 61, 39, 54, 61, 39, 126, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39, 126, 54, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 54, 53, 63, 50, 39, 54, 127, 115, 52, 41, 58, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): f'{rel}', bytes([_x ^ 83 for _x in [38, 32, 54, 33, 126, 50, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [6, 61, 58, 39, 42, 3, 63, 50, 42, 54, 33, 124, 97, 99, 97, 97, 125, 96, 125, 103, 100, 53, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [121, 124, 121]]).decode('utf-8'), bytes([_x ^ 83 for _x in [43, 126, 38, 61, 58, 39, 42, 126, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 97, 97, 125, 96, 125, 103, 100, 53, 98]]).decode('utf-8')}
            r = await client.post(url, headers=hdrs, content=payload, timeout=8.0)
            if r.status_code == 200 and len(r.content) > 0:
                print_success(f'[FRIEND-{tag}]  {target}')
        except Exception:
            pass
    except Exception:
        pass

def _wrap_manual(inner):
    try:
        alt = _decode_proto_manual(inner)
        if alt and len(alt) > 0:
            return {str(k): {bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): v} for k, v in alt.items()}
    except Exception:
        pass
    return None

def _raw_fields_multi(data: bytes) -> dict:
    out = {}
    offset = 0
    data_len = len(data)
    while offset < data_len:
        header = 0
        shift = 0
        while offset < data_len:
            b = data[offset]
            offset += 1
            header |= (b & 127) << shift
            if not b & 128:
                break
            shift += 7
            if shift > 28:
                break
        if header == 0:
            break
        fn = header >> 3
        wt = header & 7
        if wt == 0:
            v = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                v |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
        elif wt == 2:
            ln = 0
            shift = 0
            while offset < data_len:
                b = data[offset]
                offset += 1
                ln |= (b & 127) << shift
                if not b & 128:
                    break
                shift += 7
            if ln > data_len - offset:
                break
            v = bytes(data[offset:offset + ln])
            offset += ln
        elif wt == 5:
            v = bytes(data[offset:offset + 4])
            offset += 4
        elif wt == 1:
            v = bytes(data[offset:offset + 8])
            offset += 8
        else:
            break
        out.setdefault(fn, []).append(v)
    return out

def _parse_team_roster(inner: bytes):
    team_code = None
    uids = set()
    try:
        top = _raw_fields_multi(inner)
        subcmd = top.get(4, [None])[0]
        team_objs = []
        for f5 in top.get(5, []):
            if not isinstance(f5, (bytes, bytearray)):
                continue
            mf = _raw_fields_multi(bytes(f5))
            team_objs.append(mf)
            for f1 in mf.get(1, []):
                if isinstance(f1, (bytes, bytearray)):
                    sub_f1 = _raw_fields_multi(bytes(f1))
                    if subcmd == 12:
                        for v in sub_f1.get(1, []):
                            if isinstance(v, int) and v > 100000:
                                uids.add(str(v))
                    else:
                        team_objs.append(sub_f1)
        for obj in team_objs:
            for code_b in obj.get(11, []):
                if isinstance(code_b, (bytes, bytearray)):
                    s = bytes(code_b).decode(bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8'), bytes([_x ^ 83 for _x in [58, 52, 61, 60, 33, 54]]).decode('utf-8')).strip()
                    if s.isdigit() and len(s) == 7:
                        team_code = s
            for m in obj.get(6, []):
                if isinstance(m, (bytes, bytearray)):
                    mm = _raw_fields_multi(bytes(m))
                    for v in mm.get(1, []):
                        if isinstance(v, int) and v > 100000:
                            uids.add(str(v))
                            break
    except Exception:
        pass
    return (team_code, uids)

async def _handle_team_invite(hex_data, pl, uid_str, current_account_data, current_key, current_iv, writer, ts=None):
    ts = ts or _team_state
    try:
        if DEBUG_TEAM_PACKETS:
            print_info(f'[TEAM-IN {uid_str}] len={pl} hex={hex_data[:80]}')
        try:
            for _roff in (10, 8, 6):
                if len(hex_data) <= _roff + 8:
                    continue
                try:
                    _tc, _uids = _parse_team_roster(bytes.fromhex(hex_data[_roff:]))
                except Exception:
                    continue
                if _tc:
                    async with ts['lock']:
                        if not ts.get(bytes([_x ^ 83 for _x in [39, 54, 50, 62, 12, 48, 60, 55, 54]]).decode('utf-8')):
                            ts['team_code'] = _tc
                for _u in _uids:
                    await _team_member_join(_u, ts=ts, confirmed=True)
                if _tc or _uids:
                    break
        except Exception:
            pass
        candidates = []
        for off in [10, 8, 6, 12, 14, 4, 16, 0, 20, 2]:
            if off >= len(hex_data) or len(hex_data) - off < 4:
                continue
            try:
                inner = bytes.fromhex(hex_data[off:])
            except Exception:
                continue
            alt = _decode_proto_manual(inner)
            if alt and len(alt) >= 2:
                candidates.append((off, bytes([_x ^ 83 for _x in [62, 50, 61, 38, 50, 63]]).decode('utf-8'), {str(k): {bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): v} for k, v in alt.items()}))
                break
            dec = decode_protobuf_dict_safe(inner)
            if dec and isinstance(dec, dict) and (len(dec) > 0):
                candidates.append((off, bytes([_x ^ 83 for _x in [35, 50, 33, 32, 54, 33]]).decode('utf-8'), dec))
                if len(dec) >= 2:
                    break
        if not candidates:
            return False
        candidates.sort(key=lambda x: len(x[2]) if isinstance(x[2], dict) else 0, reverse=True)
        best_off, decoder, dec = candidates[0]
        if DEBUG_TEAM_PACKETS:
            print_info(f'[TEAM-IN {uid_str}] decoded@{best_off}/{decoder} fields={list(dec.keys())[:20]}')

        def _unwrap(d, keys):
            if not isinstance(d, dict):
                return None
            for k in keys:
                v = d.get(k) if k in d else d.get(str(k))
                if isinstance(v, dict) and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in v:
                    return v['data']
                if isinstance(v, dict):
                    return v
            return None
        target_dict = None
        for kp in [[bytes([_x ^ 83 for _x in [102]]).decode('utf-8')], [bytes([_x ^ 83 for _x in [103]]).decode('utf-8')], [bytes([_x ^ 83 for _x in [101]]).decode('utf-8')], [bytes([_x ^ 83 for _x in [97]]).decode('utf-8')], [bytes([_x ^ 83 for _x in [98]]).decode('utf-8')]]:
            u = _unwrap(dec, kp)
            if isinstance(u, dict) and len(u) >= 3:
                target_dict = u
                if DEBUG_TEAM_PACKETS:
                    print_info(f'[TEAM-IN {uid_str}] nested@{kp[0]}')
                break
        if target_dict is None:
            target_dict = dec

        def _g(d, k):
            if not isinstance(d, dict):
                return None
            v = d.get(k) if k in d else d.get(str(k))
            if isinstance(v, dict) and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in v:
                return v['data']
            if isinstance(v, dict):
                for kk in [bytes([_x ^ 83 for _x in [98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [97]]).decode('utf-8'), bytes([_x ^ 83 for _x in [96]]).decode('utf-8'), bytes([_x ^ 83 for _x in [103]]).decode('utf-8'), bytes([_x ^ 83 for _x in [102]]).decode('utf-8'), bytes([_x ^ 83 for _x in [101]]).decode('utf-8'), bytes([_x ^ 83 for _x in [100]]).decode('utf-8'), bytes([_x ^ 83 for _x in [107]]).decode('utf-8')]:
                    vv = v.get(kk) if kk in v else v.get(int(kk))
                    if isinstance(vv, dict) and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in vv:
                        return vv['data']
            return v
        async with ts['members_lock']:
            confirmed_in_team = uid_str in ts.get(bytes([_x ^ 83 for _x in [48, 60, 61, 53, 58, 33, 62, 54, 55, 12, 62, 54, 62, 49, 54, 33, 32]]).decode('utf-8'), set())

        def _is_valid_group_id(val):
            if not isinstance(val, str):
                return False
            s = val.strip()
            if not 16 <= len(s) <= 48:
                return False
            if s.startswith((bytes([_x ^ 83 for _x in [50, 12]]).decode('utf-8'), bytes([_x ^ 83 for _x in [59, 39, 39, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [28, 17]]).decode('utf-8'), bytes([_x ^ 83 for _x in [26, 23, 16]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 60, 62, 125]]).decode('utf-8'))):
                return False
            return True
        group_id = None
        for k in list(target_dict.keys()):
            c = _g(target_dict, k)
            if _is_valid_group_id(c):
                group_id = c
                if DEBUG_TEAM_PACKETS or not confirmed_in_team:
                    print_success(f'[TEAM-IN {uid_str}]  group_id@f{k}: {c[:24]}...')
                break
        if not group_id:
            for k in list(dec.keys()):
                c = _g(dec, k)
                if _is_valid_group_id(c):
                    group_id = c
                    if DEBUG_TEAM_PACKETS or not confirmed_in_team:
                        print_success(f'[TEAM-IN {uid_str}]  group_id@root.f{k}: {c[:24]}...')
                    break
        all_f = list(target_dict.keys()) + list(dec.keys())
        tc = None
        for k in all_f:
            c = _g(target_dict, k) or _g(dec, k)
            if c and str(c).isdigit() and (len(str(c)) == 7):
                tc = str(c)
                break
        if tc:
            async with ts['lock']:
                prev_tc = ts.get(bytes([_x ^ 83 for _x in [39, 54, 50, 62, 12, 48, 60, 55, 54]]).decode('utf-8'))
                ts['team_code'] = tc
            if prev_tc != tc or DEBUG_TEAM_PACKETS:
                print_success(f'[TEAM-IN {uid_str}]  Team Code: {tc}')
        own_acc = str(current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))) if current_account_data else None
        async with ts['lock']:
            known_peers = set(ts.get(bytes([_x ^ 83 for _x in [35, 54, 54, 33, 32]]).decode('utf-8'), {}).keys()) | set(ts.get(bytes([_x ^ 83 for _x in [56, 61, 60, 36, 61, 12, 38, 58, 55, 32]]).decode('utf-8'), set()))
            ldr_uid = ts.get(bytes([_x ^ 83 for _x in [63, 54, 50, 55, 54, 33, 12, 38, 58, 55]]).decode('utf-8'))
        inviter = None
        candidates_uid = []
        for k in all_f:
            c = _g(target_dict, k) or _g(dec, k)
            cs = str(c) if c is not None else ''
            if cs.isdigit() and 8 <= len(cs) <= 15 and (cs != uid_str) and (cs != own_acc) and (cs != tc):
                candidates_uid.append(cs)
        if ldr_uid and ldr_uid in candidates_uid:
            inviter = ldr_uid
        else:
            for cs in candidates_uid:
                if cs in known_peers:
                    inviter = cs
                    break
        if not inviter and ldr_uid and (ldr_uid != uid_str):
            inviter = ldr_uid
        elif not inviter and candidates_uid:
            inviter = candidates_uid[0]
        is_member = ldr_uid != uid_str
        if inviter and group_id and is_member:
            if confirmed_in_team:
                return True
            cur_ep = int(ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8'), 0))
            last_map = ts.setdefault(bytes([_x ^ 83 for _x in [63, 50, 32, 39, 12, 50, 48, 48, 54, 35, 39]]).decode('utf-8'), {})
            prev_ts = last_map.get((uid_str, cur_ep, group_id), 0.0)
            if time.time() - prev_ts < 2.5:
                return True
            last_map[uid_str, cur_ep, group_id] = time.time()
            print_success(f'[TEAM-IN {uid_str}]  ACCEPT: inviter={inviter} group={group_id[:16]}...')
            accepted = False
            _reg = str(current_account_data.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8'))) if isinstance(current_account_data, dict) else bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')
            _gv = str(current_account_data.get(bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8'))) if isinstance(current_account_data, dict) else bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8')
            for attempt in range(3):
                try:
                    acc = accept_team_invite(int(inviter), group_id, current_key, current_iv, region=_reg, game_version=_gv)
                    if writer and (not writer.is_closing()):
                        writer.write(acc)
                        await writer.drain()
                        try:
                            own_id = current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'), uid_str) if isinstance(current_account_data, dict) else uid_str
                            rdy = ready_for_game(int(own_id), current_key, current_iv, region=_reg)
                            writer.write(rdy)
                            await writer.drain()
                        except Exception:
                            pass
                        print_success(f'[SQUAD] {uid_str} accepted invite')
                        accepted = True
                        break
                except Exception as e:
                    print_warning(f'[SQUAD] {uid_str} accept err #{attempt + 1}: {e}')
                await asyncio.sleep(0.1)
            if accepted:
                await _team_member_join(uid_str, ts=ts, confirmed=False)
            return True
        return False
    except Exception as e:
        print_warning(f'[TEAM-IN {uid_str}] error: {e}')
        return False

async def _close_writer_fast(writer):
    if not writer:
        return
    try:
        writer.close()
        await asyncio.wait_for(writer.wait_closed(), timeout=0.35)
    except Exception:
        pass

async def functional_battle_royale(addrs, starter_packet, account_region, client_version, key, iv, account_id='', account_data=None, account_level=2, max_reconnects=10, group_id=None):
    ts = _get_team_state(group_id)
    reconnects = 0
    if not addrs or bytes([_x ^ 83 for _x in [105]]).decode('utf-8') not in str(addrs):
        addrs = bytes([_x ^ 83 for _x in [97, 99, 97, 125, 107, 98, 125, 98, 99, 101, 125, 106, 103, 105, 96, 106, 101, 106, 106]]).decode('utf-8')
    ip, port = addrs.split(bytes([_x ^ 83 for _x in [105]]).decode('utf-8'))
    play_matches: List[asyncio.Task] = []
    no_response_count = 0
    search_attempts = 0
    last_start_time = 0.0
    uid_str = str(account_id)
    current_level = int(account_level or 2)
    consecutive_parse_failures = 0
    current_token = starter_packet
    current_key = key
    current_iv = iv
    current_account_data = account_data
    reconnect_count_total = 0
    region_index = 0
    current_search_region = str(account_region or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
    _writer_ref = {bytes([_x ^ 83 for _x in [36]]).decode('utf-8'): None}
    _team_active = {bytes([_x ^ 83 for _x in [53, 63, 50, 52]]).decode('utf-8'): True}
    _search_started_at = {bytes([_x ^ 83 for _x in [39]]).decode('utf-8'): None}
    session_loaded_at = time.time()
    instant_drops = 0
    conn_opened_at = 0.0
    _tcp_pkt_cache = None
    _tcp_pkt_bytes = bytes.fromhex(current_token) if current_token else b''
    _last_pm_refresh = {bytes([_x ^ 83 for _x in [39]]).decode('utf-8'): 0.0}

    async def trigger_post_match_refresh():
        try:
            now_r = time.time()
            if now_r - _last_pm_refresh['t'] < 15.0:
                return
            _last_pm_refresh['t'] = now_r
            await asyncio.sleep(4.0)
            cd = bot_state.account_credentials.get(uid_str)
            if cd:
                await refresh_account_profile(cd)
            cb = getattr(bot_state, bytes([_x ^ 83 for _x in [60, 61, 12, 62, 50, 39, 48, 59, 12, 48, 60, 62, 35, 63, 54, 39, 54, 12, 48, 49]]).decode('utf-8'), None)
            if cb:
                try:
                    await cb(uid_str)
                except Exception:
                    pass
        except Exception:
            pass

    async def _team_coordinator(my_epoch: int):
        try:
            wait_log_at = time.time()
            while _team_active['flag']:
                if bot_state.is_paused(uid_str) or ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) != my_epoch:
                    return
                async with ts['lock']:
                    n = len(ts['peers'])
                    is_leader = ts['leader_uid'] == uid_str
                if is_leader and n >= TEAM_BOTS:
                    await asyncio.sleep(0.1)
                    async with ts['lock']:
                        n = len(ts['peers'])
                        is_leader = ts['leader_uid'] == uid_str
                    if is_leader and n >= TEAM_BOTS:
                        break
                elif is_leader and time.time() - wait_log_at >= 15.0:
                    print_info(f'[SQUAD] Waiting for full squad ({n}/{TEAM_BOTS} online) before creating team...')
                    wait_log_at = time.time()
                await asyncio.sleep(0.05 if is_leader else 0.1)
            if not _team_active['flag'] or ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) != my_epoch:
                return
            hold_logged = False
            while MAX_CONCURRENT_MATCHES > 0 and _team_active['flag'] and (ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) == my_epoch):
                if bot_state.is_paused(uid_str):
                    return
                async with ts['lock']:
                    is_leader = ts['leader_uid'] == uid_str
                if not is_leader:
                    await asyncio.sleep(1.5)
                    continue
                _am = await _get_match_count(uid_str)
                if _am < MAX_CONCURRENT_MATCHES:
                    sync_wait_end = time.time() + 4.0
                    while _team_active['flag'] and ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) == my_epoch and (time.time() < sync_wait_end):
                        async with ts['lock']:
                            peer_ids = [p for p in ts['peers'].keys() if p != uid_str]
                        if not peer_ids:
                            break
                        all_peers_ready = True
                        for _p in peer_ids:
                            if await _get_match_count(_p) >= MAX_CONCURRENT_MATCHES:
                                all_peers_ready = False
                                break
                        if all_peers_ready:
                            break
                        await asyncio.sleep(0.4)
                    break
                if not hold_logged:
                    print_info(f'[SQUAD] {uid_str} holding at {_am}/{MAX_CONCURRENT_MATCHES} live matches')
                    hold_logged = True
                await asyncio.sleep(2.0)
            if not _team_active['flag'] or ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) != my_epoch:
                return
            async with ts['lock']:
                n = len(ts['peers'])
                if ts['leader_uid'] != uid_str or n < TEAM_BOTS:
                    return
            await asyncio.sleep(TEAM_READY_DELAY)
            print_info(f'[SQUAD] Forming team ({n}/{TEAM_BOTS} online) · Leader: {uid_str}')
            async with ts['lock']:
                ts['team_code'] = None
                ts['pk_code'] = None
                ts['searching'] = False
                ts['search_started_at'] = None
                ts['last_accept'] = {}
            own_id_num = None
            if current_account_data:
                own_id_num = current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))
            if not own_id_num:
                try:
                    own_id_num = int(uid_str)
                except Exception:
                    own_id_num = 0
            try:
                pkt = create_team(current_key, current_iv, region=account_region, game_version=client_version)
                if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                    _writer_ref['w'].write(pkt)
                    await _writer_ref['w'].drain()
                    await _team_member_reset(keep_leader=False, ts=ts)
                    await _team_member_join(uid_str, ts=ts, confirmed=True)
            except Exception as e:
                print_error(f'[SQUAD] create_team error: {e}')
            _cw_deadline = time.time() + 1.0
            await asyncio.sleep(0.15)
            while time.time() < _cw_deadline:
                if not _team_active['flag'] or ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) != my_epoch:
                    break
                async with ts['lock']:
                    if ts.get(bytes([_x ^ 83 for _x in [39, 54, 50, 62, 12, 48, 60, 55, 54]]).decode('utf-8')):
                        break
                await asyncio.sleep(0.05)
            heartbeat_stop = asyncio.Event()
            ready_ev = asyncio.Event()
            ts['ready_event'] = ready_ev

            async def heartbeat_loop():
                while not heartbeat_stop.is_set():
                    try:
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            pkt = team_fresh(int(own_id_num), current_key, current_iv, region=account_region)
                            _writer_ref['w'].write(pkt)
                            await _writer_ref['w'].drain()
                    except Exception:
                        pass
                    try:
                        await asyncio.wait_for(heartbeat_stop.wait(), timeout=TEAM_HEARTBEAT_INTERVAL)
                    except asyncio.TimeoutError:
                        pass
            hb_task = asyncio.create_task(heartbeat_loop())
            invite_start = time.time()
            cycle = 0
            while time.time() - invite_start < TEAM_INVITE_MAX_TIME:
                if not _team_active['flag'] or ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) != my_epoch or bot_state.is_paused(uid_str):
                    break
                cnt = await _team_member_count(ts=ts)
                if cnt >= TEAM_SIZE:
                    print_success(f'[SQUAD] Full team ({cnt}/{TEAM_SIZE}) ready!')
                    break
                async with ts['lock']:
                    live_peers = dict(ts['peers'])
                invite_targets = []
                for peer_uid, info in live_peers.items():
                    if peer_uid == uid_str:
                        continue
                    pa = None
                    try:
                        pa = info['data'].get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))
                    except Exception:
                        pass
                    invite_targets.append(int(pa or peer_uid))
                if USER_GAME_UID:
                    invite_targets.append(int(USER_GAME_UID))
                cycle += 1
                sent_any = False
                for tuid in invite_targets:
                    async with ts['members_lock']:
                        joined = str(tuid) in ts.get(bytes([_x ^ 83 for _x in [48, 60, 61, 53, 58, 33, 62, 54, 55, 12, 62, 54, 62, 49, 54, 33, 32]]).decode('utf-8'), set()) or (str(tuid) in ts['members'] and cycle == 1)
                    if joined:
                        continue
                    try:
                        inv = invite_player_in_team(tuid, current_key, current_iv, region=account_region)
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            _writer_ref['w'].write(inv)
                            await _writer_ref['w'].drain()
                            sent_any = True
                    except Exception as e:
                        if DEBUG_TEAM_PACKETS:
                            print_warning(f'[SQUAD] invite err: {e}')
                    await asyncio.sleep(0.02)
                if sent_any and (cycle == 1 or cycle % 4 == 0):
                    print_info(f'[SQUAD] Sent invites -> {cnt}/{TEAM_SIZE} joined (cycle #{cycle})')
                try:
                    await asyncio.wait_for(ready_ev.wait(), timeout=TEAM_INVITE_CYCLE_WAIT)
                except asyncio.TimeoutError:
                    pass
                if heartbeat_stop.is_set():
                    break
            final_cnt = await _team_member_count(ts=ts)
            heartbeat_stop.set()
            try:
                hb_task.cancel()
                await asyncio.gather(hb_task, return_exceptions=True)
            except Exception:
                pass
            if final_cnt < TEAM_SIZE:
                if _team_active['flag'] and ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) == my_epoch:
                    await _trigger_squad_restart(ts, f'Incomplete squad ({final_cnt}/{TEAM_SIZE}) -> auto-rebuilding team')
                return
            await asyncio.sleep(TEAM_FINAL_WAIT)
            search_logged = False
            incomplete_since = None
            last_start_sent_at = 0.0
            while _team_active['flag'] and ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) == my_epoch:
                try:
                    if bot_state.is_paused(uid_str):
                        break
                    if MAX_CONCURRENT_MATCHES > 0 and await _get_match_count(uid_str) >= MAX_CONCURRENT_MATCHES:
                        _search_started_at['t'] = None
                        search_logged = False
                        last_start_sent_at = 0.0
                        await asyncio.sleep(1.0)
                        continue
                    async with ts['lock']:
                        if ts['leader_uid'] != uid_str:
                            break
                    _tcnt = await _team_member_count(ts=ts)
                    if _tcnt < TEAM_SIZE:
                        if incomplete_since is None:
                            incomplete_since = time.time()
                        elif time.time() - incomplete_since >= 2.0:
                            await _trigger_squad_restart(ts, f'Member dropped ({_tcnt}/{TEAM_SIZE}) -> auto-rebuilding team')
                            break
                        await asyncio.sleep(0.5)
                        continue
                    incomplete_since = None
                    now_t = time.time()
                    if not ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 58, 61, 52]]).decode('utf-8')) or now_t - last_start_sent_at >= 12.0:
                        oid = current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'), own_id_num) if current_account_data else own_id_num
                        try:
                            rdy = ready_for_game(int(oid), current_key, current_iv, region=account_region)
                            if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                                _writer_ref['w'].write(rdy)
                                await _writer_ref['w'].drain()
                        except Exception as e:
                            if DEBUG_TEAM_PACKETS:
                                print_warning(f'[SQUAD] ready err: {e}')
                        await asyncio.sleep(0.15)
                        if await _team_member_count(ts=ts) < TEAM_SIZE:
                            continue
                        sm = start_match_team(int(oid), current_key, current_iv, region=account_region)
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            _writer_ref['w'].write(sm)
                            await _writer_ref['w'].drain()
                            last_start_sent_at = time.time()
                            now_s = asyncio.get_running_loop().time()
                            if _search_started_at['t'] is None:
                                _search_started_at['t'] = now_s
                            async with ts['lock']:
                                ts['searching'] = True
                                if ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 12, 32, 39, 50, 33, 39, 54, 55, 12, 50, 39]]).decode('utf-8')) is None:
                                    ts['search_started_at'] = now_s
                            if not search_logged:
                                print_info(f'[SEARCH] Searching BR Ranked match ({current_search_region}, 4/4 squad, {int(MATCH_SEARCH_TIMEOUT)}s timeout)...')
                                search_logged = True
                            try:
                                for _puid in list(ts['peers'].keys()):
                                    _pam = await _get_match_count(_puid)
                                    if MAX_CONCURRENT_MATCHES <= 0 or _pam < MAX_CONCURRENT_MATCHES:
                                        bot_state.update_status(_puid, bytes([_x ^ 83 for _x in [0, 22, 18, 1, 16, 27, 26, 29, 20]]).decode('utf-8'), _pam)
                            except Exception:
                                pass
                except Exception as e:
                    if DEBUG_TEAM_PACKETS:
                        print_warning(f'[SQUAD] start err: {e}')
                await asyncio.sleep(0.5)
        except asyncio.CancelledError:
            raise
        except Exception as e:
            print_error(f'[SQUAD] coordinator error: {e}')

    async def _member_match_trigger(my_epoch: int):
        try:
            await asyncio.sleep(TEAM_READY_DELAY + TEAM_MEMBER_START_DELAY)
            while _team_active['flag'] and ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) == my_epoch:
                async with ts['lock']:
                    is_ldr = ts['leader_uid'] == uid_str
                _am = await _get_match_count(uid_str)
                if not is_ldr and (MAX_CONCURRENT_MATCHES <= 0 or _am < MAX_CONCURRENT_MATCHES):
                    break
                await asyncio.sleep(0.2 if is_ldr else 0.3)
            if not _team_active['flag'] or ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) != my_epoch:
                return
            my_id = current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'), uid_str) if current_account_data else uid_str
            last_ready_sent_at = 0.0
            while _team_active['flag'] and ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8')) == my_epoch:
                try:
                    if bot_state.is_paused(uid_str):
                        break
                    async with ts['lock']:
                        if ts['leader_uid'] == uid_str:
                            await asyncio.sleep(0.5)
                            continue
                    if MAX_CONCURRENT_MATCHES > 0 and await _get_match_count(uid_str) >= MAX_CONCURRENT_MATCHES:
                        _search_started_at['t'] = None
                        last_ready_sent_at = 0.0
                        await asyncio.sleep(0.5)
                        continue
                    if await _team_member_count(ts=ts) < TEAM_SIZE:
                        last_ready_sent_at = 0.0
                        await asyncio.sleep(0.25)
                        continue
                    now_m = time.time()
                    if not ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 58, 61, 52]]).decode('utf-8')) and last_ready_sent_at == 0.0 or now_m - last_ready_sent_at >= 12.0:
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            try:
                                rdy = ready_for_game(int(my_id), current_key, current_iv, region=account_region)
                                _writer_ref['w'].write(rdy)
                                await _writer_ref['w'].drain()
                                last_ready_sent_at = now_m
                                if ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 58, 61, 52]]).decode('utf-8')) and ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 12, 32, 39, 50, 33, 39, 54, 55, 12, 50, 39]]).decode('utf-8')):
                                    _search_started_at['t'] = ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 12, 32, 39, 50, 33, 39, 54, 55, 12, 50, 39]]).decode('utf-8'))
                                try:
                                    bot_state.update_status(uid_str, bytes([_x ^ 83 for _x in [0, 22, 18, 1, 16, 27, 26, 29, 20]]).decode('utf-8'), await _get_match_count(uid_str))
                                except Exception:
                                    pass
                            except Exception as e:
                                if DEBUG_TEAM_PACKETS:
                                    print_warning(f'[SQUAD] member ready err: {e}')
                except Exception:
                    pass
                await asyncio.sleep(0.5)
        except asyncio.CancelledError:
            raise
        except Exception:
            pass
    try:
        while True:
            writer = None
            gateway_ping_task = None
            team_coord_task = None
            member_trigger_task = None
            try:
                if bot_state.is_paused(uid_str):
                    try:
                        bot_state.update_status(uid_str, bytes([_x ^ 83 for _x in [3, 18, 6, 0, 22, 23]]).decode('utf-8'), await _get_match_count(uid_str))
                    except Exception:
                        pass
                    await asyncio.sleep(2.0)
                    continue
                if current_account_data:
                    fresh = None
                    lookup_uid = str(current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')) or current_account_data.get(bytes([_x ^ 83 for _x in [38, 58, 55]]).decode('utf-8')) or '')
                    if lookup_uid:
                        fresh = cache_get(lookup_uid)
                    if not fresh and current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 60, 56, 54, 61]]).decode('utf-8')):
                        fresh = cache_get(f"tok_{current_account_data['auth_token'][:20]}")
                    if not fresh and current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8')):
                        fresh = cache_get(str(current_account_data['account_id']))
                    if fresh:
                        if time.time() - session_loaded_at >= TOKEN_CACHE_TTL:
                            print_warning(f'[FUNC] Session age >{TOKEN_CACHE_TTL}s for {uid_str} -> forcing fresh MajorLogin')
                            try:
                                if current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')):
                                    cache_invalidate(str(current_account_data['auth_uid']))
                                if current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 60, 56, 54, 61]]).decode('utf-8')):
                                    cache_invalidate(f"tok_{current_account_data['auth_token'][:20]}")
                                if current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8')):
                                    cache_invalidate(str(current_account_data['account_id']))
                            except Exception:
                                pass
                            raise ConnectionError(bytes([_x ^ 83 for _x in [16, 50, 48, 59, 54, 115, 54, 43, 35, 58, 33, 54, 55]]).decode('utf-8'))
                        current_account_data = fresh
                        if fresh.get(bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')) and bytes([_x ^ 83 for _x in [105]]).decode('utf-8') in str(fresh['functional_addrs']):
                            ip, port = str(fresh['functional_addrs']).split(bytes([_x ^ 83 for _x in [105]]).decode('utf-8'), 1)
                        current_key = fresh['aes_ak']
                        current_iv = fresh['iv_i']
                        _pkt_k = (str(fresh['account_id']), str(fresh['token']), int(fresh['server_time']), bytes(current_key), bytes(current_iv), str(fresh.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), account_region)))
                        if _tcp_pkt_cache and _tcp_pkt_cache[0] == _pkt_k:
                            current_token = _tcp_pkt_cache[1]
                            _tcp_pkt_bytes = _tcp_pkt_cache[2]
                        else:
                            current_token = await build_tcp_startup_packet(fresh['account_id'], fresh['token'], fresh['server_time'], current_key, current_iv, region=fresh.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), account_region), typ=bytes([_x ^ 83 for _x in [28, 61, 31, 58, 61, 54]]).decode('utf-8'))
                            _tcp_pkt_bytes = bytes.fromhex(current_token)
                            _tcp_pkt_cache = (_pkt_k, current_token, _tcp_pkt_bytes)
                        session_loaded_at = time.time()
                        try:
                            lv = int(fresh.get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), current_level) or current_level)
                            if lv != current_level:
                                current_level = lv
                        except Exception:
                            pass
                    elif not current_token or (reconnect_count_total > 0 and time.time() - session_loaded_at >= TOKEN_CACHE_TTL):
                        print_warning(f'[FUNC] Cache miss/expired {uid_str} -> re-login')
                        try:
                            if current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')):
                                cache_invalidate(str(current_account_data['auth_uid']))
                            if current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 60, 56, 54, 61]]).decode('utf-8')):
                                cache_invalidate(f"tok_{current_account_data['auth_token'][:20]}")
                        except Exception:
                            pass
                        raise ConnectionError(bytes([_x ^ 83 for _x in [16, 50, 48, 59, 54, 115, 54, 43, 35, 58, 33, 54, 55]]).decode('utf-8'))
                try:
                    if uid_str in bot_state.accounts:
                        ll = int(bot_state.accounts[uid_str].get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), current_level) or current_level)
                        if ll != current_level:
                            print_info(f'[LEVEL] {uid_str}: {current_level} -> {ll}')
                            current_level = ll
                except Exception:
                    pass
                rip = await resolve_host_cloudflare(ip, fallback_tcp=True)
                reader, writer = await asyncio.wait_for(asyncio.open_connection(rip, int(port), family=socket.AF_INET), timeout=8.0)
                conn_opened_at = time.time()
                _writer_ref['w'] = writer
                raw_sock = writer.get_extra_info(bytes([_x ^ 83 for _x in [32, 60, 48, 56, 54, 39]]).decode('utf-8'))
                if raw_sock:
                    optimize_tcp_socket(raw_sock)
                await asyncio.sleep(bypass_hello_delay())
                writer.write(_tcp_pkt_bytes or bytes.fromhex(current_token))
                await writer.drain()
                try:
                    ka = await send_keep_alive(account_region)
                    if ka and (not writer.is_closing()):
                        writer.write(ka)
                        await asyncio.wait_for(writer.drain(), timeout=3)
                except Exception:
                    pass

                async def func_gateway_keepalive():
                    ka_bytes = await send_keep_alive(account_region)
                    while True:
                        await asyncio.sleep(bypass_ka_jitter(3.0))
                        try:
                            if writer and (not writer.is_closing()):
                                writer.write(ka_bytes)
                                await writer.drain()
                        except Exception:
                            break
                gateway_ping_task = asyncio.create_task(func_gateway_keepalive())
                connection_start_time = asyncio.get_running_loop().time()
                last_watchdog_check = connection_start_time
                _search_started_at['t'] = None
                search_attempts = 0
                if account_region:
                    current_search_region = str(account_region).upper()
                elif reconnect_count_total > 0 and reconnect_count_total % REGION_ROTATE_EVERY_N == 0:
                    region_index = (region_index + 1) % len(REGION_ROTATION_LIST)
                    current_search_region = REGION_ROTATION_LIST[region_index]
                    print_warning(f'[REGION ROTATE] {uid_str} -> {current_search_region}')
                else:
                    current_search_region = REGION_ROTATION_LIST[region_index]
                async with ts['lock']:
                    my_epoch = int(ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8'), 0))
                    ts['peers'][uid_str] = {bytes([_x ^ 83 for _x in [36, 33, 58, 39, 54, 33]]).decode('utf-8'): writer, bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'): current_account_data, bytes([_x ^ 83 for _x in [56, 54, 42]]).decode('utf-8'): current_key, bytes([_x ^ 83 for _x in [58, 37]]).decode('utf-8'): current_iv}
                    ts.setdefault(bytes([_x ^ 83 for _x in [56, 61, 60, 36, 61, 12, 38, 58, 55, 32]]).decode('utf-8'), set()).add(uid_str)
                    if len(ts['known_uids']) >= TEAM_BOTS:
                        ts['fixed_leader'] = min(ts['known_uids'])
                        ts['leader_uid'] = ts['fixed_leader']
                    elif ts.get(bytes([_x ^ 83 for _x in [53, 58, 43, 54, 55, 12, 63, 54, 50, 55, 54, 33]]).decode('utf-8')):
                        ts['leader_uid'] = ts['fixed_leader']
                    elif ts['leader_uid'] is None or uid_str < str(ts['leader_uid']):
                        ts['leader_uid'] = uid_str
                print_success(f'[ONLINE] {uid_str} connected (Lv.{current_level} · {current_search_region})')
                if TEAM_MODE:
                    team_coord_task = asyncio.create_task(_team_coordinator(my_epoch))
                    member_trigger_task = asyncio.create_task(_member_match_trigger(my_epoch))
                else:
                    await start_game_battle_royale(current_search_region, client_version, writer, current_key, current_iv)
                    _search_started_at['t'] = asyncio.get_running_loop().time()
                    print_info(f'[SEARCH] Solo BR Ranked searching ({current_search_region})...')
                recv_buf = bytearray()

                async def _read_next_frame():
                    while True:
                        if len(recv_buf) >= 5:
                            if recv_buf[1] == 0:
                                flen = int.from_bytes(recv_buf[2:5], bytes([_x ^ 83 for _x in [49, 58, 52]]).decode('utf-8'))
                                total_len = 5 + flen
                                if 0 < flen <= 65536:
                                    while len(recv_buf) < total_len:
                                        more = await asyncio.wait_for(reader.read(8192), timeout=2.0)
                                        if not more:
                                            raise ConnectionError(bytes([_x ^ 83 for _x in [48, 63, 60, 32, 54, 55]]).decode('utf-8'))
                                        recv_buf.extend(more)
                                    frame = bytes(recv_buf[:total_len])
                                    del recv_buf[:total_len]
                                    return frame
                            frame = bytes(recv_buf)
                            recv_buf.clear()
                            return frame
                        if recv_buf:
                            try:
                                more = await asyncio.wait_for(reader.read(8192), timeout=0.15)
                                if not more:
                                    raise ConnectionError(bytes([_x ^ 83 for _x in [48, 63, 60, 32, 54, 55]]).decode('utf-8'))
                                recv_buf.extend(more)
                                continue
                            except asyncio.TimeoutError:
                                frame = bytes(recv_buf)
                                recv_buf.clear()
                                return frame
                        chunk = await asyncio.wait_for(reader.read(8192), timeout=1.0)
                        if not chunk:
                            raise ConnectionError(bytes([_x ^ 83 for _x in [48, 63, 60, 32, 54, 55]]).decode('utf-8'))
                        recv_buf.extend(chunk)
                while True:
                    if TEAM_MODE and int(ts.get(bytes([_x ^ 83 for _x in [54, 35, 60, 48, 59]]).decode('utf-8'), 0)) != my_epoch:
                        raise ConnectionError(bytes([_x ^ 83 for _x in [0, 34, 38, 50, 55, 115, 48, 42, 48, 63, 54, 115, 33, 54, 32, 39, 50, 33, 39]]).decode('utf-8'))
                    play_matches[:] = [m for m in play_matches if not m.done()]
                    active = await _get_match_count(uid_str)
                    if bot_state.is_paused(uid_str):
                        try:
                            bot_state.update_status(uid_str, bytes([_x ^ 83 for _x in [3, 18, 6, 0, 22, 23]]).decode('utf-8'), active)
                        except Exception:
                            pass
                        await asyncio.sleep(1.0)
                        last_watchdog_check = asyncio.get_running_loop().time()
                        no_response_count = 0
                        continue
                    holding_max = MAX_CONCURRENT_MATCHES > 0 and active >= MAX_CONCURRENT_MATCHES
                    forming_team = TEAM_MODE and await _team_member_count(ts=ts) < TEAM_SIZE
                    if TEAM_MODE and (not forming_team) and ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 58, 61, 52]]).decode('utf-8')) and (_search_started_at['t'] is None):
                        _search_started_at['t'] = ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 12, 32, 39, 50, 33, 39, 54, 55, 12, 50, 39]]).decode('utf-8')) or asyncio.get_running_loop().time()
                    if holding_max:
                        st_label = bytes([_x ^ 83 for _x in [26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8')
                    elif _search_started_at['t'] is not None or (TEAM_MODE and ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 58, 61, 52]]).decode('utf-8')) and (not forming_team)):
                        st_label = bytes([_x ^ 83 for _x in [0, 22, 18, 1, 16, 27, 26, 29, 20]]).decode('utf-8')
                    elif active > 0:
                        st_label = bytes([_x ^ 83 for _x in [26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8')
                    elif TEAM_MODE and forming_team:
                        st_label = bytes([_x ^ 83 for _x in [26, 29, 12, 7, 22, 18, 30]]).decode('utf-8')
                    else:
                        st_label = bytes([_x ^ 83 for _x in [28, 29, 31, 26, 29, 22]]).decode('utf-8')
                    try:
                        bot_state.update_status(uid_str, st_label, active)
                    except Exception:
                        pass
                    now = asyncio.get_running_loop().time()
                    any_peer_holding = False
                    if MAX_CONCURRENT_MATCHES > 0 and TEAM_MODE and (forming_team or _search_started_at['t'] is None) and (not holding_max):
                        try:
                            async with ts['lock']:
                                _pids = list(ts['peers'].keys())
                            for _pid in _pids:
                                if await _get_match_count(_pid) >= MAX_CONCURRENT_MATCHES:
                                    any_peer_holding = True
                                    break
                        except Exception:
                            pass
                    waiting_peers = TEAM_MODE and len(ts['peers']) < TEAM_BOTS
                    if holding_max or any_peer_holding or waiting_peers:
                        connection_start_time = now
                        last_watchdog_check = now
                        no_response_count = 0
                    elif forming_team or _search_started_at['t'] is None:
                        no_response_count = 0
                        if now - connection_start_time >= MATCH_SEARCH_TIMEOUT + 30.0:
                            await _trigger_squad_restart(ts, f'Team wait >{int(MATCH_SEARCH_TIMEOUT + 30)}s -> restarting squad')
                            raise ConnectionError(bytes([_x ^ 83 for _x in [7, 54, 50, 62, 115, 36, 50, 58, 39, 115, 33, 54, 32, 39, 50, 33, 39]]).decode('utf-8'))
                    elif now - last_watchdog_check >= MATCH_WATCHDOG_CHECK:
                        last_watchdog_check = now
                        search_attempts += 1
                        s_start = ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 12, 32, 39, 50, 33, 39, 54, 55, 12, 50, 39]]).decode('utf-8')) if TEAM_MODE and ts.get(bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 58, 61, 52]]).decode('utf-8')) else _search_started_at['t']
                        sd = now - s_start if s_start is not None else 0.0
                        is_leader_now = not TEAM_MODE or ts.get(bytes([_x ^ 83 for _x in [63, 54, 50, 55, 54, 33, 12, 38, 58, 55]]).decode('utf-8')) == uid_str
                        if sd >= MATCH_SEARCH_TIMEOUT and is_leader_now:
                            print_info(f'[SEARCH] Still searching {int(sd)}s / {int(MATCH_SEARCH_TIMEOUT)}s...')
                        if is_leader_now and (sd >= MATCH_SEARCH_TIMEOUT or search_attempts >= MAX_SEARCH_ATTEMPTS) or (not is_leader_now and sd >= MATCH_SEARCH_TIMEOUT + 15.0):
                            async with ts['lock']:
                                ts['consecutive_search_timeouts'] = int(ts.get(bytes([_x ^ 83 for _x in [48, 60, 61, 32, 54, 48, 38, 39, 58, 37, 54, 12, 32, 54, 50, 33, 48, 59, 12, 39, 58, 62, 54, 60, 38, 39, 32]]).decode('utf-8'), 0)) + 1
                                c_timeouts = ts['consecutive_search_timeouts']
                            if c_timeouts >= 2:
                                print_warning(f'[SEARCH] {c_timeouts}x search timeouts -> refreshing login session for squad')
                                async with ts['lock']:
                                    ts['consecutive_search_timeouts'] = 0
                                    for _pinfo in ts['peers'].values():
                                        _pd = _pinfo.get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8')) or {}
                                        for _ck in (_pd.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')), _pd.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))):
                                            if _ck:
                                                cache_invalidate(str(_ck))
                                if current_account_data:
                                    for _ck in (current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')), current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))):
                                        if _ck:
                                            cache_invalidate(str(_ck))
                                await _trigger_squad_restart(ts, f'No match in {int(MATCH_SEARCH_TIMEOUT)}s x{c_timeouts} -> refreshing session')
                                raise ConnectionError(bytes([_x ^ 83 for _x in [16, 50, 48, 59, 54, 115, 54, 43, 35, 58, 33, 54, 55]]).decode('utf-8'))
                            await _trigger_squad_restart(ts, f'No match in {int(MATCH_SEARCH_TIMEOUT)}s -> restarting search')
                            raise ConnectionError(bytes([_x ^ 83 for _x in [0, 54, 50, 33, 48, 59, 115, 39, 58, 62, 54, 60, 38, 39, 115, 106, 99, 32, 115, 126, 115, 33, 54, 32, 39, 50, 33, 39]]).decode('utf-8'))
                    try:
                        data = await _read_next_frame()
                    except asyncio.TimeoutError:
                        if not holding_max and (not forming_team) and (_search_started_at['t'] is not None):
                            no_response_count += 1
                            if TEAM_MODE:
                                if no_response_count > max(30, int(TEAM_IDLE_ITERS_TEAM * 0.3)):
                                    raise ConnectionError(bytes([_x ^ 83 for _x in [7, 54, 50, 62, 115, 58, 55, 63, 54, 115, 39, 58, 62, 54, 60, 38, 39]]).decode('utf-8'))
                            elif no_response_count > 36:
                                raise ConnectionError(bytes([_x ^ 83 for _x in [58, 55, 63, 54]]).decode('utf-8'))
                        continue
                    if not data:
                        raise ConnectionError(bytes([_x ^ 83 for _x in [48, 63, 60, 32, 54, 55]]).decode('utf-8'))
                    hex_data = data.hex()
                    pl = len(data)
                    no_response_count = 0
                    if DEBUG_TEAM_PACKETS and (not hex_data.startswith(bytes([_x ^ 83 for _x in [99, 96, 99, 99]]).decode('utf-8'))) and (not hex_data.startswith(bytes([_x ^ 83 for _x in [99, 101, 99, 99]]).decode('utf-8'))):
                        print_info(f'[RAW-IN {uid_str}] len={pl} prefix={hex_data[:24]}')
                    if hex_data.startswith(bytes([_x ^ 83 for _x in [99, 101, 99, 99]]).decode('utf-8')) and pl > 20:
                        await _process_social_packet(data, current_account_data, tag=bytes([_x ^ 83 for _x in [30, 18, 26, 29]]).decode('utf-8'))
                        continue
                    if hex_data.startswith(bytes([_x ^ 83 for _x in [99, 102]]).decode('utf-8')) and pl > 10:
                        await _handle_team_invite(hex_data, pl, uid_str, current_account_data, current_key, current_iv, writer, ts=ts)
                        continue
                    if hex_data.startswith(bytes([_x ^ 83 for _x in [99, 96, 99, 99]]).decode('utf-8')) and 10 < pl < 30:
                        continue
                    if hex_data.startswith(bytes([_x ^ 83 for _x in [99, 96, 99, 99]]).decode('utf-8')) and pl >= 150:
                        print_success(f'[MATCH FOUND] {uid_str} ({current_search_region}) -> connecting UDP...')
                        async with ts['lock']:
                            ts['searching'] = False
                            ts['search_started_at'] = None
                            ts['consecutive_search_timeouts'] = 0
                        _search_started_at['t'] = None
                        for tk in (team_coord_task, member_trigger_task):
                            if tk and (not tk.done()):
                                tk.cancel()
                        team_coord_task = None
                        member_trigger_task = None
                        _team_active['flag'] = False
                        try:
                            res = {}
                            try:
                                res = decode_protobuf_dict_safe(hex_data[10:])
                            except Exception:
                                res = {}
                            if not isinstance(res, dict) or (bytes([_x ^ 83 for _x in [102]]).decode('utf-8') not in res and bytes([_x ^ 83 for _x in [103, 97]]).decode('utf-8') not in res):
                                for _moff in (10, 8, 6, 12, 4, 0):
                                    if _moff >= len(hex_data):
                                        continue
                                    try:
                                        _cand = decode_protobuf_dict_safe(hex_data[_moff:])
                                        if not (isinstance(_cand, dict) and (bytes([_x ^ 83 for _x in [102]]).decode('utf-8') in _cand or bytes([_x ^ 83 for _x in [103, 97]]).decode('utf-8') in _cand)):
                                            _cand = _recursive_dict(Parser().parse(hex_data[_moff:]))
                                        if isinstance(_cand, dict) and (bytes([_x ^ 83 for _x in [102]]).decode('utf-8') in _cand or bytes([_x ^ 83 for _x in [103, 97]]).decode('utf-8') in _cand):
                                            res = _cand
                                            break
                                    except Exception:
                                        pass
                            token = udp_key = match_code = server_ip_port = None
                            match_account_id = block_val = None
                            if bytes([_x ^ 83 for _x in [103, 97]]).decode('utf-8') in res and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in res['42']:
                                match_code = res['42']['data']
                            if bytes([_x ^ 83 for _x in [102]]).decode('utf-8') in res and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in res['5']:
                                r5 = res['5']['data']
                                server_ip_port = r5.get(bytes([_x ^ 83 for _x in [97]]).decode('utf-8'), {}).get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'))
                                udp_key = r5.get(bytes([_x ^ 83 for _x in [96]]).decode('utf-8'), {}).get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'))
                                token = r5.get(bytes([_x ^ 83 for _x in [103]]).decode('utf-8'), {}).get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'))
                                if bytes([_x ^ 83 for _x in [103, 97]]).decode('utf-8') in r5:
                                    match_code = r5['42']['data']
                            if bytes([_x ^ 83 for _x in [98]]).decode('utf-8') in res and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in res['1']:
                                match_account_id = res['1']['data']
                            if bytes([_x ^ 83 for _x in [102]]).decode('utf-8') in res and bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8') in res['5']:
                                block_val = res['5']['data'].get(bytes([_x ^ 83 for _x in [98]]).decode('utf-8'), {}).get(bytes([_x ^ 83 for _x in [55, 50, 39, 50]]).decode('utf-8'))
                            effective = match_account_id or account_id or bytes([_x ^ 83 for _x in [17, 23, 12, 17, 28, 7]]).decode('utf-8')
                            if token and udp_key and match_code and server_ip_port:
                                try:
                                    async with ts['lock']:
                                        ts['pk_code'] = str(match_code)
                                        ts['team_code'] = str(match_code)
                                    if DEBUG_TEAM_PACKETS:
                                        print_colored(f'[PK] Room={match_code} Server={server_ip_port} Key={udp_key}', Colors.MAGENTA)
                                except Exception:
                                    pass
                                acc_tok = current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'), '') if current_account_data else ''
                                mid, mp = (BR_MODE_ID, BR_MAP_ID)
                                tag = bytes([_x ^ 83 for _x in [17, 18, 7, 7, 31, 22, 12, 1, 28, 10, 18, 31, 22]]).decode('utf-8')
                                thunder, sharma = await build_match_startup_packets(token, udp_key, match_code, effective, block_val or 0, server_ip=server_ip_port, region=account_region, client_version=client_version, access_token=acc_tok, mode_id=mid, map_id=mp)
                                match_index = await _inc_match(uid_str)
                                try:
                                    bot_state.increment_match_started()
                                except Exception:
                                    pass
                                new_match = asyncio.create_task(play_game(server_ip_port, thunder, sharma, udp_key, match_code, effective, current_search_region, client_version, current_key, current_iv, match_index=match_index, on_match_complete=trigger_post_match_refresh, bot_uid=uid_str))
                                register_match_task(uid_str, new_match)
                                if current_account_data and current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')):
                                    register_match_task(str(current_account_data['auth_uid']), new_match)
                                play_matches.append(new_match)
                                consecutive_parse_failures = 0
                                active_now = match_index
                                try:
                                    bot_state.update_status(uid_str, bytes([_x ^ 83 for _x in [26, 29, 12, 30, 18, 7, 16, 27]]).decode('utf-8'), active_now)
                                except Exception:
                                    pass
                                _mcap = f'{active_now}/{MAX_CONCURRENT_MATCHES}' if MAX_CONCURRENT_MATCHES > 0 else f'{active_now} live'
                                print_success(f'[MATCH FOUND] {uid_str} ({current_search_region}) -> {server_ip_port} | Match #{match_index} ({_mcap}) · Instant reconnect')
                                async with ts['lock']:
                                    ts['peers'].pop(uid_str, None)
                                await _team_member_leave(uid_str, ts=ts)
                                await _close_writer_fast(writer)
                                await asyncio.sleep(NEW_MATCH_DELAY)
                                reconnects = 0
                                reconnect_count_total += 1
                                break
                            else:
                                consecutive_parse_failures += 1
                                print_warning(f'[FUNC] Non-match big pkt #{consecutive_parse_failures}')
                                if consecutive_parse_failures >= MAX_CONSECUTIVE_PARSE_FAILURES:
                                    consecutive_parse_failures = 0
                                await _close_writer_fast(writer)
                                await asyncio.sleep(NON_MATCH_RECONNECT_DELAY)
                                break
                        except Exception as e:
                            print_error(f'[FUNC] Match parse: {e}')
                            consecutive_parse_failures += 1
                            await _close_writer_fast(writer)
                            await asyncio.sleep(NON_MATCH_RECONNECT_DELAY)
                            break
                    if 30 <= pl <= 40:
                        continue
            except asyncio.CancelledError:
                print_warning(f'[FUNC] Cancelled — cancel {len(play_matches)} UDP')
                for m in play_matches:
                    if not m.done():
                        m.cancel()
                if play_matches:
                    await asyncio.gather(*play_matches, return_exceptions=True)
                play_matches.clear()
                if gateway_ping_task:
                    gateway_ping_task.cancel()
                async with ts['lock']:
                    ts['peers'].pop(uid_str, None)
                    if not ts.get(bytes([_x ^ 83 for _x in [53, 58, 43, 54, 55, 12, 63, 54, 50, 55, 54, 33]]).decode('utf-8')) and ts['leader_uid'] == uid_str:
                        ts['leader_uid'] = min(ts['peers'].keys()) if ts['peers'] else None
                        if DEBUG_TEAM_PACKETS and ts['leader_uid']:
                            print_info(f"[TEAM] new leader: {ts['leader_uid']}")
                await _team_member_leave(uid_str, ts=ts)
                raise
            except Exception as e:
                if gateway_ping_task:
                    gateway_ping_task.cancel()
                err_s = str(e)
                is_clean_restart = bytes([_x ^ 83 for _x in [33, 54, 32, 39, 50, 33, 39]]).decode('utf-8') in err_s.lower() or bytes([_x ^ 83 for _x in [32, 54, 50, 33, 48, 59, 115, 39, 58, 62, 54, 60, 38, 39]]).decode('utf-8') in err_s.lower()
                if not is_clean_restart:
                    print_warning(f'[RECONNECT] {uid_str}: {err_s}')
                play_matches[:] = [m for m in play_matches if not m.done()]
                await _close_writer_fast(writer)
                if bytes([_x ^ 83 for _x in [16, 50, 48, 59, 54, 115, 54, 43, 35, 58, 33, 54, 55]]).decode('utf-8') in err_s:
                    print_warning(f'[LOGIN] Refreshing session for {uid_str}')
                    break
                if conn_opened_at and time.time() - conn_opened_at < 4.0 and (not is_clean_restart):
                    instant_drops += 1
                    if instant_drops >= 3:
                        print_warning(f'[LOGIN] {uid_str} dropped immediately {instant_drops}x -> invalidating cache & re-logging in')
                        try:
                            if current_account_data:
                                for ck in (current_account_data.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')), current_account_data.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))):
                                    if ck:
                                        cache_invalidate(str(ck))
                        except Exception:
                            pass
                        break
                elif conn_opened_at and time.time() - conn_opened_at >= 10.0:
                    instant_drops = 0
                if is_clean_restart:
                    reconnects = 0
                    await asyncio.sleep(0.1)
                    continue
                reconnect_count_total += 1
                reconnects += 1
                if reconnects > max_reconnects:
                    reconnects = 0
                    await asyncio.sleep(0.5)
                    continue
                await asyncio.sleep(bypass_human_reconnect_delay(reconnects))
            finally:
                _team_active['flag'] = False
                for tk in (team_coord_task, member_trigger_task):
                    if tk and (not tk.done()):
                        tk.cancel()
                        try:
                            await tk
                        except (asyncio.CancelledError, Exception):
                            pass
                if gateway_ping_task:
                    gateway_ping_task.cancel()
                await _close_writer_fast(writer)
                async with ts['lock']:
                    ts['peers'].pop(uid_str, None)
                    if not ts.get(bytes([_x ^ 83 for _x in [53, 58, 43, 54, 55, 12, 63, 54, 50, 55, 54, 33]]).decode('utf-8')) and ts['leader_uid'] == uid_str:
                        ts['leader_uid'] = min(ts['peers'].keys()) if ts['peers'] else None
                        if DEBUG_TEAM_PACKETS and ts['leader_uid']:
                            print_info(f"[TEAM] new leader: {ts['leader_uid']}")
                await _team_member_leave(uid_str, ts=ts)
                _team_active['flag'] = True
    except asyncio.CancelledError:
        for m in play_matches:
            if not m.done():
                m.cancel()
        if play_matches:
            await asyncio.gather(*play_matches, return_exceptions=True)
        play_matches.clear()
        raise

async def informational(addrs, starter_packet, key, iv, region='ID', max_reconnects=3):
    reconnects = 0
    if not addrs or bytes([_x ^ 83 for _x in [105]]).decode('utf-8') not in str(addrs):
        return
    ip, port = addrs.split(bytes([_x ^ 83 for _x in [105]]).decode('utf-8'))
    if str(port) == bytes([_x ^ 83 for _x in [96, 106, 101, 106, 106]]).decode('utf-8'):
        return
    while True:
        writer = None
        ping_task = None
        try:
            rip = await resolve_host_cloudflare(ip, fallback_tcp=True)
            reader, writer = await asyncio.wait_for(asyncio.open_connection(rip, int(port), family=socket.AF_INET), timeout=8.0)
            rs = writer.get_extra_info(bytes([_x ^ 83 for _x in [32, 60, 48, 56, 54, 39]]).decode('utf-8'))
            if rs:
                optimize_tcp_socket(rs)
            writer.write(bytes.fromhex(starter_packet))
            await writer.drain()
            reconnects = 0
            try:
                ka = await send_keep_alive(region)
                if ka and (not writer.is_closing()):
                    writer.write(ka)
                    await asyncio.wait_for(writer.drain(), timeout=3)
            except Exception:
                pass

            async def info_ka():
                ka = await send_keep_alive(region)
                while True:
                    await asyncio.sleep(bypass_ka_jitter(8.0))
                    try:
                        if writer and (not writer.is_closing()):
                            writer.write(ka)
                            await writer.drain()
                    except Exception:
                        break
            ping_task = asyncio.create_task(info_ka())
            while True:
                data = await reader.read(8192)
                if not data:
                    raise ConnectionError(bytes([_x ^ 83 for _x in [48, 63, 60, 32, 54, 55]]).decode('utf-8'))
        except asyncio.CancelledError:
            if ping_task:
                ping_task.cancel()
            if writer:
                try:
                    writer.close()
                    await writer.wait_closed()
                except Exception:
                    pass
            raise
        except Exception:
            if ping_task:
                ping_task.cancel()
            if writer:
                try:
                    writer.close()
                    await writer.wait_closed()
                except Exception:
                    pass
            reconnects += 1
            if reconnects > max_reconnects:
                await asyncio.sleep(3)
                reconnects = 0
            else:
                await asyncio.sleep(1)

def _register_credentials(ad):
    try:
        acc_id = str(ad['account_id'])
        bot_state.account_credentials[acc_id] = ad
        if ad.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')):
            bot_state.account_credentials[str(ad['auth_uid'])] = ad
        if ad.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 60, 56, 54, 61]]).decode('utf-8')):
            bot_state.account_credentials[f"tok_{ad['auth_token'][:20]}"] = ad
    except Exception:
        pass

async def refresh_account_profile(ad_or_uid):
    try:
        if isinstance(ad_or_uid, str):
            uid = str(ad_or_uid)
            ad = bot_state.account_credentials.get(uid)
        else:
            ad = ad_or_uid
            uid = str(ad.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'))) if ad else bytes([_x ^ 83 for _x in [108]]).decode('utf-8')
        if not ad:
            return
        url = ad.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8'))
        token = ad.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'))
        rel = ad.get(bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'))
        payload = ad.get(bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 35, 50, 42, 63, 60, 50, 55, 12, 55, 50, 39, 50]]).decode('utf-8'))
        if not (url and token and rel and payload):
            return
        res = await send_getlogin(payload, url, token, rel)
        if not res:
            return
        rp, dd = res

        def _si(v, d):
            try:
                if v is None or v == '':
                    return d
                return int(v)
            except Exception:
                return d
        level = _si(get_proto_field(dd, 6, None), None)
        exp = _si(get_proto_field(dd, 7, None), None)
        likes = _si(get_proto_field(dd, 8, None), None)
        try:
            nick = rp.nickname or get_proto_field(dd, 4, '') or ''
        except Exception:
            nick = ''
        if level is None and exp is None:
            return
        level = level if level is not None else 1
        exp = exp if exp is not None else 0
        likes = likes if likes is not None else 0
        acc_id = str(ad['account_id'])
        old_lv = 0
        old_ex = 0
        try:
            if acc_id in bot_state.accounts:
                old_lv = int(bot_state.accounts[acc_id].get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), 0) or 0)
                old_ex = int(bot_state.accounts[acc_id].get(bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'), 0) or 0)
        except Exception:
            pass
        try:
            bot_state.update_exp(acc_id, exp, level)
        except Exception:
            pass
        if likes > 0 and acc_id in bot_state.accounts:
            bot_state.accounts[acc_id]['likes'] = likes
        if nick and acc_id in bot_state.accounts:
            bot_state.accounts[acc_id]['nickname'] = nick
        _update_cache_profile(ad, level, exp)
        ad['level'] = level
        ad['exp'] = exp
        if likes > 0:
            ad['likes'] = likes
        if nick:
            ad['nickname'] = nick
        pass
    except Exception:
        pass

async def process_account_uid_pass(uid, password, region_hint=None):
    cached = cache_get(uid)
    if cached and cached.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8')) and cached.get(bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8')):
        if DEBUG_TEAM_PACKETS:
            print_success(f'[CACHE] {uid} loaded')
        acc_id = str(cached['account_id'])
        bot_state.register_account(uid=acc_id, nickname=cached.get(bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8'), f'Player_{acc_id}'), region=cached.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')), level=cached.get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), 1), exp=cached.get(bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'), 0), likes=cached.get(bytes([_x ^ 83 for _x in [63, 58, 56, 54, 32]]).decode('utf-8'), 0), token=cached.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8')), auth_uid=str(uid))
        _register_credentials(cached)
        return cached
    print_info(f'[LOGIN] UID {uid}...')
    try:
        region_hint = str(region_hint or bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')).upper()
        lang_hint = REGION_LANG.get(region_hint, bytes([_x ^ 83 for _x in [54, 61]]).decode('utf-8'))
        vc = await version_config(region_hint)
        if not vc:
            return None
        rel, cv, su, _gop_1, _app_ver = vc
        tg = await get_access_token(uid, password)
        if tg == bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8'):
            return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
        if not tg:
            return None
        oid, at, pf = tg
        dev = get_device_for_account(uid)
        lpd_gl = None
        try:
            ml_payload, gl_payload = await get_payload(at, oid, str(pf), cv, lang_code=lang_hint, region=region_hint, uid_hint=uid)
            lpd = ml_payload
            lpd_gl = gl_payload
        except Exception:
            lpd = await build_majorlogin_payload(oid, at, pf, cv, dev, region=region_hint)
        if not lpd:
            return None
        mresp = await send_majorlogin(lpd, rel, su)
        if mresp == bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8'):
            return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
        if mresp is None:
            return None
        eff_region = mresp.region or region_hint or get_proto_field(None, 3, bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'))
        eff_srv_url = _normalize_server_url(mresp.url, eff_region)
        gl = await send_getlogin(lpd_gl or lpd, eff_srv_url, mresp.token, rel)
        if gl is None:
            return None
        rp, dd = gl
        acc_id = str(mresp.account_id)
        level = int(get_proto_field(dd, 6, 1) or 1)
        exp = int(get_proto_field(dd, 7, 0) or 0)
        likes = int(get_proto_field(dd, 8, 0) or 0)
        nick = rp.nickname or get_proto_field(dd, 4, f'Player_{acc_id}')
        region = mresp.region or get_proto_field(dd, 3, bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'))
        eff_srv_url = _normalize_server_url(eff_srv_url, region)
        bot_state.register_account(uid=acc_id, nickname=nick, region=region, level=level, exp=exp, likes=likes, token=mresp.token, auth_uid=str(uid))
        print_success(f'[OK] {acc_id} | {nick} | Lvl{level} | BATTLE ROYALE')
        ad = {bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'): mresp.account_id, bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8'): nick, bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'): region, bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'): level, bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'): exp, bytes([_x ^ 83 for _x in [63, 58, 56, 54, 32]]).decode('utf-8'): likes, bytes([_x ^ 83 for _x in [60, 35, 54, 61, 12, 58, 55]]).decode('utf-8'): oid, bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'): at, bytes([_x ^ 83 for _x in [35, 63, 50, 39, 53, 60, 33, 62]]).decode('utf-8'): str(pf), bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'): mresp.token, bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 39, 58, 62, 54]]).decode('utf-8'): mresp.server_time, bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8'): mresp.aes_ak, bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8'): mresp.iv_i, bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): rp.functional_addrs or get_proto_field(dd, 14), bytes([_x ^ 83 for _x in [58, 61, 53, 60, 33, 62, 50, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): rp.informational_addrs or get_proto_field(dd, 32), bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): rel, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): cv, bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8'): eff_srv_url, bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 59, 60, 32, 39]]).decode('utf-8'): str(su), bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 35, 50, 42, 63, 60, 50, 55, 12, 55, 50, 39, 50]]).decode('utf-8'): lpd_gl or lpd, bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [52, 38, 54, 32, 39]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8'): uid, bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 35, 50, 32, 32, 36, 60, 33, 55]]).decode('utf-8'): password}
        _register_credentials(ad)
        cache_set(uid, ad)
        return ad
    except Exception as e:
        print_error(f'process_account_uid_pass: {e}')
        traceback.print_exc()
        return None

async def process_account_token(access_token):
    cache_key = f'tok_{access_token[:20]}'
    cached = cache_get(cache_key)
    if cached:
        acc_id = str(cached['account_id'])
        bot_state.register_account(uid=acc_id, nickname=cached.get(bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8'), f'Player_{acc_id}'), region=cached.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8')), level=cached.get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), 1), exp=cached.get(bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'), 0), likes=cached.get(bytes([_x ^ 83 for _x in [63, 58, 56, 54, 32]]).decode('utf-8'), 0))
        _register_credentials(cached)
        return cached
    print_info(bytes([_x ^ 83 for _x in [8, 31, 28, 20, 26, 29, 14, 115, 7, 60, 56, 54, 61, 125, 125, 125]]).decode('utf-8'))
    try:
        vc = await version_config()
        if not vc:
            return None
        rel, cv, su, _gop_1, _app_ver = vc
        import requests
        url = f'https://100067.connect.garena.com/oauth/token/inspect?token={access_token}'
        hdrs = {bytes([_x ^ 83 for _x in [6, 32, 54, 33, 126, 18, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [20, 50, 33, 54, 61, 50, 30, 0, 23, 24, 124, 103, 125, 99, 125, 98, 106, 3, 103, 123, 20, 99, 98, 98, 18, 115, 104, 18, 61, 55, 33, 60, 58, 55, 115, 106, 104, 54, 61, 104, 6, 0, 104, 122]]).decode('utf-8')}
        resp = await asyncio.to_thread(requests.get, url, headers=hdrs, timeout=10)
        d = resp.json()
        if bytes([_x ^ 83 for _x in [54, 33, 33, 60, 33]]).decode('utf-8') in d:
            return None
        oid = d.get(bytes([_x ^ 83 for _x in [60, 35, 54, 61, 12, 58, 55]]).decode('utf-8'))
        pf = d.get(bytes([_x ^ 83 for _x in [35, 63, 50, 39, 53, 60, 33, 62]]).decode('utf-8'), 4)
        if not oid:
            return None
        dev = get_device_for_account(oid)
        lpd, lpd_gl = await get_payload(access_token, oid, str(pf), cv, region=bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'), uid_hint=oid)
        if not lpd:
            return None
        mresp = await send_majorlogin(lpd, rel, su)
        if mresp == bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8'):
            return bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8')
        if mresp is None:
            return None
        gl = await send_getlogin(lpd_gl or lpd, mresp.url, mresp.token, rel)
        if gl is None:
            return None
        rp, dd = gl
        acc_id = str(mresp.account_id)
        level = int(get_proto_field(dd, 6, 1) or 1)
        exp = int(get_proto_field(dd, 7, 0) or 0)
        likes = int(get_proto_field(dd, 8, 0) or 0)
        nick = rp.nickname or get_proto_field(dd, 4, f'Player_{acc_id}')
        region = mresp.region or get_proto_field(dd, 3, bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'))
        bot_state.register_account(uid=acc_id, nickname=nick, region=region, level=level, exp=exp, likes=likes, token=mresp.token)
        ad = {bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8'): mresp.account_id, bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8'): nick, bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'): region, bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'): level, bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'): exp, bytes([_x ^ 83 for _x in [63, 58, 56, 54, 32]]).decode('utf-8'): likes, bytes([_x ^ 83 for _x in [60, 35, 54, 61, 12, 58, 55]]).decode('utf-8'): oid, bytes([_x ^ 83 for _x in [50, 48, 48, 54, 32, 32, 12, 39, 60, 56, 54, 61]]).decode('utf-8'): access_token, bytes([_x ^ 83 for _x in [35, 63, 50, 39, 53, 60, 33, 62]]).decode('utf-8'): str(pf), bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'): mresp.token, bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 39, 58, 62, 54]]).decode('utf-8'): mresp.server_time, bytes([_x ^ 83 for _x in [50, 54, 32, 12, 50, 56]]).decode('utf-8'): mresp.aes_ak, bytes([_x ^ 83 for _x in [58, 37, 12, 58]]).decode('utf-8'): mresp.iv_i, bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): rp.functional_addrs or get_proto_field(dd, 14), bytes([_x ^ 83 for _x in [58, 61, 53, 60, 33, 62, 50, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8'): rp.informational_addrs or get_proto_field(dd, 32), bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): rel, bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): cv, bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8'): mresp.url, bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 35, 50, 42, 63, 60, 50, 55, 12, 55, 50, 39, 50]]).decode('utf-8'): lpd, bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 39, 60, 56, 54, 61]]).decode('utf-8'): access_token}
        _register_credentials(ad)
        cache_set(cache_key, ad)
        return ad
    except Exception as e:
        print_error(f'process_account_token: {e}')
        return None

async def run_account_worker(ad, label, group_id=None, clan_id=None):
    acc_id = str(ad['account_id'])
    info_task = None
    exp_task = None
    ping_task = None
    cap_task = None
    if not ad.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8')):
        print_warning(f'[CACHE] {label} missing JWT token -> re-login')
        cache_invalidate(str(ad.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')) or label))
        return
    try:
        reg = ad.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [26, 23]]).decode('utf-8'))
        ad['server_url'] = _normalize_server_url(ad.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')), reg)
        tcp_online = await build_tcp_startup_packet(ad['account_id'], ad['token'], ad['server_time'], ad['aes_ak'], ad['iv_i'], region=reg, typ=bytes([_x ^ 83 for _x in [28, 61, 31, 58, 61, 54]]).decode('utf-8'))
        tcp_chat = await build_tcp_startup_packet(ad['account_id'], ad['token'], ad['server_time'], ad['aes_ak'], ad['iv_i'], region=reg, typ=bytes([_x ^ 83 for _x in [16, 59, 50, 7]]).decode('utf-8'))
        _target_clan = str(clan_id or CLAN_ID or '').strip()
        if (AUTO_JOIN_CLAN or bool(clan_id)) and _target_clan:
            _auid = str(ad.get(bytes([_x ^ 83 for _x in [50, 38, 39, 59, 12, 38, 58, 55]]).decode('utf-8')) or acc_id)
            with _clan_file_lock:
                _done = set()
                if os.path.exists(CLAN_STATE_FILE):
                    try:
                        with open(CLAN_STATE_FILE, bytes([_x ^ 83 for _x in [33]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as _cf:
                            _done = set(json.load(_cf))
                    except Exception:
                        _done = set()
            if _auid in _done:
                print_info(f'[CLAN] {_auid} already in clan (saved) - skip')
            else:
                _okj = False
                for _ct in range(2):
                    try:
                        await asyncio.sleep(1.0 if _ct == 0 else 15.0)
                        _okj, _errj = await join_clan(ad['token'], _target_clan, region_hint=reg, server_url=ad.get(bytes([_x ^ 83 for _x in [32, 54, 33, 37, 54, 33, 12, 38, 33, 63]]).decode('utf-8')))
                        if _okj:
                            break
                        if bytes([_x ^ 83 for _x in [18, 31, 1, 22, 18, 23, 10, 12, 26, 29]]).decode('utf-8') in str(_errj).upper():
                            print_info(f'[CLAN] {_auid} already in a clan - done')
                            _okj = True
                            break
                    except Exception as _ce:
                        print_warning(f'[CLAN] {_ce}')
                if _okj:
                    with _clan_file_lock:
                        _done2 = set()
                        if os.path.exists(CLAN_STATE_FILE):
                            try:
                                with open(CLAN_STATE_FILE, bytes([_x ^ 83 for _x in [33]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as _cf:
                                    _done2 = set(json.load(_cf))
                            except Exception:
                                _done2 = set()
                        _done2.add(_auid)
                        try:
                            with open(CLAN_STATE_FILE, bytes([_x ^ 83 for _x in [36]]).decode('utf-8'), encoding=bytes([_x ^ 83 for _x in [38, 39, 53, 126, 107]]).decode('utf-8')) as _cf:
                                json.dump(sorted(_done2), _cf)
                        except Exception:
                            pass
        if USER_GAME_UID:

            async def _cap_friend_loop():
                while True:
                    await asyncio.sleep(20)
                    try:
                        _url = f"{ad['server_url'].rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))}/ConfirmFriendRequest"
                        _pl = bytes.fromhex(encrypt_api(create_proto({bytes([_x ^ 83 for _x in [98]]).decode('utf-8'): int(USER_GAME_UID), bytes([_x ^ 83 for _x in [97]]).decode('utf-8'): int(acc_id)}).hex()))
                        _hd = {bytes([_x ^ 83 for _x in [50, 38, 39, 59, 60, 33, 58, 41, 50, 39, 58, 60, 61]]).decode('utf-8'): f"Bearer {ad['token']}", bytes([_x ^ 83 for _x in [59, 60, 32, 39]]).decode('utf-8'): ad['server_url'].replace(bytes([_x ^ 83 for _x in [59, 39, 39, 35, 32, 105, 124, 124]]).decode('utf-8'), '').split(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))[0], bytes([_x ^ 83 for _x in [43, 126, 52, 50]]).decode('utf-8'): bytes([_x ^ 83 for _x in [37, 98, 115, 98]]).decode('utf-8'), bytes([_x ^ 83 for _x in [48, 60, 61, 39, 54, 61, 39, 126, 39, 42, 35, 54]]).decode('utf-8'): bytes([_x ^ 83 for _x in [50, 35, 35, 63, 58, 48, 50, 39, 58, 60, 61, 124, 43, 126, 36, 36, 36, 126, 53, 60, 33, 62, 126, 38, 33, 63, 54, 61, 48, 60, 55, 54, 55]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39, 126, 54, 61, 48, 60, 55, 58, 61, 52]]).decode('utf-8'): bytes([_x ^ 83 for _x in [55, 54, 53, 63, 50, 39, 54, 127, 115, 52, 41, 58, 35]]).decode('utf-8'), bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): str(ad.get(bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8'))), bytes([_x ^ 83 for _x in [38, 32, 54, 33, 126, 50, 52, 54, 61, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [6, 61, 58, 39, 42, 3, 63, 50, 42, 54, 33, 124, 97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98, 115, 123, 6, 61, 58, 39, 42, 4, 54, 49, 1, 54, 34, 38, 54, 32, 39, 124, 98, 125, 99, 127, 115, 63, 58, 49, 48, 38, 33, 63, 124, 107, 125, 102, 125, 99, 126, 23, 22, 5, 122]]).decode('utf-8'), bytes([_x ^ 83 for _x in [50, 48, 48, 54, 35, 39]]).decode('utf-8'): bytes([_x ^ 83 for _x in [121, 124, 121]]).decode('utf-8'), bytes([_x ^ 83 for _x in [43, 126, 38, 61, 58, 39, 42, 126, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'): bytes([_x ^ 83 for _x in [97, 99, 98, 107, 125, 103, 125, 98, 97, 53, 98]]).decode('utf-8')}
                        await client.post(_url, headers=_hd, content=_pl, timeout=8.0)
                    except Exception:
                        pass
            cap_task = asyncio.create_task(_cap_friend_loop())
        info_task = None
        if ad.get(bytes([_x ^ 83 for _x in [58, 61, 53, 60, 33, 62, 50, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')) and ad['informational_addrs'] != ad.get(bytes([_x ^ 83 for _x in [53, 38, 61, 48, 39, 58, 60, 61, 50, 63, 12, 50, 55, 55, 33, 32]]).decode('utf-8')):
            try:
                info_task = asyncio.create_task(informational(ad['informational_addrs'], tcp_chat, ad['aes_ak'], ad['iv_i'], region=reg))
            except Exception:
                info_task = None
        if ENABLE_HTTP_PING:
            _phost = str(ad.get(bytes([_x ^ 83 for _x in [63, 60, 52, 58, 61, 12, 59, 60, 32, 39]]).decode('utf-8')) or PING_URL).rstrip(bytes([_x ^ 83 for _x in [124]]).decode('utf-8'))
            _purl = _phost if _phost.endswith(bytes([_x ^ 83 for _x in [124, 3, 58, 61, 52]]).decode('utf-8')) else _phost + bytes([_x ^ 83 for _x in [124, 3, 58, 61, 52]]).decode('utf-8')
            ping_task = asyncio.create_task(ping_worker(acc_id, ad['token'], ad.get(bytes([_x ^ 83 for _x in [33, 54, 63, 54, 50, 32, 54, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [28, 17, 102, 102]]).decode('utf-8')), region=reg, ping_url=_purl))
            if DEBUG_TEAM_PACKETS:
                print_success(f'[PING] Started {acc_id}')

        async def exp_refresher():
            try:
                f = bot_state.account_credentials.get(acc_id)
                if f:
                    await refresh_account_profile(f)
            except Exception:
                pass
            while True:
                await asyncio.sleep(EXP_REFRESH_INTERVAL + random.uniform(-3.0, 3.0))
                try:
                    f = bot_state.account_credentials.get(acc_id)
                    if f:
                        await refresh_account_profile(f)
                except Exception:
                    pass
        exp_task = asyncio.create_task(exp_refresher())
        await functional_battle_royale(ad['functional_addrs'], tcp_online, ad.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')), ad.get(bytes([_x ^ 83 for _x in [48, 63, 58, 54, 61, 39, 12, 37, 54, 33, 32, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [98, 125, 98, 96, 97, 125, 97, 98]]).decode('utf-8')), ad['aes_ak'], ad['iv_i'], account_id=acc_id, account_data=ad, account_level=int(ad.get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), 2) or 2), group_id=group_id)
    except asyncio.CancelledError:
        raise
    except Exception as e:
        print_error(f'run_account_worker {label}: {e}')
    finally:
        for t in (info_task, exp_task, ping_task, cap_task):
            if t and (not t.done()):
                t.cancel()
        for t in (info_task, exp_task, ping_task, cap_task):
            if t:
                try:
                    await t
                except Exception:
                    pass

async def account_loop_guest(uid, password, region_override=None, clan_override=None, group_id=None):
    while True:
        try:
            print_info(f'[LOGIN] Guest {uid}...')
            try:
                bot_state.update_status(str(uid), bytes([_x ^ 83 for _x in [16, 28, 29, 29, 22, 16, 7, 26, 29, 20]]).decode('utf-8'), None)
            except Exception:
                pass
            ad = await process_account_uid_pass(uid, password, region_hint=region_override)
            if ad == bytes([_x ^ 83 for _x in [17, 18, 29, 29, 22, 23]]).decode('utf-8'):
                print_error(f'[BANNED] Account {uid} permanently banned — stopping worker')
                try:
                    bot_state.update_status(str(uid), bytes([_x ^ 83 for _x in [22, 1, 1, 28, 1]]).decode('utf-8'))
                except Exception:
                    pass
                break
            if not ad:
                print_error(f'Login failed {uid}, retry 2s')
                try:
                    bot_state.update_status(str(uid), bytes([_x ^ 83 for _x in [22, 1, 1, 28, 1]]).decode('utf-8'))
                except Exception:
                    pass
                await asyncio.sleep(2)
                continue
            if region_override:
                ad['region'] = region_override
            if ad.get(bytes([_x ^ 83 for _x in [50, 48, 48, 60, 38, 61, 39, 12, 58, 55]]).decode('utf-8')):
                bot_state.register_account(uid=str(ad['account_id']), nickname=ad.get(bytes([_x ^ 83 for _x in [61, 58, 48, 56, 61, 50, 62, 54]]).decode('utf-8'), f"Player_{ad['account_id']}"), region=ad.get(bytes([_x ^ 83 for _x in [33, 54, 52, 58, 60, 61]]).decode('utf-8'), bytes([_x ^ 83 for _x in [17, 23]]).decode('utf-8')), level=ad.get(bytes([_x ^ 83 for _x in [63, 54, 37, 54, 63]]).decode('utf-8'), 1), exp=ad.get(bytes([_x ^ 83 for _x in [54, 43, 35]]).decode('utf-8'), 0), likes=ad.get(bytes([_x ^ 83 for _x in [63, 58, 56, 54, 32]]).decode('utf-8'), 0), token=ad.get(bytes([_x ^ 83 for _x in [39, 60, 56, 54, 61]]).decode('utf-8')), auth_uid=str(uid))
            await run_account_worker(ad, uid, group_id=group_id, clan_id=clan_override)
            print_warning(f'Session end {uid}, reconnect 0.15s')
            await asyncio.sleep(0.15)
        except asyncio.CancelledError:
            print_warning(f'Worker {uid} stopped')
            cancel_matches_for_uid(uid)
            try:
                bot_state.update_status(str(uid), bytes([_x ^ 83 for _x in [28, 21, 21, 31, 26, 29, 22]]).decode('utf-8'), 0)
            except Exception:
                pass
            break
        except Exception as e:
            print_error(f'Error {uid}: {e}, retry 1.5s')
            await asyncio.sleep(1.5)

async def account_loop_token(token):
    label = token[:10]
    while True:
        try:
            ad = await process_account_token(token)
            if not ad:
                print_error(bytes([_x ^ 83 for _x in [31, 60, 52, 58, 61, 115, 39, 60, 56, 54, 61, 115, 53, 50, 58, 63, 127, 115, 33, 54, 39, 33, 42, 115, 97, 32]]).decode('utf-8'))
                await asyncio.sleep(2)
                continue
            acc_id = str(ad['account_id'])
            await run_account_worker(ad, acc_id)
            await asyncio.sleep(0.15)
        except asyncio.CancelledError:
            print_warning(f'Token {label} stopped')
            break
        except Exception as e:
            print_error(f'Token error: {e}, retry 1.5s')
            await asyncio.sleep(1.5)

def _parse_accounts_txt(filepath: str) -> List[Dict[str, str]]:
    accounts = []
    seen = set()
    if not os.path.exists(filepath):
        return accounts
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for raw in f:
                line = raw.strip()
                if not line or line.startswith("#"):
                    continue
                uid, pwd = "", ""
                for sep in (":", "|", ","):
                    if sep in line:
                        parts = line.split(sep, 1)
                        uid, pwd = parts[0].strip(), parts[1].strip()
                        break
                if not uid:
                    parts = line.split()
                    if len(parts) >= 2:
                        uid, pwd = parts[0].strip(), parts[1].strip()
                if uid and pwd and uid not in seen:
                    seen.add(uid)
                    accounts.append({"uid": uid, "password": pwd})
    except Exception as e:
        print_error(f"accounts.txt load error: {e}")
    return accounts

def load_accounts():
    accounts = _parse_accounts_txt(ACCOUNTS_TXT_FILE)
    if accounts:
        return accounts
    if os.path.exists(ACCOUNTS_FILE):
        try:
            with open(ACCOUNTS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    accounts = data
        except Exception as e:
            print_error(f"load: {e}")
    if not accounts and FALLBACK_UID and FALLBACK_PASSWORD:
        accounts.append({"uid": FALLBACK_UID, "password": FALLBACK_PASSWORD})
    return accounts

async def main():
    global TEAM_SIZE, TEAM_BOTS, USER_GAME_UID, CLAN_ID, AUTO_JOIN_CLAN
    print_colored("==========================================", Colors.CYAN)
    print_colored("        ARIYAN BR RANK GLORY BOT          ", Colors.GREEN)
    print_colored("==========================================", Colors.CYAN)
    loop = asyncio.get_running_loop()

    async def _ask(prompt: str) -> str:
        return (await loop.run_in_executor(None, input, prompt)).strip()

    print_info("Select Region:")
    print_info("  1) Bangladesh (BD)")
    print_info("  2) India (IND)")
    _reg_choice = (await _ask("Enter choice (1/2) [1]: ")).lower()
    if _reg_choice.startswith("2") or "ind" in _reg_choice:
        _region = "IND"
        print_success("[REGION] India (IND) selected")
    else:
        _region = "BD"
        print_success("[REGION] Bangladesh (BD) selected")

    _clan = await _ask("Enter Guild (Clan) UID (leave empty to skip): ")
    if _clan.isdigit():
        CLAN_ID, AUTO_JOIN_CLAN = _clan, True
        print_success(f"[CLAN] Guild {_clan} set - all bots will join")

    TEAM_SIZE = 4
    TEAM_BOTS = 4
    USER_GAME_UID = ""

    print_colored("------------------------------------------", Colors.CYAN)
    _gen = 0
    try:
        _gen = await auto_generate_accounts(4, region=_region)
    except Exception as _ge:
        print_error(f"[GEN] Failed: {_ge}")

    if _gen < 4:
        print_error(f"[GEN] Only {_gen}/4 accounts created. Need 4 accounts to start. Stopping.")
        return

    _all = load_accounts()
    _accs = _all[-_gen:] if len(_all) >= _gen else _all

    print_colored("------------------------------------------", Colors.CYAN)
    print_success(f"[BOOT] Starting {len(_accs)} {_region} Bot(s) -> 1 Full Squad")
    print_info(f"[GLORY] Counter resumed: {GLORY_COUNT}")
    print_colored("------------------------------------------", Colors.CYAN)

    for acc in _accs:
        if acc.get("uid") and acc.get("password"):
            u = str(acc["uid"])
            t = asyncio.create_task(
                account_loop_guest(u, acc["password"], region_override=_region, group_id="squad_1")
            )
            bot_state.account_workers[u] = t
        await asyncio.sleep(0.15)

    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, asyncio.CancelledError):
        print_warning("Shutting down...")
        for t in list(bot_state.account_workers.values()):
            t.cancel()
        await asyncio.gather(*bot_state.account_workers.values(), return_exceptions=True)
        print_success("Closed.")
if __name__ == bytes([_x ^ 83 for _x in [12, 12, 62, 50, 58, 61, 12, 12]]).decode('utf-8'):
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print_warning(bytes([_x ^ 83 for _x in [32, 39, 60, 35, 35, 54, 55]]).decode('utf-8'))