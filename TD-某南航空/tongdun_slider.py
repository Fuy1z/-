import base64
import hashlib
import json
import os
import random
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad



_FIXED_TRACK: List[Dict[str, Any]] = [
    {"type":1,"Action":"","op_x":1736,"op_y":0},{"type":1,"Action":"","op_x":1732,"op_y":4},
    {"type":1,"Action":"","op_x":1728,"op_y":9},{"type":1,"Action":"","op_x":1724,"op_y":13},
    {"type":1,"Action":"","op_x":1720,"op_y":17},{"type":1,"Action":"","op_x":1718,"op_y":20},
    {"type":1,"Action":"","op_x":1715,"op_y":22},{"type":1,"Action":"","op_x":1709,"op_y":28},
    {"type":1,"Action":"","op_x":1705,"op_y":32},{"type":1,"Action":"","op_x":1700,"op_y":36},
    {"type":1,"Action":"","op_x":1698,"op_y":39},{"type":1,"Action":"","op_x":1693,"op_y":44},
    {"type":1,"Action":"","op_x":1690,"op_y":46},{"type":1,"Action":"","op_x":1687,"op_y":49},
    {"type":1,"Action":"","op_x":1685,"op_y":52},{"type":1,"Action":"","op_x":1682,"op_y":54},
    {"type":1,"Action":"","op_x":1679,"op_y":57},{"type":1,"Action":"","op_x":1674,"op_y":62},
    {"type":1,"Action":"","op_x":1671,"op_y":65},{"type":1,"Action":"","op_x":1668,"op_y":67},
    {"type":1,"Action":"","op_x":1665,"op_y":70},{"type":1,"Action":"","op_x":1662,"op_y":73},
    {"type":1,"Action":"","op_x":1659,"op_y":75},{"type":1,"Action":"","op_x":1656,"op_y":78},
    {"type":1,"Action":"","op_x":1653,"op_y":81},{"type":1,"Action":"","op_x":1650,"op_y":84},
    {"type":1,"Action":"","op_x":1646,"op_y":87},{"type":1,"Action":"","op_x":1642,"op_y":91},
    {"type":1,"Action":"","op_x":1639,"op_y":94},{"type":1,"Action":"","op_x":1635,"op_y":97},
    {"type":1,"Action":"","op_x":1632,"op_y":101},{"type":1,"Action":"","op_x":1628,"op_y":104},
    {"type":1,"Action":"","op_x":1625,"op_y":107},{"type":1,"Action":"","op_x":1621,"op_y":111},
    {"type":1,"Action":"","op_x":1618,"op_y":114},{"type":1,"Action":"","op_x":1614,"op_y":118},
    {"type":1,"Action":"","op_x":1610,"op_y":122},{"type":1,"Action":"","op_x":1607,"op_y":125},
    {"type":1,"Action":"","op_x":1603,"op_y":129},{"type":1,"Action":"","op_x":1599,"op_y":133},
    {"type":1,"Action":"","op_x":1595,"op_y":137},{"type":1,"Action":"","op_x":1592,"op_y":140},
    {"type":1,"Action":"","op_x":1588,"op_y":144},{"type":1,"Action":"","op_x":1584,"op_y":148},
    {"type":1,"Action":"","op_x":1580,"op_y":152},{"type":1,"Action":"","op_x":1575,"op_y":156},
    {"type":1,"Action":"","op_x":1571,"op_y":160},{"type":1,"Action":"","op_x":1567,"op_y":164},
    {"type":1,"Action":"","op_x":1563,"op_y":168},{"type":1,"Action":"","op_x":1557,"op_y":173},
    {"type":1,"Action":"","op_x":1553,"op_y":177},{"type":1,"Action":"","op_x":1550,"op_y":179},
    {"type":1,"Action":"","op_x":1544,"op_y":185},{"type":1,"Action":"","op_x":1540,"op_y":189},
    {"type":1,"Action":"","op_x":1535,"op_y":192},{"type":1,"Action":"","op_x":1531,"op_y":196},
    {"type":1,"Action":"","op_x":1526,"op_y":200},{"type":1,"Action":"","op_x":1522,"op_y":204},
    {"type":1,"Action":"","op_x":1517,"op_y":208},{"type":1,"Action":"","op_x":1513,"op_y":212},
    {"type":1,"Action":"","op_x":1508,"op_y":215},{"type":1,"Action":"","op_x":1504,"op_y":219},
    {"type":1,"Action":"","op_x":1499,"op_y":223},{"type":1,"Action":"","op_x":1494,"op_y":226},
    {"type":1,"Action":"","op_x":1489,"op_y":230},{"type":1,"Action":"","op_x":1485,"op_y":234},
    {"type":1,"Action":"","op_x":1480,"op_y":237},{"type":1,"Action":"","op_x":1475,"op_y":241},
    {"type":1,"Action":"","op_x":1470,"op_y":245},{"type":1,"Action":"","op_x":1465,"op_y":248},
    {"type":1,"Action":"","op_x":1460,"op_y":252},{"type":1,"Action":"","op_x":1454,"op_y":257},
    {"type":1,"Action":"","op_x":1449,"op_y":260},{"type":1,"Action":"","op_x":1445,"op_y":263},
    {"type":1,"Action":"","op_x":1440,"op_y":266},{"type":1,"Action":"","op_x":1434,"op_y":271},
    {"type":1,"Action":"","op_x":1429,"op_y":274},{"type":1,"Action":"","op_x":1424,"op_y":277},
    {"type":1,"Action":"","op_x":1419,"op_y":281},{"type":1,"Action":"","op_x":1409,"op_y":287},
    {"type":1,"Action":"","op_x":1404,"op_y":291},{"type":1,"Action":"","op_x":1399,"op_y":294},
    {"type":1,"Action":"","op_x":1394,"op_y":297},{"type":1,"Action":"","op_x":1389,"op_y":300},
    {"type":1,"Action":"","op_x":1385,"op_y":304},{"type":1,"Action":"","op_x":1380,"op_y":307},
    {"type":1,"Action":"","op_x":1375,"op_y":310},{"type":1,"Action":"","op_x":1370,"op_y":313},
    {"type":1,"Action":"","op_x":1365,"op_y":316},{"type":1,"Action":"","op_x":1360,"op_y":319},
    {"type":1,"Action":"","op_x":1356,"op_y":322},{"type":1,"Action":"","op_x":1351,"op_y":325},
    {"type":1,"Action":"","op_x":1346,"op_y":328},{"type":1,"Action":"","op_x":1340,"op_y":332},
    {"type":1,"Action":"","op_x":1337,"op_y":334},{"type":1,"Action":"","op_x":1331,"op_y":337},
    {"type":1,"Action":"","op_x":1326,"op_y":340},{"type":1,"Action":"","op_x":1323,"op_y":342},
    {"type":1,"Action":"","op_x":1317,"op_y":345},{"type":1,"Action":"","op_x":1312,"op_y":348},
    {"type":1,"Action":"","op_x":1308,"op_y":350},{"type":1,"Action":"","op_x":1304,"op_y":353},
    {"type":1,"Action":"","op_x":1299,"op_y":355},{"type":1,"Action":"","op_x":1295,"op_y":358},
    {"type":1,"Action":"","op_x":1290,"op_y":360},{"type":1,"Action":"","op_x":1286,"op_y":362},
    {"type":1,"Action":"","op_x":1282,"op_y":365},{"type":1,"Action":"","op_x":1278,"op_y":367},
    {"type":1,"Action":"","op_x":1274,"op_y":369},{"type":1,"Action":"","op_x":1270,"op_y":371},
    {"type":1,"Action":"","op_x":1266,"op_y":373},{"type":1,"Action":"","op_x":1262,"op_y":375},
    {"type":1,"Action":"","op_x":1258,"op_y":377},{"type":1,"Action":"","op_x":1254,"op_y":379},
    {"type":1,"Action":"","op_x":1250,"op_y":381},{"type":1,"Action":"","op_x":1247,"op_y":383},
    {"type":1,"Action":"","op_x":1242,"op_y":385},{"type":1,"Action":"","op_x":1237,"op_y":387},
    {"type":1,"Action":"","op_x":1232,"op_y":389},{"type":1,"Action":"","op_x":1229,"op_y":391},
    {"type":1,"Action":"","op_x":1226,"op_y":392},{"type":1,"Action":"","op_x":1221,"op_y":394},
    {"type":1,"Action":"","op_x":1218,"op_y":396},{"type":1,"Action":"","op_x":1213,"op_y":398},
    {"type":1,"Action":"","op_x":1208,"op_y":400},{"type":1,"Action":"","op_x":1203,"op_y":403},
    {"type":1,"Action":"","op_x":1198,"op_y":405},{"type":1,"Action":"","op_x":1193,"op_y":407},
    {"type":1,"Action":"","op_x":1188,"op_y":409},{"type":1,"Action":"","op_x":1183,"op_y":412},
    {"type":1,"Action":"","op_x":1179,"op_y":414},{"type":1,"Action":"","op_x":1175,"op_y":415},
    {"type":1,"Action":"","op_x":1171,"op_y":417},{"type":1,"Action":"","op_x":1168,"op_y":419},
    {"type":1,"Action":"","op_x":1164,"op_y":421},{"type":1,"Action":"","op_x":1161,"op_y":422},
    {"type":1,"Action":"","op_x":1157,"op_y":424},{"type":1,"Action":"","op_x":1153,"op_y":426},
    {"type":1,"Action":"","op_x":1149,"op_y":428},{"type":1,"Action":"","op_x":1146,"op_y":429},
    {"type":1,"Action":"","op_x":1142,"op_y":431},{"type":1,"Action":"","op_x":1138,"op_y":433},
    {"type":1,"Action":"","op_x":1134,"op_y":435},{"type":1,"Action":"","op_x":1129,"op_y":437},
    {"type":1,"Action":"","op_x":1126,"op_y":438},{"type":1,"Action":"","op_x":1123,"op_y":439},
    {"type":1,"Action":"","op_x":1120,"op_y":441},{"type":1,"Action":"","op_x":1116,"op_y":442},
    {"type":1,"Action":"","op_x":1113,"op_y":444},{"type":1,"Action":"","op_x":1109,"op_y":445},
    {"type":1,"Action":"","op_x":1106,"op_y":446},{"type":1,"Action":"","op_x":1103,"op_y":448},
    {"type":1,"Action":"","op_x":1099,"op_y":449},{"type":1,"Action":"","op_x":1096,"op_y":450},
    {"type":1,"Action":"","op_x":1092,"op_y":451},{"type":1,"Action":"","op_x":1088,"op_y":453},
    {"type":1,"Action":"","op_x":1084,"op_y":454},{"type":1,"Action":"","op_x":1081,"op_y":455},
    {"type":1,"Action":"","op_x":1078,"op_y":456},{"type":1,"Action":"","op_x":1075,"op_y":457},
    {"type":1,"Action":"","op_x":1072,"op_y":458},{"type":1,"Action":"","op_x":1069,"op_y":459},
    {"type":1,"Action":"","op_x":1066,"op_y":460},{"type":1,"Action":"","op_x":1063,"op_y":461},
    {"type":1,"Action":"","op_x":1059,"op_y":461},{"type":1,"Action":"","op_x":1056,"op_y":462},
    {"type":1,"Action":"","op_x":1053,"op_y":463},{"type":1,"Action":"","op_x":1050,"op_y":464},
    {"type":1,"Action":"","op_x":1047,"op_y":465},{"type":1,"Action":"","op_x":1044,"op_y":466},
    {"type":1,"Action":"","op_x":1041,"op_y":467},{"type":1,"Action":"","op_x":1038,"op_y":468},
    {"type":1,"Action":"","op_x":1035,"op_y":469},{"type":1,"Action":"","op_x":1032,"op_y":470},
    {"type":1,"Action":"","op_x":1029,"op_y":471},{"type":1,"Action":"","op_x":1026,"op_y":472},
    {"type":1,"Action":"","op_x":1023,"op_y":473},{"type":1,"Action":"","op_x":1019,"op_y":475},
    {"type":1,"Action":"","op_x":1016,"op_y":477},{"type":1,"Action":"","op_x":1013,"op_y":478},
    {"type":1,"Action":"","op_x":1010,"op_y":480},{"type":1,"Action":"","op_x":1007,"op_y":481},
    {"type":1,"Action":"","op_x":1003,"op_y":483},{"type":1,"Action":"","op_x":1000,"op_y":485},
    {"type":1,"Action":"","op_x":997,"op_y":487},{"type":1,"Action":"","op_x":993,"op_y":490},
    {"type":1,"Action":"","op_x":990,"op_y":492},{"type":1,"Action":"","op_x":987,"op_y":495},
    {"type":1,"Action":"","op_x":984,"op_y":496},{"type":1,"Action":"","op_x":981,"op_y":499},
    {"type":1,"Action":"","op_x":978,"op_y":502},{"type":1,"Action":"","op_x":975,"op_y":503},
    {"type":1,"Action":"","op_x":971,"op_y":506},{"type":1,"Action":"","op_x":968,"op_y":509},
    {"type":1,"Action":"","op_x":965,"op_y":511},{"type":1,"Action":"","op_x":962,"op_y":513},
    {"type":1,"Action":"","op_x":958,"op_y":516},{"type":1,"Action":"","op_x":955,"op_y":518},
    {"type":1,"Action":"","op_x":952,"op_y":520},{"type":1,"Action":"","op_x":949,"op_y":522},
    {"type":1,"Action":"","op_x":946,"op_y":524},{"type":1,"Action":"","op_x":943,"op_y":526},
    {"type":1,"Action":"","op_x":939,"op_y":528},{"type":1,"Action":"","op_x":936,"op_y":530},
    {"type":1,"Action":"","op_x":933,"op_y":532},{"type":1,"Action":"","op_x":930,"op_y":533},
    {"type":1,"Action":"","op_x":927,"op_y":535},{"type":1,"Action":"","op_x":924,"op_y":537},
    {"type":1,"Action":"","op_x":921,"op_y":538},{"type":1,"Action":"","op_x":918,"op_y":540},
    {"type":1,"Action":"","op_x":914,"op_y":542},{"type":1,"Action":"","op_x":910,"op_y":545},
    {"type":1,"Action":"","op_x":907,"op_y":547},{"type":1,"Action":"","op_x":904,"op_y":548},
    {"type":1,"Action":"","op_x":901,"op_y":550},{"type":1,"Action":"","op_x":898,"op_y":552},
    {"type":1,"Action":"","op_x":894,"op_y":553},{"type":1,"Action":"","op_x":891,"op_y":555},
    {"type":1,"Action":"","op_x":888,"op_y":557},{"type":1,"Action":"","op_x":885,"op_y":558},
    {"type":1,"Action":"","op_x":882,"op_y":559},{"type":1,"Action":"","op_x":879,"op_y":560},
    {"type":1,"Action":"","op_x":876,"op_y":561},{"type":1,"Action":"","op_x":873,"op_y":563},
    {"type":1,"Action":"","op_x":870,"op_y":564},{"type":1,"Action":"","op_x":867,"op_y":565},
    {"type":1,"Action":"","op_x":864,"op_y":566},{"type":1,"Action":"","op_x":861,"op_y":568},
    {"type":1,"Action":"","op_x":858,"op_y":569},{"type":1,"Action":"","op_x":855,"op_y":570},
    {"type":1,"Action":"","op_x":852,"op_y":572},{"type":1,"Action":"","op_x":849,"op_y":573},
    {"type":1,"Action":"","op_x":846,"op_y":575},{"type":1,"Action":"","op_x":843,"op_y":576},
    {"type":1,"Action":"","op_x":842,"op_y":576},{"type":1,"Action":"","op_x":841,"op_y":575},
    {"type":1,"Action":"","op_x":840,"op_y":575},{"type":1,"Action":"","op_x":839,"op_y":574},
    {"type":1,"Action":"","op_x":838,"op_y":574},{"type":1,"Action":"","op_x":836,"op_y":573},
    {"type":1,"Action":"","op_x":833,"op_y":573},{"type":1,"Action":"","op_x":830,"op_y":573},
    {"type":1,"Action":"","op_x":827,"op_y":573},{"type":1,"Action":"","op_x":824,"op_y":572},
    {"type":1,"Action":"","op_x":821,"op_y":572},{"type":1,"Action":"","op_x":818,"op_y":572},
    {"type":1,"Action":"","op_x":815,"op_y":572},{"type":1,"Action":"","op_x":812,"op_y":571},
    {"type":1,"Action":"","op_x":809,"op_y":571},{"type":1,"Action":"","op_x":810,"op_y":571},
    {"type":1,"Action":12,"op_x":811,"op_y":570},{"type":2,"Action":"","op_x":812,"op_y":570},
    {"type":1,"Action":"","op_x":813,"op_y":570},{"type":1,"Action":"","op_x":815,"op_y":570},
    {"type":1,"Action":"","op_x":818,"op_y":570},{"type":1,"Action":"","op_x":821,"op_y":570},
    {"type":1,"Action":"","op_x":824,"op_y":570},{"type":1,"Action":"","op_x":827,"op_y":570},
    {"type":1,"Action":"","op_x":830,"op_y":570},{"type":1,"Action":"","op_x":833,"op_y":570},
    {"type":1,"Action":"","op_x":836,"op_y":569},{"type":1,"Action":"","op_x":839,"op_y":569},
    {"type":1,"Action":"","op_x":842,"op_y":569},{"type":1,"Action":"","op_x":845,"op_y":569},
    {"type":1,"Action":"","op_x":848,"op_y":568},{"type":1,"Action":"","op_x":852,"op_y":568},
    {"type":1,"Action":"","op_x":855,"op_y":567},{"type":1,"Action":"","op_x":858,"op_y":567},
    {"type":1,"Action":"","op_x":861,"op_y":567},{"type":1,"Action":"","op_x":865,"op_y":567},
    {"type":1,"Action":"","op_x":869,"op_y":567},{"type":1,"Action":"","op_x":872,"op_y":566},
    {"type":1,"Action":"","op_x":875,"op_y":566},{"type":1,"Action":"","op_x":878,"op_y":566},
    {"type":1,"Action":"","op_x":881,"op_y":566},{"type":1,"Action":"","op_x":884,"op_y":566},
    {"type":1,"Action":"","op_x":887,"op_y":566},{"type":1,"Action":"","op_x":890,"op_y":566},
    {"type":1,"Action":"","op_x":893,"op_y":566},{"type":1,"Action":"","op_x":896,"op_y":566},
    {"type":1,"Action":"","op_x":899,"op_y":565},{"type":1,"Action":"","op_x":901,"op_y":565},
    {"type":3,"Action":13,"op_x":901,"op_y":565},{"type":1,"Action":"","op_x":901,"op_y":565},
    {"type":1,"Action":"","op_x":902,"op_y":565},{"type":1,"Action":"","op_x":905,"op_y":567},
    {"type":1,"Action":"","op_x":908,"op_y":569},{"type":1,"Action":"","op_x":911,"op_y":570},
    {"type":1,"Action":"","op_x":914,"op_y":572},{"type":1,"Action":"","op_x":917,"op_y":573},
    {"type":1,"Action":"","op_x":920,"op_y":575},{"type":1,"Action":"","op_x":923,"op_y":577},
    {"type":1,"Action":"","op_x":926,"op_y":578},{"type":1,"Action":"","op_x":929,"op_y":579},
    {"type":1,"Action":"","op_x":932,"op_y":581},{"type":1,"Action":"","op_x":935,"op_y":582},
    {"type":1,"Action":"","op_x":938,"op_y":583},{"type":1,"Action":"","op_x":941,"op_y":585},
    {"type":1,"Action":"","op_x":944,"op_y":586},{"type":1,"Action":"","op_x":947,"op_y":587},
    {"type":1,"Action":"","op_x":951,"op_y":589},{"type":1,"Action":"","op_x":954,"op_y":590},
    {"type":1,"Action":"","op_x":957,"op_y":591},{"type":1,"Action":"","op_x":960,"op_y":592},
    {"type":1,"Action":"","op_x":964,"op_y":594},{"type":1,"Action":"","op_x":968,"op_y":595},
    {"type":1,"Action":"","op_x":971,"op_y":597},{"type":1,"Action":"","op_x":974,"op_y":598},
    {"type":1,"Action":"","op_x":977,"op_y":599},{"type":1,"Action":"","op_x":980,"op_y":600},
    {"type":1,"Action":"","op_x":983,"op_y":601},{"type":1,"Action":"","op_x":987,"op_y":602},
    {"type":1,"Action":"","op_x":990,"op_y":604},{"type":1,"Action":"","op_x":993,"op_y":605},
    {"type":1,"Action":"","op_x":996,"op_y":606},{"type":1,"Action":"","op_x":999,"op_y":607},
    {"type":1,"Action":"","op_x":1003,"op_y":608},{"type":1,"Action":"","op_x":1006,"op_y":609},
    {"type":1,"Action":"","op_x":1009,"op_y":610},{"type":1,"Action":"","op_x":1012,"op_y":611},
    {"type":1,"Action":"","op_x":1015,"op_y":612},{"type":1,"Action":"","op_x":1018,"op_y":613},
    {"type":1,"Action":"","op_x":1021,"op_y":615},{"type":1,"Action":"","op_x":1024,"op_y":615},
    {"type":1,"Action":"","op_x":1027,"op_y":616},{"type":1,"Action":"","op_x":1030,"op_y":617},
    {"type":1,"Action":"","op_x":1033,"op_y":618},{"type":1,"Action":"","op_x":1036,"op_y":619},
    {"type":1,"Action":"","op_x":1039,"op_y":621},{"type":1,"Action":"","op_x":1042,"op_y":622},
    {"type":1,"Action":"","op_x":1045,"op_y":623},{"type":1,"Action":"","op_x":1048,"op_y":624},
    {"type":1,"Action":"","op_x":1051,"op_y":625},
]


class TongdunSlider:

    # --- 文件存储路径 ---
    SAVE_DIR: Optional[str] = None                          # 图片保存目录，None = 当前模块所在目录
    BG_FILENAME: str = "背景图.jpeg"                         # 下载的背景图文件名
    FG_FILENAME: str = "滑块.png"                            # 下载的滑块图文件名
    RESTORED_FILENAME: str = "captcha_restored.png"          # 还原后的验证码图文件名

    # --- 缺口识别参数 ---
    GAP_OFFSET_X: int = -20                 # 水平偏移修正 (正数右移 / 负数左移)
    GAP_SCALE: float = 1.0                  # 缩放系数

    # ================================================================
    #  内部常量 (一般不需要改)
    # ================================================================
    _STD_B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
    _CUS_B64 = "abcdefghijklmnoqprstuvwxyzABCDEFGHJIKLMNOPQRSTUVWXYZ0123456789~/="
    _RAN_CHARS = "abcdefghijklmnoqprstuvwxyzABCDEFGHJIKLMNOPQRSTUVWXYZ0123456789"
    _AES_IV = "Mnz14C2tXod8AUJ5"
    _SECRET = "b37uCyfyme4S7TF/MVDRqSRxP4CB2BjsnDxr4bSxz0vSL/~hXNGID9Tr7vzaBm~F"
    _APP_KEY = "hainanair"
    _APP_NAME = "hnair_web"
    _DEVICE_ID = "161133"
    _PLATFORM = "web"
    _REFERER_URL = "https://new.hnair.com/hainanair/ibe/common/login.do"
    _API_URL = "https://sphinx.tongdun.net/sphinx/validatecode/v1"
    _BG_BASE_URL = "https://static.trustdecision.com"

    def __init__(self):
        """初始化 — 文件路径从上方类变量读取，修改直接改类变量即可"""
        # ---- 路径配置 ----
        if self.SAVE_DIR:
            save_dir = self.SAVE_DIR
        else:
            try:
                save_dir = os.path.dirname(os.path.abspath(__file__))
            except NameError:
                save_dir = os.getcwd()
        self._save_dir = Path(save_dir)
        self._save_dir.mkdir(parents=True, exist_ok=True)

        self._bg_path = self._save_dir / self.BG_FILENAME
        self._fg_path = self._save_dir / self.FG_FILENAME
        self._restored_path = self._save_dir / self.RESTORED_FILENAME

        # ---- 状态变量 (替代原来的 _pageLoadTime.txt) ----
        self._page_load_time: Optional[int] = None
        self._validate_code_obj: Optional[Dict[str, Any]] = None
        self._init_response: Optional[Dict[str, Any]] = None
        self._init_params: Optional[Dict[str, Any]] = None
        self._verify_params: Optional[Dict[str, Any]] = None

        # ---- 请求头 ----
        self.headers = {
            "Accept": "application/json, text/javascript, */*; q=0.01",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "Origin": "https://new.hnair.com",
            "Pragma": "no-cache",
            "Referer": "https://new.hnair.com/",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "cross-site",
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0"
            ),
            "sec-ch-ua": '"Not;A=Brand";v="8", "Chromium";v="150", "Microsoft Edge";v="150"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
        }

        # ---- 自定义 base64 映射表 ----
        self._b64_trans = str.maketrans(self._STD_B64, self._CUS_B64)

    # ================================================================
    #  基础工具方法
    # ================================================================

    @staticmethod
    def _rand(min_val: int, max_val: int) -> int:
        return random.randint(min_val, max_val)

    @staticmethod
    def _to_base36(n) -> str:


        if isinstance(n, str):
            n = int(n) if n else 0
        return _to_base36_str(int(round(n)))

    @staticmethod
    def _md5(text: str) -> str:
        """对应 CryptoJS.MD5"""
        return hashlib.md5(text.encode("utf-8")).hexdigest()

    def _random_str(self, length: int) -> str:
        """对应 JS 的 Ran(n)"""
        chars = self._RAN_CHARS
        return "".join(chars[random.randint(0, len(chars) - 1)] for _ in range(length))

    def _aes_encrypt(self, plaintext: str, key_str: str) -> str:
        """
        :param plaintext: 明文
        :param key_str: 16 字节密钥字符串 (Latin1 编码)
        :return: 自定义 base64 密文
        """
        key_bytes = key_str.encode("latin-1")
        iv_bytes = self._AES_IV.encode("latin-1")

        cipher = AES.new(key_bytes, AES.MODE_CBC, iv_bytes)
        padded = pad(plaintext.encode("utf-8"), AES.block_size)
        encrypted = cipher.encrypt(padded)

        # 标准 base64 → 自定义 base64
        std_b64 = base64.b64encode(encrypted).decode("ascii")
        return std_b64.translate(self._b64_trans)

    # ================================================================
    #  Token & Key 生成
    # ================================================================

    def _make_token(self) -> str:
        """生成 token: 'hainanair-{timestamp}-{random_hex}'"""
        ts = int(time.time() * 1000)
        rand_hex = hex(random.randint(0, 0xFFFFFFFFFFFF))[2:]
        return f"{self._APP_KEY}-{ts}-{rand_hex}"

    def _derive_aes_key(self, token: str) -> str:
        """从 token 派生 AES 密钥: 'rsp67ou9' + token 特定 8 位"""
        # token = "hainanair-{ts}-{hex}" → split('-') → parts[-2] + '-' + parts[-1]
        parts = token.split("-")
        q = parts[-2] + "-" + parts[-1]    # "{ts}-{hex}"
        return "rsp67ou9" + q[10:18]        # 16 字节

    def _build_qoqq0o(self) -> str:
        """构建 QoQQ0O: '161133^^|^^|^^{timestamp}'"""
        return f"{self._DEVICE_ID}^^|^^|^^{int(time.time() * 1000)}"


    def _move_path(
        self, from_x: int, from_y: int, to_x: int, to_y: int, start_time: int
    ) -> Tuple[List[Dict[str, Any]], int, int, int]:
        """生成两点之间的移动轨迹点"""
        points: List[Dict[str, Any]] = []
        dx = to_x - from_x
        dy = to_y - from_y
        dist = (dx * dx + dy * dy) ** 0.5
        n = max(round(dist / 2.5), 10)

        x, y, t = from_x, from_y, start_time

        for i in range(n):
            p = i / n
            t += self._rand(2, 6) if p < 0.7 else self._rand(5, 12)

            if p < 0.15:
                speed = 1 + p / 0.15
            elif p < 0.75:
                speed = 2
            else:
                speed = 2 - 1.5 * (p - 0.75) / 0.25

            remain_x = from_x + dx * p - x
            remain_y = from_y + dy * p - y
            sx = round(remain_x * min(speed * 1.2, 1.5))
            sy = round(remain_y * min(speed * 1.1, 1.5))

            if abs(sx) >= 2 and random.random() < 0.3:
                sx += 1 if random.random() < 0.5 else -1
            if abs(sy) >= 2 and random.random() < 0.2:
                sy += 1 if random.random() < 0.5 else -1
            if dx > 0:
                sx = min(sx, to_x - x)
            else:
                sx = max(sx, to_x - x)
            if dy > 0:
                sy = min(sy, to_y - y)
            else:
                sy = max(sy, to_y - y)

            x += sx
            y += sy
            points.append({"type": 1, "time": t, "Action": "", "op_x": x, "op_y": y})

        # 精确到达终点
        last = points[-1]
        if last["op_x"] != to_x or last["op_y"] != to_y:
            t += self._rand(2, 3)
            points.append({"type": 1, "time": t, "Action": "", "op_x": to_x, "op_y": to_y})

        return points, t, x, y

    def _gen_trajectory(self, base_time: int) -> List[Dict[str, Any]]:
        start_x, start_y = 1307, 528
        input_x, input_y = 1103, 536
        account_x, account_y = 1100, 480
        sms_x, sms_y = 1102, 535

        traj: List[Dict[str, Any]] = []
        cx, cy, ct = start_x, start_y, base_time

        # 第1步: 移到输入框, Action=12
        pts, ct, cx, cy = self._move_path(cx, cy, input_x, input_y, ct)
        pts[-1]["Action"] = 12
        traj.extend(pts)

        # 等待弹框
        ct += self._rand(200, 500)

        # 第2步: 移到已存账号, Action=13
        ax = account_x + (self._rand(-3, 3) if random.random() < 0.3 else 0)
        ay = account_y + (self._rand(-2, 2) if random.random() < 0.3 else 0)
        pts, ct, cx, cy = self._move_path(cx, cy, ax, ay, ct)
        pts[-1]["Action"] = 13
        traj.extend(pts)

        ct += self._rand(300, 800)

        # 第3步: 移到验证码按钮, Action=12 → type2 → type3 Action=10
        pts, ct, cx, cy = self._move_path(cx, cy, sms_x, sms_y, ct)
        pts[-1]["Action"] = 12
        traj.extend(pts)

        ct += self._rand(40, 80)
        md_x = cx + (-1 if random.random() < 0.5 else 0)
        md_y = cy + (-1 if random.random() < 0.5 else 0)
        traj.append({"type": 2, "time": ct, "Action": "", "op_x": md_x, "op_y": md_y})

        ct += self._rand(10, 20)
        traj.append({"type": 1, "time": ct, "Action": "", "op_x": md_x, "op_y": md_y})

        ct += self._rand(50, 100)
        traj.append({"type": 3, "time": ct, "Action": 10, "op_x": md_x, "op_y": md_y})

        # 弹框事件 (type 6/7)
        dialog_x = input_x + self._rand(-5, 0)
        dialog_y = input_y - self._rand(40, 60)

        ct += self._rand(100, 200)
        traj.append({"type": 6, "time": ct, "dialog_type": "", "op_x": dialog_x, "op_y": dialog_y, "Action": ""})

        ct += self._rand(50, 150)
        traj.append({"type": 7, "time": ct, "dialog_type": "", "op_x": dialog_x, "op_y": dialog_y})

        return traj

    def _encode_traj(
        self, traj: List[Dict[str, Any]], base_time: int, max_main: int = 400, max_dialog: int = 50
    ) -> Tuple[str, str]:
        """双路编码 — 主轨迹 + 弹框事件"""
        main_parts: List[str] = []
        dialog_parts: List[str] = []
        main_count = 0
        dialog_count = 0

        for p in reversed(traj):
            ptype = p["type"]
            if ptype in (6, 7):
                if dialog_count < max_dialog:
                    s = f"{self._to_base36(p['time'] - base_time)},{self._to_base36(ptype)}"
                    if "dialog_type" in p:
                        s += f",{self._to_base36(p['dialog_type'])}"
                    dialog_parts.insert(0, s + "|")
                    dialog_count += 1
            else:
                if main_count < max_main:
                    s = (
                        f"{self._to_base36(p['time'] - base_time)},"
                        f"{self._to_base36(ptype)},"
                        f"{self._to_base36(p['op_x'])},"
                        f"{self._to_base36(p['op_y'])}"
                    )
                    action = p.get("Action")
                    if action:
                        s += f",{self._to_base36(action)}"
                    main_parts.insert(0, s + "|")
                    main_count += 1

        return "".join(main_parts), "".join(dialog_parts)

    def _build_final(self, base_time: int, main_encoded: str, dialog_encoded: str) -> str:
        """最终拼接: '0,0,0,0,0,0,0,0,' + to36(baseTime) + '%' + main + '%' + dialog"""
        return f"0,0,0,0,0,0,0,0,{self._to_base36(base_time)}%{main_encoded}%{dialog_encoded}"



    def _gen_slider_track(self, gap_x: int, slide_y: int = 0) -> Tuple[str, int]:
        """对应 JS getFinal — 生成滑块 mouseInfo 和 usedTime

        :param gap_x: 滑动距离
        :param slide_y: Y 轴偏移 (通常为 0)
        :return: (final, usedTime)
        """
        base_time = self._page_load_time
        if base_time is None:
            raise RuntimeError("pageLoadTime 未初始化，请先调用 get_validate_code()")

        gap_y = 569
        top_left = {"top": 559, "left": 788.5}
        center = {"top": 349, "left": 788.5}

        # 时间偏移 (模拟页面加载后 5~15 秒开始滑动)
        t = base_time + self._rand(5000, 15000)
        track: List[Dict[str, Any]] = []
        for i, p in enumerate(_FIXED_TRACK):
            if i > 0:
                t += self._rand(2, 6)
            track.append({
                "type": p["type"],
                "time": t,
                "Action": p.get("Action", ""),
                "op_x": p["op_x"],
                "op_y": p["op_y"],
            })

        # 前缀编码
        prefix = (
            f"{self._to_base36(top_left['left'])},"
            f"{self._to_base36(top_left['top'])},"
            f"{self._to_base36(top_left['left'] + 42)},"
            f"{self._to_base36(top_left['top'] + 40)},"
            f"{self._to_base36(gap_x)},"
            f"{self._to_base36(gap_y)},"
            f"{self._to_base36(center['left'])},"
            f"{self._to_base36(center['top'] + slide_y)},"
            f"1,0,"
            f"{self._to_base36(base_time)}"
        )

        # 轨迹编码
        encoded_parts: List[str] = []
        for p in track:
            dt = p["time"] - base_time
            s = f"{self._to_base36(dt)},{self._to_base36(p['type'])},{self._to_base36(p['op_x'])},{self._to_base36(p['op_y'])}"
            if p["Action"]:
                s += f",{self._to_base36(p['Action'])}"
            encoded_parts.append(s)

        encoded = "|".join(encoded_parts) + "|"

        # 长度裁剪
        head = prefix + "%"
        if len(encoded) > 10200 - len(head):
            cut = len(encoded) - (10200 - len(head))
            # 从前面裁剪
            trimmed = encoded[cut:]
            # 跳过第一个不完整的段
            idx = trimmed.find("|")
            if idx != -1:
                trimmed = trimmed[idx + 1:]
            encoded = trimmed

        final = head + encoded
        used_time = track[-1]["time"] - base_time
        return final, used_time

    # ================================================================
    #  p1~p9 参数组装
    # ================================================================

    def _build_p1(self, token: str) -> str:
        """QO00Qo: secret^^token^^appKey^^appName"""
        return f"{self._SECRET}^^{token}^^{self._APP_KEY}^^{self._APP_NAME}"

    def _build_params_init(self) -> Dict[str, Any]:
        """组装初始化请求的 p1~p9 (对应 lnitialisation.js)"""
        now = int(time.time() * 1000)

        # pageLoadTime: 当前时间减去 8~23 秒随机
        self._page_load_time = now - (8000 + random.randint(0, 15000))

        # 生成轨迹
        traj = self._gen_trajectory(self._page_load_time)
        main, dialog = self._encode_traj(traj, self._page_load_time)
        final = self._build_final(self._page_load_time, main, dialog)

        # token
        token = self._make_token()
        key = self._derive_aes_key(token)

        # p1
        p1 = self._build_p1(token)

        # p2
        p2 = "|^^1^^1^^1"

        # p3 原料
        qoqq0o = self._build_qoqq0o()  # QoQQ0O
        o00oq0 = self._md5(p1 + "^^" + p2) + "^^|^^|^^|" + self._md5(qoqq0o)
        p3 = self._aes_encrypt(o00oq0, key)

        # p4 — JS: (undefined || '|') + '^^' + (final || '|') + '^^' + (0 || '|')
        # 0 || '|' = '|' in JS!
        oqooqq = f"|^^{final}^^|"
        p4 = self._aes_encrypt(oqooqq, key)

        # p5
        p5 = self._PLATFORM

        # p6
        p8 = self._random_str(8)  # OQoQOQ
        oo0oQo_val = self._aes_encrypt(p8 + self._REFERER_URL, key)  # oO0oQo
        p6 = oo0oQo_val

        # p7 = MD5(p6) + MD5(qoqq0o) + Ran(32)
        p7_prefix = self._md5(oo0oQo_val) + self._md5(qoqq0o)
        p7 = p7_prefix + self._random_str(32)

        # p8
        # (已在上方生成)

        # p9
        p9 = self._aes_encrypt(qoqq0o, key)

        return {
            "p1": p1,
            "p2": p2,
            "p3": p3,
            "p4": p4,
            "p5": p5,
            "p6": p6,
            "p7": p7,
            "p8": p8,
            "p9": p9,
            "mode": "1",
        }

    def _build_params_verify(self, gap_x: int, slide_y: int = 0) -> Dict[str, Any]:
        if self._validate_code_obj is None:
            raise RuntimeError("validateCodeObj 未初始化，请先调用 get_validate_code()")

        now = int(time.time() * 1000)

        # 生成滑块轨迹
        final, used_time = self._gen_slider_track(gap_x, slide_y)

        # 构建 final_obj
        user_answer = f"{gap_x}|10|{now}"
        final_obj = {
            "requestType": 3,
            "validateCodeObj": json.dumps(self._validate_code_obj),
            "userAnswer": user_answer,
            "mouseInfo": final,
            "usedTime": used_time,
            "blackBox": "",
        }

        # token
        token = self._make_token()
        key = self._derive_aes_key(token)

        # p1
        p1 = self._build_p1(token)

        # p2
        p2 = "|^^3^^1^^1"

        # p3 原料
        qoqq0o = self._build_qoqq0o()
        o00oq0 = (
            self._md5(p1 + "^^" + p2)
            + "^^" + (final_obj["validateCodeObj"] or "|")
            + "^^" + (final_obj["userAnswer"] or "|")
            + "^^" + (final_obj.get("validateToken") or "|")
            + self._md5(qoqq0o)
        )
        p3 = self._aes_encrypt(o00oq0, key)

        # p4
        oqooqq = f"|^^{final_obj['mouseInfo']}^^{final_obj['usedTime']}"
        p4 = self._aes_encrypt(oqooqq, key)

        # p5
        p5 = self._PLATFORM

        # p6
        p8 = self._random_str(8)
        oo0oQo_val = self._aes_encrypt(p8 + self._REFERER_URL, key)
        p6 = oo0oQo_val

        # p7
        p7_prefix = self._md5(oo0oQo_val) + self._md5(qoqq0o)
        p7 = p7_prefix + self._random_str(32)

        # p9
        p9 = self._aes_encrypt(qoqq0o, key)

        return {
            "p1": p1,
            "p2": p2,
            "p3": p3,
            "p4": p4,
            "p5": p5,
            "p6": p6,
            "p7": p7,
            "p8": p8,
            "p9": p9,
            "mode": "1",
        }

    # ================================================================
    #  HTTP 请求
    # ================================================================

    def _post(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """发送 POST 请求到同盾 API"""
        # params dict → URL query string (p1 & p2) + form body (p3~p9, mode)
        query = {
            "p1": params["p1"],
            "p2": params["p2"],
        }
        body = {
            "p3": params["p3"],
            "p4": params["p4"],
            "p5": params["p5"],
            "p6": params["p6"],
            "p7": params["p7"],
            "p8": params["p8"],
            "p9": params["p9"],
            "mode": params["mode"],
        }
        resp = requests.post(
            self._API_URL,
            headers=self.headers,
            params=query,
            data=body,
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()

    # ================================================================
    #  公开接口
    # ================================================================

    def get_validate_code(self) -> Dict[str, Any]:
        """第一步: 请求同盾初始化接口，获取验证码图片信息

        :return: API 响应的 JSON
        """
        self._init_params = self._build_params_init()
        self._init_response = self._post(self._init_params)

        # 提取 validateCodeObj 供后续验证使用
        self._validate_code_obj = self._init_response.get("validateCodeObj", {})

        # 下载背景图和滑块图
        self._download_images()

        return self._init_response

    def _download_images(self) -> None:
        """从初始化响应中下载背景图和滑块图"""
        obj = self._validate_code_obj
        if not obj:
            raise RuntimeError("validateCodeObj 为空，无法下载图片")

        bg_url = self._BG_BASE_URL + obj["slideBgi"]
        fg_url = self._BG_BASE_URL + obj["slideImage"]

        # 背景图
        r = requests.get(bg_url, timeout=30)
        r.raise_for_status()
        self._bg_path.write_bytes(r.content)
        print(f"[TongdunSlider] 背景图已保存: {self._bg_path}")

        # 滑块图
        r = requests.get(fg_url, timeout=30)
        r.raise_for_status()
        self._fg_path.write_bytes(r.content)
        print(f"[TongdunSlider] 滑块图已保存: {self._fg_path}")

    def restore_captcha(self) -> str:
        """第二步: 还原被打乱的验证码背景图

        :return: 还原后图片的路径
        """
        if self._validate_code_obj is None:
            raise RuntimeError("请先调用 get_validate_code()")

        sequence = self._validate_code_obj["bgImageSplitSequence"]
        _restore_image(str(self._bg_path), sequence, str(self._restored_path))
        print(f"[TongdunSlider] 还原图已保存: {self._restored_path}")
        return str(self._restored_path)

    def identify_gap(self, offset_x: Optional[int] = None, scale: Optional[float] = None) -> int:
        """第三步: 识别滑块缺口位置 (使用 ddddocr)

        :param offset_x: 水平偏移修正，默认取类变量 GAP_OFFSET_X
        :param scale: 缩放系数，默认取类变量 GAP_SCALE
        :return: 滑动距离 (px)
        """
        restored = str(self._restored_path)
        fg = str(self._fg_path)

        if not os.path.exists(restored):
            raise RuntimeError(f"还原图不存在: {restored}，请先调用 restore_captcha()")
        if not os.path.exists(fg):
            raise RuntimeError(f"滑块图不存在: {fg}，请先调用 get_validate_code()")

        if offset_x is None:
            offset_x = self.GAP_OFFSET_X
        if scale is None:
            scale = self.GAP_SCALE

        gap_x = _identify_gap_ddddocr(restored, fg, offset_x=offset_x, scale=scale)
        print(f"[TongdunSlider] 识别缺口距离: {gap_x} px")
        return gap_x

    def verify(self, gap_x: int, slide_y: int = 0) -> Dict[str, Any]:
        """第四步: 发送验证请求

        :param gap_x: 滑动距离 (来自 identify_gap)
        :param slide_y: Y 轴偏移 (通常为 0，可从 initObj.slideY 获取)
        :return: 验证结果 JSON
        """
        # 尝试从 initObj 获取 slideY
        obj = self._validate_code_obj or {}
        if slide_y == 0:
            slide_y = obj.get("slideY", 0)

        self._verify_params = self._build_params_verify(gap_x, slide_y)
        result = self._post(self._verify_params)
        return result

    def run_full(self) -> Dict[str, Any]:
        """一键执行完整流程: 初始化 → 还原图片 → 识别缺口 → 验证

        :return: 验证结果 JSON
        """
        # 1. 初始化
        print("[TongdunSlider] === 第一步: 获取验证码 ===")
        resp = self.get_validate_code()
        print(f"[TongdunSlider] 初始化状态: {resp.get('statusCode')}")

        # 2. 还原图片
        print("[TongdunSlider] === 第二步: 还原图片 ===")
        self.restore_captcha()

        # 3. 识别缺口
        print("[TongdunSlider] === 第三步: 识别缺口 ===")
        gap_x = self.identify_gap()

        # 4. 验证
        print(f"[TongdunSlider] === 第四步: 验证 (距离={gap_x}) ===")
        result = self.verify(gap_x)
        print(f"[TongdunSlider] 验证结果: {json.dumps(result, ensure_ascii=False)[:500]}")
        return result

    # ============ 属性访问 ============

    @property
    def page_load_time(self) -> Optional[int]:
        return self._page_load_time

    @property
    def validate_code_obj(self) -> Optional[Dict[str, Any]]:
        """初始化响应中的 validateCodeObj"""
        return self._validate_code_obj


# ================================================================
#  辅助函数
# ================================================================

def _to_base36_str(n: int) -> str:

    if n < 0:
        return "-" + _to_base36_str(-n)
    if n == 0:
        return "0"
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    result = ""
    while n > 0:
        result = digits[n % 36] + result
        n //= 36
    return result


def _restore_image(image_path: str, sequence: str, output_path: str) -> None:
    """还原打乱的验证码图片 (对应 Resotre_picture.py)

    :param image_path: 原始打乱的背景图路径
    :param sequence: bgImageSplitSequence (16 进制字符串)
    :param output_path: 还原后的保存路径
    """
    from PIL import Image

    width, height = 320, 180
    cols = 8
    half_h = height // 2
    col_w = width // cols

    img = Image.open(image_path).convert("RGBA")
    img = img.resize((width, height), Image.LANCZOS) # type: ignore

    # 切割上下半区
    top_blocks = []
    bottom_blocks = []
    for i in range(cols):
        top_blocks.append(img.crop((i * col_w, 0, (i + 1) * col_w, half_h)))
        bottom_blocks.append(img.crop((i * col_w, half_h, (i + 1) * col_w, height)))

    # 按 sequence 重新排列
    new_img = Image.new("RGBA", (width, height))
    for i, ch in enumerate(sequence):
        v = int(ch, 16)
        src = top_blocks[i] if i < cols else bottom_blocks[i - cols]
        if v < cols:
            new_img.paste(src, (v * col_w, 0))
        else:
            new_img.paste(src, ((v - cols) * col_w, half_h))

    # 边界平滑
    pixels = new_img.load()
    _smooth_boundary(pixels, width, height, cols)

    new_img.save(output_path)


def _smooth_boundary(pixels: Any, width: int, height: int, cols: int) -> None:
    """边界像素融合"""
    def _pixel_diff(p1: Tuple, p2: Tuple) -> int:
        return sum(abs(a - b) for a, b in zip(p1, p2))

    def _should_replace(p1: Tuple, p2: Tuple) -> bool:
        return 20 <= _pixel_diff(p1, p2) <= 65

    col_w = width // cols
    half_h = height // 2

    # 垂直边界
    for x in range(col_w, width, col_w):
        for y in range(height):
            p_left = pixels[x - 1, y]
            p_left2 = pixels[x - 2, y]
            if _should_replace(p_left, p_left2):
                pixels[x - 1, y] = p_left2
            if x < width:
                p_right = pixels[x, y]
                p_right2 = pixels[x + 1, y] if x + 1 < width else p_right
                if _should_replace(p_right, p_right2):
                    pixels[x, y] = p_right2

    # 水平边界
    for y in (half_h,):
        for x in range(width):
            if y - 2 >= 0:
                p_up2 = pixels[x, y - 2]
                p_up3 = pixels[x, y - 3] if y - 3 >= 0 else p_up2
                if _should_replace(p_up2, p_up3):
                    pixels[x, y - 2] = p_up3
            p_down = pixels[x, y]
            p_down2 = pixels[x, y + 1] if y + 1 < height else p_down
            if _should_replace(p_down, p_down2):
                pixels[x, y] = p_down2


def _identify_gap_ddddocr(
    bg_path: str, fg_path: str, offset_x: int = -20, scale: float = 1.0
) -> int:
    """使用 ddddocr 识别滑块缺口距离 (对应 img_response.py)

    :param bg_path: 还原后的背景图路径
    :param fg_path: 滑块图路径
    :param offset_x: 水平偏移修正
    :param scale: 缩放系数
    :return: 修正后的目标 X 坐标
    """
    import cv2
    import ddddocr
    import numpy as np
    from PIL import Image

    with open(bg_path, "rb") as f:
        bg_bytes = f.read()
    with open(fg_path, "rb") as f:
        fg_bytes = f.read()

    slide_pil = Image.open(fg_path)
    slide_w, slide_h = slide_pil.size

    det = ddddocr.DdddOcr(det=False, ocr=False, show_ad=False)
    res = det.slide_match(fg_bytes, bg_bytes, simple_target=False)

    candidates = res.get("targets", [])
    if not candidates and "target" in res:
        candidates = [res["target"]]
    if not candidates:
        raise RuntimeError("ddddocr 未识别到候选缺口")

    # 选最暗的缺口
    bg_img = Image.open(bg_path).convert("RGB")
    bg_np = np.array(bg_img)
    best_gap = None
    best_brightness = float("inf")

    for gap in candidates:
        x, y = int(gap[0]), int(gap[1])
        w = int(gap[2]) if len(gap) >= 4 else slide_w
        h = int(gap[3]) if len(gap) >= 4 else slide_h
        if y + h > bg_np.shape[0] or x + w > bg_np.shape[1]:
            continue
        region = bg_np[y:y + h, x:x + w]
        gray = np.dot(region[..., :3], [0.299, 0.587, 0.114])
        avg = float(np.mean(gray))
        if avg < best_brightness:
            best_brightness = avg
            best_gap = (x, y, w, h)

    if best_gap is None:
        raise RuntimeError("没有有效的候选缺口")

    raw_x = best_gap[0]
    target_x = int(round(raw_x * scale + offset_x))
    return target_x


# ================================================================
#  直接运行
# ================================================================
if __name__ == "__main__":
    slider = TongdunSlider()
    result = slider.run_full()
