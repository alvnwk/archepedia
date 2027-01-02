"""Archè : contenu commun (pays publiés, comparaison, accueil). Vérifié le 14 décembre 2026."""
from c_de import DE
from c_uk import UK
from c_es import ES
from c_it import IT
from c_eu import EU
from c_fr import FRANCE_EN
from c_france import FRANCE
from c_pouvoir import POUVOIR
from c_us import US
from c_il import IL
from c_ru import RU
from c_nl import NL
from c_be import BE
from c_pl import PL
from c_pt import PT
from c_se import SE
from c_at import AT
from c_gr import GR
from cmp_batch1 import CMP1
from c_dk import DK
from c_fi import FI
from c_ie import IE
from c_cz import CZ
from c_hu import HU
from c_ro import RO
from c_ch import CH
from c_no import NO
from cmp_batch2 import CMP2
from c_bg import BG
from c_hr import HR
from c_cy import CY
from c_ee import EE
from c_lv import LV
from c_lt import LT
from c_lu import LU
from c_mt import MT
from c_sk import SK
from c_si import SI
from cmp_batch3 import CMP3
from c_is import IS
from c_ua import UA
from c_md import MD
from c_by import BY
from c_rs import RS
from c_ba import BA
from c_me import ME
from c_mk import MK
from c_al import AL
from c_xk import XK
from cmp_batch4 import CMP4
from c_ad import AD
from c_mc import MC
from c_sm import SM
from c_li import LI
from c_va import VA
from c_tr import TR
from c_ge import GE
from c_am import AM
from c_az import AZ
from cmp_batch5 import CMP5
from c_un import UN
from c_nato import NATO
from c_coe import COE
from c_osce import OSCE
from c_icc import ICC
from c_icj import ICJ
from c_uninst import UNGA, UNSC, UNSG, ECOSOC
from c_g7 import G7
from c_g20 import G20
from c_imf import IMF
from c_wb import WB
from c_wto import WTO
from c_au_org import AUO
from c_asean import ASEAN
from c_arab import ARAB
from c_mercosur import MERCOSUR
from c_orgs2 import BRICS as O_BRICS, OIF as O_OIF, COMMONWEALTH as O_COMMONWEALTH, SCO as O_SCO, OPEC as O_OPEC, GCC as O_GCC, OAS as O_OAS, CARICOM as O_CARICOM, SADC as O_SADC, EAC as O_EAC
from c_ecowas import ECOWAS
from c_aes import AES
from c_oecd import OECD
from c_cn import CN
from c_jp import JP
from c_ca import CA
from c_mx import MX
from c_dz import DZ
from c_ma import MA
from c_mg import MG
from c_ir import IR
from c_iq import IQ
from c_lb import LB
from c_sn import SN
from c_cg import CG
from c_cd import CD
from c_bf import BF
from c_au import AU
from c_bn import BN
from c_in import IN as C_IN
from c_br import BR as C_BR
from c_sa import SA as C_SA
from c_za import ZA as C_ZA
from c_kr import KR as C_KR
from c_ar import AR as C_AR
from c_id import ID as C_ID
from c_sy import SY as C_SY
from c_ps import PS as C_PS
from c_sd import SD as C_SD
from c_ve import VE as C_VE
from c_ml import ML as C_ML
from c_af import AF as C_AF
from c_pk import PK as C_PK
from c_tn import TN as C_TN
from c_eg import EG as C_EG
from c_co import CO as C_CO
from c_cl import CL as C_CL
from c_pe import PE as C_PE
from c_cu import CU as C_CU
from c_ne import NE as C_NE
from c_th import TH as C_TH
from c_nz import NZ as C_NZ
from c_kz import KZ as C_KZ
from c_vn import VN as C_VN
from c_et import ET as C_ET
from c_ae import AE as C_AE
from c_qa import QA as C_QA
from c_ng import NG as C_NG
from c_ke import KE as C_KE
from c_ph import PH as C_PH
from c_my import MY as C_MY
from c_jo import JO as C_JO
from c_ec import EC as C_EC
from c_bo import BO as C_BO
from c_bd import BD as C_BD
from c_tw import TW as C_TW
from c_sg import SG as C_SG
from c_ci import CI as C_CI
from c_gh import GH as C_GH
from c_uy import UY as C_UY
from c_ye import YE as C_YE
from c_kw import KW as C_KW
from c_om import OM as C_OM
from c_bh import BH as C_BH
from c_rw import RW as C_RW
from c_py import PY as C_PY
from c_kp import KP as C_KP
from c_mn import MN as C_MN
from c_mm import MM as C_MM
from c_ly import LY as C_LY
from c_ht import HT as C_HT
from c_cm import CM as C_CM
from c_amc import GT as C_GT2
from c_amc import BZ as C_BZ2
from c_amc import HN as C_HN2
from c_amc import SV as C_SV2
from c_amc import NI as C_NI2
from c_amc import CR as C_CR2
from c_amc import PA as C_PA2
from c_carib import DO as C_DO2
from c_carib import JM as C_JM2
from c_carib import BS as C_BS2
from c_carib import TT as C_TT2
from c_carib import DM as C_DM2
from c_carib import LC as C_LC2
from c_new import GY as C_GY2
from c_new import SR as C_SR2
from c_new import GL as C_GL2
from c_new import PG as C_PG2
from c_new import EH as C_EH2
from c_asc import UZ as C_UZ2
from c_asc import TM as C_TM2
from c_asc import KG as C_KG2
from c_asc import TJ as C_TJ2
from c_afr2 import TZ as C_TZ4
from c_afr2 import UG as C_UG4
from c_afr2 import AO as C_AO4
from c_afr2 import MZ as C_MZ4
from c_afr2 import ZM as C_ZM4
from c_afr2 import ZW as C_ZW4
from c_afr2 import TD as C_TD4
from c_afr2 import SO as C_SO4
from c_afr2 import SS as C_SS4
from c_afr2 import BJ as C_BJ4
from c_asie import BT as C_BT3
from c_asie import KH as C_KH3
from c_asie import LA as C_LA3
from c_asie import MV as C_MV3
from c_asie import NP as C_NP3
from c_asie import LK as C_LK3
from c_asie import TL as C_TL3
from c_euinst import EUCO, CONSEIL, COMMISSION, PARLEMENT, PARQUET
from c_about import ABOUT

DATE = ("14 décembre 2026", "14 December 2026")

SLUGS = {
    "tanzania": ("tanzanie", "tanzania"),
    "uganda": ("ouganda", "uganda"),
    "angola": ("angola", "angola"),
    "mozambique": ("mozambique", "mozambique"),
    "zambia": ("zambie", "zambia"),
    "zimbabwe": ("zimbabwe", "zimbabwe"),
    "chad": ("tchad", "chad"),
    "somalia": ("somalie", "somalia"),
    "south-sudan": ("soudan-du-sud", "south-sudan"),
    "benin": ("benin", "benin"),
    "germany": ("allemagne", "germany"),
    "uk": ("royaume-uni", "united-kingdom"),
    "spain": ("espagne", "spain"),
    "italy": ("italie", "italy"),
    "eu": ("union-europeenne", "european-union"),
    "usa": ("etats-unis", "united-states"),
    "israel": ("israel", "israel"),
    "russia": ("russie", "russia"),
    "netherlands": ("pays-bas", "netherlands"),
    "belgium": ("belgique", "belgium"),
    "poland": ("pologne", "poland"),
    "portugal": ("portugal", "portugal"),
    "sweden": ("suede", "sweden"),
    "austria": ("autriche", "austria"),
    "greece": ("grece", "greece"),
    "denmark": ("danemark", "denmark"),
    "finland": ("finlande", "finland"),
    "ireland": ("irlande", "ireland"),
    "czechia": ("tchequie", "czechia"),
    "hungary": ("hongrie", "hungary"),
    "romania": ("roumanie", "romania"),
    "switzerland": ("suisse", "switzerland"),
    "norway": ("norvege", "norway"),
    "bulgaria": ("bulgarie", "bulgaria"),
    "croatia": ("croatie", "croatia"),
    "cyprus": ("chypre", "cyprus"),
    "estonia": ("estonie", "estonia"),
    "latvia": ("lettonie", "latvia"),
    "lithuania": ("lituanie", "lithuania"),
    "luxembourg": ("luxembourg", "luxembourg"),
    "malta": ("malte", "malta"),
    "slovakia": ("slovaquie", "slovakia"),
    "slovenia": ("slovenie", "slovenia"),
    "iceland": ("islande", "iceland"),
    "ukraine": ("ukraine", "ukraine"),
    "moldova": ("moldavie", "moldova"),
    "belarus": ("bielorussie", "belarus"),
    "serbia": ("serbie", "serbia"),
    "bosnia": ("bosnie-herzegovine", "bosnia"),
    "montenegro": ("montenegro", "montenegro"),
    "north-macedonia": ("macedoine-du-nord", "north-macedonia"),
    "albania": ("albanie", "albania"),
    "kosovo": ("kosovo", "kosovo"),
    "andorra": ("andorre", "andorra"),
    "monaco": ("monaco", "monaco"),
    "san-marino": ("saint-marin", "san-marino"),
    "liechtenstein": ("liechtenstein", "liechtenstein"),
    "vatican": ("vatican", "vatican"),
    "turkey": ("turquie", "turkey"),
    "georgia": ("georgie", "georgia"),
    "armenia": ("armenie", "armenia"),
    "azerbaijan": ("azerbaidjan", "azerbaijan"),
    "un": ("onu", "united-nations"),
    "euco": ("conseil-europeen", "european-council"),
    "council": ("conseil-de-l-ue", "council-of-the-eu"),
    "commission": ("commission-europeenne", "european-commission"),
    "ep": ("parlement-europeen", "european-parliament"),
    "eppo": ("parquet-europeen", "european-public-prosecutors-office"),
    "nato": ("otan", "nato"),
    "coe": ("conseil-de-l-europe", "council-of-europe"),
    "osce": ("osce", "osce"),
    "icc": ("cour-penale-internationale", "international-criminal-court"),
    "icj": ("cour-internationale-de-justice", "international-court-of-justice"),
    "unga": ("assemblee-generale-onu", "un-general-assembly"),
    "unsc": ("conseil-de-securite", "un-security-council"),
    "unsg": ("secretariat-onu", "un-secretariat"),
    "ecosoc": ("ecosoc", "ecosoc"),
    "g7": ("g7", "g7"),
    "g20": ("g20", "g20"),
    "imf": ("fmi", "imf"),
    "wb": ("banque-mondiale", "world-bank"),
    "wto": ("omc", "wto"),
    "african-union": ("union-africaine", "african-union"),
    "asean": ("asean", "asean"),
    "arab-league": ("ligue-arabe", "arab-league"),
    "mercosur": ("mercosur", "mercosur"),
    "brics": ("brics", "brics"),
    "oif": ("francophonie", "francophonie"),
    "commonwealth": ("commonwealth", "commonwealth"),
    "sco": ("ocs", "sco"),
    "opec": ("opep", "opec"),
    "gcc": ("ccg", "gcc"),
    "oas": ("oea", "oas"),
    "caricom": ("caricom", "caricom"),
    "sadc": ("sadc", "sadc"),
    "eac": ("communaute-afrique-est", "east-african-community"),
    "ecowas": ("cedeao", "ecowas"),
    "aes": ("alliance-des-etats-du-sahel", "alliance-of-sahel-states"),
    "oecd": ("ocde", "oecd"),
    "china": ("chine", "china"),
    "japan": ("japon", "japan"),
    "canada": ("canada", "canada"),
    "mexico": ("mexique", "mexico"),
    "algeria": ("algerie", "algeria"),
    "morocco": ("maroc", "morocco"),
    "madagascar": ("madagascar", "madagascar"),
    "iran": ("iran", "iran"),
    "iraq": ("irak", "iraq"),
    "lebanon": ("liban", "lebanon"),
    "senegal": ("senegal", "senegal"),
    "congo": ("congo", "congo"),
    "drc": ("rdc", "drc"),
    "burkina-faso": ("burkina-faso", "burkina-faso"),
    "australia": ("australie", "australia"),
    "brunei": ("brunei", "brunei"),
    "india": ("inde", "india"),
    "brazil": ("bresil", "brazil"),
    "saudi-arabia": ("arabie-saoudite", "saudi-arabia"),
    "south-africa": ("afrique-du-sud", "south-africa"),
    "south-korea": ("coree-du-sud", "south-korea"),
    "argentina": ("argentine", "argentina"),
    "indonesia": ("indonesie", "indonesia"),
    "syria": ("syrie", "syria"),
    "palestine": ("palestine", "palestine"),
    "sudan": ("soudan", "sudan"),
    "venezuela": ("venezuela", "venezuela"),
    "mali": ("mali", "mali"),
    "niger": ("niger", "niger"),
    "afghanistan": ("afghanistan", "afghanistan"),
    "pakistan": ("pakistan", "pakistan"),
    "tunisia": ("tunisie", "tunisia"),
    "egypt": ("egypte", "egypt"),
    "colombia": ("colombie", "colombia"),
    "chile": ("chili", "chile"),
    "peru": ("perou", "peru"),
    "cuba": ("cuba", "cuba"),
    "thailand": ("thailande", "thailand"),
    "new-zealand": ("nouvelle-zelande", "new-zealand"),
    "kazakhstan": ("kazakhstan", "kazakhstan"),
    "uzbekistan": ("ouzbekistan", "uzbekistan"),
    "turkmenistan": ("turkmenistan", "turkmenistan"),
    "kyrgyzstan": ("kirghizistan", "kyrgyzstan"),
    "tajikistan": ("tadjikistan", "tajikistan"),
    "vietnam": ("vietnam", "vietnam"),
    "ethiopia": ("ethiopie", "ethiopia"),
    "uae": ("emirats-arabes-unis", "united-arab-emirates"),
    "qatar": ("qatar", "qatar"),
    "nigeria": ("nigeria", "nigeria"),
    "kenya": ("kenya", "kenya"),
    "philippines": ("philippines", "philippines"),
    "malaysia": ("malaisie", "malaysia"),
    "jordan": ("jordanie", "jordan"),
    "ecuador": ("equateur", "ecuador"),
    "bolivia": ("bolivie", "bolivia"),
    "bangladesh": ("bangladesh", "bangladesh"),
    "taiwan": ("taiwan", "taiwan"),
    "singapore": ("singapour", "singapore"),
    "ivory-coast": ("cote-d-ivoire", "ivory-coast"),
    "ghana": ("ghana", "ghana"),
    "uruguay": ("uruguay", "uruguay"),
    "yemen": ("yemen", "yemen"),
    "kuwait": ("koweit", "kuwait"),
    "oman": ("oman", "oman"),
    "bahrain": ("bahrein", "bahrain"),
    "rwanda": ("rwanda", "rwanda"),
    "paraguay": ("paraguay", "paraguay"),
    "north-korea": ("coree-du-nord", "north-korea"),
    "mongolia": ("mongolie", "mongolia"),
    "myanmar": ("birmanie", "myanmar"),
    "libya": ("libye", "libya"),
    "haiti": ("haiti", "haiti"),
    "cameroon": ("cameroun", "cameroon"),
    "guatemala": ("guatemala", "guatemala"),
    "belize": ("belize", "belize"),
    "honduras": ("honduras", "honduras"),
    "el-salvador": ("salvador", "el-salvador"),
    "nicaragua": ("nicaragua", "nicaragua"),
    "costa-rica": ("costa-rica", "costa-rica"),
    "panama": ("panama", "panama"),
    "dominican-republic": ("republique-dominicaine", "dominican-republic"),
    "jamaica": ("jamaique", "jamaica"),
    "bahamas": ("bahamas", "bahamas"),
    "trinidad-and-tobago": ("trinite-et-tobago", "trinidad-and-tobago"),
    "dominica": ("dominique", "dominica"),
    "saint-lucia": ("sainte-lucie", "saint-lucia"),
    "guyana": ("guyana", "guyana"),
    "suriname": ("suriname", "suriname"),
    "greenland": ("groenland", "greenland"),
    "papua-new-guinea": ("papouasie-nouvelle-guinee", "papua-new-guinea"),
    "western-sahara": ("sahara-occidental", "western-sahara"),
    "bhutan": ("bhoutan", "bhutan"),
    "cambodia": ("cambodge", "cambodia"),
    "laos": ("laos", "laos"),
    "maldives": ("maldives", "maldives"),
    "nepal": ("nepal", "nepal"),
    "sri-lanka": ("sri-lanka", "sri-lanka"),
    "east-timor": ("timor-oriental", "east-timor"),
    "compare": ("comparer", "compare"),
    "calendar": ("calendrier", "calendar"),
}

COUNTRIES = {"tanzania": C_TZ4, "uganda": C_UG4, "angola": C_AO4, "mozambique": C_MZ4, "zambia": C_ZM4, "zimbabwe": C_ZW4, "chad": C_TD4, "somalia": C_SO4, "south-sudan": C_SS4, "benin": C_BJ4, "bhutan": C_BT3, "cambodia": C_KH3, "laos": C_LA3, "maldives": C_MV3, "nepal": C_NP3, "sri-lanka": C_LK3, "east-timor": C_TL3, "uzbekistan": C_UZ2, "turkmenistan": C_TM2, "kyrgyzstan": C_KG2, "tajikistan": C_TJ2, "germany": DE, "uk": UK, "spain": ES, "italy": IT, "eu": EU, "usa": US, "israel": IL, "russia": RU, "netherlands": NL, "belgium": BE, "poland": PL, "portugal": PT, "sweden": SE, "austria": AT, "greece": GR, "denmark": DK, "finland": FI, "ireland": IE, "czechia": CZ, "hungary": HU, "romania": RO, "switzerland": CH, "norway": NO, "bulgaria": BG, "croatia": HR, "cyprus": CY, "estonia": EE, "latvia": LV, "lithuania": LT, "luxembourg": LU, "malta": MT, "slovakia": SK, "slovenia": SI, "iceland": IS, "ukraine": UA, "moldova": MD, "belarus": BY, "serbia": RS, "bosnia": BA, "montenegro": ME, "north-macedonia": MK, "albania": AL, "kosovo": XK, "andorra": AD, "monaco": MC, "san-marino": SM, "liechtenstein": LI, "vatican": VA, "turkey": TR, "georgia": GE, "armenia": AM, "azerbaijan": AZ, "un": UN, "nato": NATO, "coe": COE, "osce": OSCE, "icc": ICC, "icj": ICJ, "unga": UNGA, "unsc": UNSC, "unsg": UNSG, "ecosoc": ECOSOC, "g7": G7, "g20": G20, "imf": IMF, "wb": WB, "wto": WTO, "oecd": OECD, "china": CN, "japan": JP, "canada": CA, "mexico": MX, "algeria": DZ, "morocco": MA, "madagascar": MG, "iran": IR, "iraq": IQ, "lebanon": LB, "senegal": SN, "congo": CG, "drc": CD, "burkina-faso": BF, "australia": AU, "brunei": BN, "india": C_IN, "brazil": C_BR, "saudi-arabia": C_SA, "south-africa": C_ZA, "south-korea": C_KR, "argentina": C_AR, "indonesia": C_ID, "syria": C_SY, "palestine": C_PS, "sudan": C_SD, "venezuela": C_VE, "mali": C_ML, "niger": C_NE, "afghanistan": C_AF, "pakistan": C_PK, "tunisia": C_TN, "egypt": C_EG, "colombia": C_CO, "chile": C_CL, "peru": C_PE, "cuba": C_CU, "thailand": C_TH, "new-zealand": C_NZ, "kazakhstan": C_KZ, "vietnam": C_VN, "ethiopia": C_ET, "uae": C_AE, "qatar": C_QA, "nigeria": C_NG, "kenya": C_KE, "philippines": C_PH, "malaysia": C_MY, "jordan": C_JO, "ecuador": C_EC, "bolivia": C_BO, "bangladesh": C_BD, "taiwan": C_TW, "singapore": C_SG, "ivory-coast": C_CI, "ghana": C_GH, "uruguay": C_UY, "yemen": C_YE, "kuwait": C_KW, "oman": C_OM, "bahrain": C_BH, "rwanda": C_RW, "paraguay": C_PY, "north-korea": C_KP, "mongolia": C_MN, "myanmar": C_MM, "libya": C_LY, "haiti": C_HT, "cameroon": C_CM, "guatemala": C_GT2, "belize": C_BZ2, "honduras": C_HN2, "el-salvador": C_SV2, "nicaragua": C_NI2, "costa-rica": C_CR2, "panama": C_PA2, "dominican-republic": C_DO2, "jamaica": C_JM2, "bahamas": C_BS2, "trinidad-and-tobago": C_TT2, "dominica": C_DM2, "saint-lucia": C_LC2, "guyana": C_GY2, "suriname": C_SR2, "greenland": C_GL2, "papua-new-guinea": C_PG2, "western-sahara": C_EH2, "euco": EUCO, "council": CONSEIL, "commission": COMMISSION, "ep": PARLEMENT, "eppo": PARQUET, "african-union": AUO, "asean": ASEAN, "arab-league": ARAB, "mercosur": MERCOSUR, "ecowas": ECOWAS, "aes": AES, "brics": O_BRICS, "oif": O_OIF, "commonwealth": O_COMMONWEALTH, "sco": O_SCO, "opec": O_OPEC, "gcc": O_GCC, "oas": O_OAS, "caricom": O_CARICOM, "sadc": O_SADC, "eac": O_EAC}
ORDER = ["france", "germany", "uk", "spain", "italy", "usa", "israel", "russia", "netherlands", "belgium", "poland", "portugal", "sweden", "austria", "greece", "denmark", "finland", "ireland", "czechia", "hungary", "romania", "switzerland", "norway", "bulgaria", "croatia", "cyprus", "estonia", "latvia", "lithuania", "luxembourg", "malta", "slovakia", "slovenia", "iceland", "ukraine", "moldova", "belarus", "serbia", "bosnia", "montenegro", "north-macedonia", "albania", "kosovo", "andorra", "monaco", "san-marino", "liechtenstein", "vatican", "turkey", "georgia", "armenia", "azerbaijan", "canada", "mexico", "china", "japan", "algeria", "morocco", "madagascar", "burkina-faso", "congo", "senegal", "drc", "iran", "iraq", "lebanon", "australia", "brunei", "india", "brazil", "saudi-arabia", "south-africa", "south-korea", "argentina", "indonesia", "syria", "palestine", "sudan", "venezuela", "mali", "niger", "afghanistan", "pakistan", "tunisia", "egypt", "colombia", "chile", "peru", "cuba", "thailand", "new-zealand", "kazakhstan", "uzbekistan", "turkmenistan", "kyrgyzstan", "tajikistan", "vietnam", "ethiopia", "uae", "qatar", "nigeria", "kenya", "philippines", "malaysia", "jordan", "ecuador", "bolivia", "bangladesh", "taiwan", "singapore", "ivory-coast", "ghana", "uruguay", "yemen", "kuwait", "oman", "bahrain", "rwanda", "paraguay", "north-korea", "mongolia", "myanmar", "libya", "haiti", "cameroon", "guatemala", "belize", "honduras", "el-salvador", "nicaragua", "costa-rica", "panama", "dominican-republic", "jamaica", "bahamas", "trinidad-and-tobago", "dominica", "saint-lucia", "guyana", "suriname", "greenland", "papua-new-guinea", "bhutan", "cambodia", "laos", "maldives", "nepal", "sri-lanka", "east-timor", "western-sahara", "tanzania", "uganda", "angola", "mozambique", "zambia", "zimbabwe", "chad", "somalia", "south-sudan", "benin", "un", "eu", "nato", "coe", "osce", "icc", "icj", "unga", "unsc", "unsg", "ecosoc", "g7", "g20", "imf", "wb", "wto", "oecd", "african-union", "asean", "arab-league", "mercosur", "ecowas", "aes", "brics", "oif", "commonwealth", "sco", "opec", "gcc", "oas", "caricom", "sadc", "eac"]

GROUPS = [
    (("Europe", "Europe"), ["france", "germany", "uk", "spain", "italy", "russia", "netherlands", "belgium", "poland", "portugal", "sweden", "austria", "greece", "denmark", "finland", "ireland", "czechia", "hungary", "romania", "switzerland", "norway", "bulgaria", "croatia", "cyprus", "estonia", "latvia", "lithuania", "luxembourg", "malta", "slovakia", "slovenia", "iceland", "ukraine", "moldova", "belarus", "serbia", "bosnia", "montenegro", "north-macedonia", "albania", "kosovo", "andorra", "monaco", "san-marino", "liechtenstein", "vatican", "turkey", "georgia", "armenia", "azerbaijan", "greenland"]),
    (("Amériques", "Americas"), ["usa", "argentina", "bahamas", "belize", "bolivia", "brazil", "canada", "chile", "colombia", "costa-rica", "cuba", "dominica", "dominican-republic", "ecuador", "el-salvador", "guatemala", "guyana", "haiti", "honduras", "jamaica", "mexico", "nicaragua", "panama", "paraguay", "peru", "saint-lucia", "suriname", "trinidad-and-tobago", "uruguay", "venezuela"]),
    (("Asie et Océanie", "Asia and Oceania"), ["afghanistan", "australia", "bangladesh", "bhutan", "myanmar", "brunei", "cambodia", "china", "north-korea", "south-korea", "india", "indonesia", "japan", "kazakhstan", "kyrgyzstan", "laos", "malaysia", "maldives", "mongolia", "nepal", "new-zealand", "uzbekistan", "pakistan", "papua-new-guinea", "philippines", "singapore", "sri-lanka", "tajikistan", "taiwan", "thailand", "east-timor", "turkmenistan", "vietnam"]),
    (("Afrique", "Africa"), ["south-africa", "algeria", "burkina-faso", "cameroon", "congo", "egypt", "libya", "madagascar", "mali", "morocco", "niger", "drc", "senegal", "sudan", "tunisia", "ethiopia", "kenya", "nigeria", "ivory-coast", "ghana", "rwanda", "western-sahara", "tanzania", "uganda", "angola", "mozambique", "zambia", "zimbabwe", "chad", "somalia", "south-sudan", "benin"]),
    (("Moyen-Orient", "Middle East"), ["saudi-arabia", "bahrain", "iran", "iraq", "israel", "jordan", "kuwait", "lebanon", "oman", "palestine", "qatar", "syria", "uae", "yemen"]),
    (("Organisations internationales", "International organisations"), ["un", "eu", "nato", "coe", "osce", "icc", "icj", "g7", "g20", "imf", "wb", "wto", "oecd", "brics", "oif", "commonwealth", "sco", "opec"]),
    (("Organisations régionales", "Regional organisations"), ["african-union", "asean", "arab-league", "mercosur", "ecowas", "aes", "gcc", "oas", "caricom", "sadc", "eac"]),
    (("Institutions et organes internes", "Internal institutions and organs"), ["euco", "council", "commission", "ep", "eppo", "unga", "unsc", "unsg", "ecosoc", "icj"]),
]
# Accueil : « Actualités récentes et à venir ». Chaque entrée renvoie à un fait déjà daté et sourcé
# dans une fiche (repéré par son titre anglais) : la date, le titre et le texte sont repris de la fiche.
HOME_NEWS = {
    "updated": ("2 janvier 2027", "2 January 2027"),
    "recent": [("iran", "The United States and Israel resume strikes"), ("iran", "Iran retaliates across the region"), ("un", "Catherine Pollard takes office"), ("eu", "Lithuania chairs the Council"), ("france", "State budget largely upheld"), ("spain", "The King proposes Alberto Núñez Feijóo"),
               ("cuba", "Cuba cuts ties with the United States"), ("serbia", "Radomir Saičić elected president"), ("philippines", "Vicente Sotto becomes vice-president"), ("israel", "Gadi Eisenkot sworn in as Prime Minister")],
    "next": [("usa", "The 120th Congress is sworn in"), ("brazil", "Lula's inauguration"), ("spain", "Investiture vote"),
             ("ep", "Election of the Parliament's President"), ("eu", "Summit on the 2028-2034 budget"), ("germany", "Federal presidential election"), ("mongolia", "Early presidential election"), ("estonia", "General election"), ("mexico", "Midterm elections")],
}
GROUP_LEAD = {"Europe": ["france", "germany", "uk", "italy"], "International organisations": ["un", "eu", "nato", "coe"]}
# Petit tag sur les boutons de la rubrique « Institutions et organes internes » : à quelle organisation appartient la fiche.
INNER_TAG = {**{k: ("eu", ("UE", "EU")) for k in ["euco", "council", "commission", "ep", "eppo"]},
             **{k: ("un", ("ONU", "UN")) for k in ["unga", "unsc", "unsg", "ecosoc", "icj"]}}
# Fiches à surveiller : bandeau rouge sous le bandeau de vérification (pays en guerre, en crise
# ou dont la situation peut changer très vite). « d » = date de vérification de l'avertissement.
# Retirer l'entrée quand la situation se stabilise. "lv" : niveau du bandeau, "red" (situation critique) ou "orange" (situation préoccupante).
AD7 = ("7 décembre 2026", "7 December 2026")
AD8 = ("8 décembre 2026", "8 December 2026")
AD9 = ("9 décembre 2026", "9 December 2026")
AD12 = ("12 décembre 2026", "12 December 2026")
AD16 = ("16 décembre 2026", "16 December 2026")
AJ2 = ("2 janvier 2027", "2 January 2027")
ALERTS = {
    "jordan": {"lv": "red", "d": AJ2, "t": ("<b>Région en guerre.</b> L'armée jordanienne a abattu des missiles iraniens après la reprise des frappes contre l'Iran, le 1er janvier 2027 : la situation peut changer d'une heure à l'autre.",
              "<b>Region at war.</b> The Jordanian army shot down Iranian missiles after strikes on Iran resumed on 1 January 2027: the situation can change from one hour to the next.")},
    "saudi-arabia": {"lv": "red", "d": AJ2, "t": ("<b>Région en guerre.</b> Le royaume a intercepté des missiles iraniens après la reprise des frappes contre l'Iran, le 1er janvier 2027, et reste visé par les Houthis : la situation peut changer d'une heure à l'autre.",
              "<b>Region at war.</b> The kingdom intercepted Iranian missiles after strikes on Iran resumed on 1 January 2027, and is still being targeted by the Houthis: the situation can change from one hour to the next.")},
    "yemen": {"lv": "red", "d": AD12, "t": ("<b>Pays en guerre.</b> Guerre entre le gouvernement reconnu et les Houthis, relancée en 2026, et crise humanitaire majeure : la situation peut changer d'un jour à l'autre.",
              "<b>Country at war.</b> War between the recognised government and the Houthis, reignited in 2026, and a major humanitarian crisis: the situation can change from one day to the next.")},
    "kuwait": {"lv": "red", "d": AJ2, "t": ("<b>Région en guerre.</b> Après la reprise des frappes contre l'Iran, le 1er janvier 2027, l'armée koweïtienne dit répondre à des menaces de missiles : la situation peut changer d'une heure à l'autre.",
              "<b>Region at war.</b> After strikes on Iran resumed on 1 January 2027, the Kuwaiti army says it is responding to missile threats: the situation can change from one hour to the next.")},
    "bahrain": {"lv": "red", "d": AJ2, "t": ("<b>Région en guerre.</b> Après la reprise des frappes contre l'Iran, le 1er janvier 2027, des alertes ont été émises à Bahreïn, qui abrite la Ve flotte américaine : la situation peut changer d'une heure à l'autre.",
              "<b>Region at war.</b> After strikes on Iran resumed on 1 January 2027, alerts were issued in Bahrain, which hosts the US Fifth Fleet: the situation can change from one hour to the next.")},
    "paraguay": {"lv": "orange", "d": AD12, "t": ("<b>Crise politique.</b> Le président Santiago Peña a été destitué le 6 novembre 2026 après la faillite de la banque Ueno ; son successeur Pedro Alliana gouverne depuis cette date.",
                 "<b>Political crisis.</b> President Santiago Peña was removed on 6 November 2026 after the Ueno bank collapse; his successor Pedro Alliana has governed since then.")},
    "kyrgyzstan": {"lv": "orange", "d": AD16, "t": ("<b>Présidentielle le 27 janvier 2027.</b> Sadyr Japarov brigue un second mandat face à huit autres candidats ; la campagne est ouverte depuis le 23 décembre.", "<b>Presidential election on 27 January 2027.</b> Sadyr Japarov is seeking a second term against eight other candidates; the campaign opened on 23 December.")},
    "western-sahara": {"lv": "orange", "d": AD16, "t": ("<b>Territoire au statut non réglé.</b> Revendiqué par le Maroc et le Front Polisario ; la mission de l'ONU a pris fin le 31 octobre 2026. Archè présente les positions sans trancher.",
                 "<b>Territory with unresolved status.</b> Claimed by Morocco and the Polisario Front; the UN mission ended on 31 October 2026. Archè presents the positions without taking sides.")},
    "myanmar": {"lv": "red", "d": AD16, "t": ("<b>Pays en guerre.</b> La guerre civile oppose l'armée aux groupes armés ethniques et à la résistance depuis le coup d'État de 2021 ; le pouvoir issu des élections de 2025-2026 n'est pas reconnu par l'opposition ni par l'ASEAN.",
                 "<b>Country at war.</b> Civil war has pitted the army against ethnic armed groups and the resistance since the 2021 coup; the government that emerged from the 2025-2026 elections is recognised neither by the opposition nor by ASEAN.")},
    "libya": {"lv": "orange", "d": AD16, "t": ("<b>Pays divisé.</b> Deux gouvernements rivaux, à Tripoli et dans l'Est ; les élections prévues le 17 février 2027 dépendent d'un accord qui n'est pas acquis.",
                 "<b>Divided country.</b> Two rival governments, in Tripoli and in the east; the elections planned for 17 February 2027 depend on an agreement that has not been reached.")},
    "haiti": {"lv": "orange", "d": AD16, "t": ("<b>Transition et violence des gangs.</b> Aucun élu national depuis 2023 et des gangs armés contrôlent la majeure partie de Port-au-Prince : la situation peut changer d'un jour à l'autre.",
                 "<b>Transition and gang violence.</b> No elected national officials since 2023 and armed gangs control most of Port-au-Prince: the situation can change from one day to the next.")},
    "cameroon": {"lv": "orange", "d": AD16, "t": ("<b>Période électorale.</b> Législatives et municipales le 7 février 2027, dans un climat tendu depuis la présidentielle contestée de 2025 ; conflit armé dans les régions anglophones.",
                 "<b>Election period.</b> Parliamentary and local elections on 7 February 2027, amid tension since the disputed 2025 presidential election; armed conflict in the Anglophone regions.")},
    "mongolia": {"lv": "orange", "d": AD12, "t": ("<b>Présidence par intérim.</b> Le président Khürelsükh a démissionné en novembre 2026 ; le président du Parlement assure l'intérim jusqu'à la présidentielle anticipée du 25 février 2027.",
                 "<b>Acting presidency.</b> President Khürelsükh resigned in November 2026; the speaker of parliament is acting president until the early presidential election on 25 February 2027.")},
    "ethiopia": {"lv": "red", "d": AD9, "t": ("<b>Pays en guerre.</b> Reprise des combats au Tigré depuis septembre 2026, intervention de l'Érythrée et insurrections en Amhara et en Oromia : la situation peut changer d'un jour à l'autre.",
                 "<b>Country at war.</b> Fighting resumed in Tigray in September 2026, Eritrea has intervened and there are insurgencies in Amhara and Oromia: the situation can change from one day to the next.")},
    "uae": {"lv": "red", "d": AJ2, "t": ("<b>Région en guerre.</b> Après la reprise des frappes contre l'Iran, le 1er janvier 2027, des missiles iraniens ont de nouveau visé la région et une personne a été tuée à Dubaï : la situation peut changer d'une heure à l'autre.",
              "<b>Region at war.</b> After strikes on Iran resumed on 1 January 2027, Iranian missiles again targeted the region and one person was killed in Dubai: the situation can change from one hour to the next.")},
    "qatar": {"lv": "red", "d": AJ2, "t": ("<b>Région en guerre.</b> Après la reprise des frappes contre l'Iran, le 1er janvier 2027, une attaque de drone a causé des dégâts matériels au Qatar : la situation peut changer d'une heure à l'autre.",
              "<b>Region at war.</b> After strikes on Iran resumed on 1 January 2027, a drone attack caused material damage in Qatar: the situation can change from one hour to the next.")},
    "new-zealand": {"lv": "orange", "d": AD9, "t": ("<b>Gouvernement en formation.</b> Parlement sans majorité depuis les élections du 7 novembre 2026 ; un accord de gouvernement ou de nouvelles élections peuvent intervenir à tout moment.",
                    "<b>Government being formed.</b> A hung parliament since the 7 November 2026 election; a governing deal or a new election could come at any time.")},
    "cuba": {"lv": "orange", "d": AJ2, "t": ("<b>Cuba frappé par les États-Unis.</b> Après la frappe du 28 décembre 2026 sur le port de La Havane, Cuba a rompu ses relations diplomatiques avec Washington. Donald Trump menace d'aller plus loin : la situation peut changer d'un jour à l'autre.",
              "<b>Cuba struck by the United States.</b> After the strike of 28 December 2026 on the port of Havana, Cuba cut diplomatic ties with Washington. Donald Trump threatens to go further: the situation can change from one day to the next.")},
    "afghanistan": {"lv": "red", "d": AD8, "t": ("<b>Régime non reconnu en conflit.</b> Pouvoir taliban reconnu par la seule Russie, affrontements récurrents à la frontière pakistanaise et crise humanitaire.",
                    "<b>Unrecognised regime in conflict.</b> Taliban rule recognised only by Russia, recurring clashes on the Pakistani border and a humanitarian crisis.")},
    "iran": {"lv": "red", "d": AJ2, "t": ("<b>Pays en guerre, informations partielles.</b> Les États-Unis et Israël ont relancé leurs frappes dans la nuit du 1er au 2 janvier 2027. Donald Trump affirme que le Guide suprême Mojtaba Khamenei a été tué ; la Maison-Blanche ne le confirme pas et l'Iran dément. La situation peut changer d'une heure à l'autre.",
              "<b>Country at war, incomplete information.</b> The United States and Israel resumed strikes in the night of 1 to 2 January 2027. Donald Trump says Supreme Leader Mojtaba Khamenei was killed; the White House has not confirmed it and Iran denies it. The situation can change from one hour to the next.")},
    "israel": {"lv": "red", "d": AJ2, "t": ("<b>Pays en guerre.</b> Israël et les États-Unis ont relancé leurs frappes contre l'Iran dans la nuit du 1er au 2 janvier 2027 ; l'Iran riposte par des missiles. La situation peut changer d'une heure à l'autre.",
              "<b>Country at war.</b> Israel and the United States resumed strikes on Iran in the night of 1 to 2 January 2027; Iran is retaliating with missiles. The situation can change from one hour to the next.")},
    "lebanon": {"lv": "orange", "d": AD7, "t": ("<b>Situation fragile.</b> Trêve précaire avec Israël, troupes israéliennes au sud et fortes tensions autour du désarmement du Hezbollah.",
                "<b>Fragile situation.</b> A shaky truce with Israel, Israeli troops in the south and high tension over Hezbollah's disarmament.")},
    "iraq": {"lv": "red", "d": AJ2, "t": ("<b>Région en guerre.</b> Des frappes et des attaques de drones ont touché le pays après la reprise de la guerre contre l'Iran, le 1er janvier 2027 : la situation peut changer d'une heure à l'autre.",
              "<b>Region at war.</b> Strikes and drone attacks hit the country after the war on Iran resumed on 1 January 2027: the situation can change from one hour to the next.")},
    "ukraine": {"lv": "red", "d": AD7, "t": ("<b>Pays en guerre.</b> Invasion russe à grande échelle depuis le 24 février 2022 et loi martiale : la situation peut changer rapidement.",
                "<b>Country at war.</b> Full-scale Russian invasion since 24 February 2022 and martial law: the situation can change quickly.")},
    "russia": {"lv": "red", "d": AD7, "t": ("<b>Pays en guerre.</b> La Russie mène depuis février 2022 une guerre d'invasion en Ukraine ; les libertés politiques sont fortement restreintes.",
               "<b>Country at war.</b> Since February 2022 Russia has been waging a war of invasion in Ukraine; political freedoms are tightly restricted.")},
    "drc": {"lv": "red", "d": AD7, "t": ("<b>Pays en guerre.</b> Combats dans l'est entre l'armée et le FRN (ex-AFC/M23), projet de référendum constitutionnel : la situation peut changer d'un jour à l'autre.",
            "<b>Country at war.</b> Fighting in the east between the army and the FRN (formerly AFC/M23), and a planned constitutional referendum: the situation can change from one day to the next.")},
    "burkina-faso": {"lv": "red", "d": AD7, "t": ("<b>Régime militaire en conflit.</b> Pouvoir issu d'un coup d'État, partis dissous et insurrection jihadiste sur une grande partie du territoire.",
                     "<b>Military regime in conflict.</b> A government that came to power in a coup, parties dissolved and a jihadist insurgency across much of the country.")},
    "senegal": {"lv": "orange", "d": AD7, "t": ("<b>Crise institutionnelle.</b> Le président et l'Assemblée s'affrontent ; une dissolution et des législatives anticipées sont possibles à tout moment.",
                "<b>Institutional crisis.</b> The president and the Assembly are at odds; a dissolution and a snap election are possible at any time.")},
    "madagascar": {"lv": "orange", "d": AD7, "t": ("<b>Transition militaire.</b> Le pays est dirigé par un militaire depuis octobre 2025 et aucune date électorale n'est officiellement fixée : la commission électorale vise un référendum mi-2027 et une présidentielle fin 2027.",
                   "<b>Military transition.</b> The country has been led by an army officer since October 2025 and no election date has been officially set: the electoral commission is aiming for a referendum in mid-2027 and a presidential election in late 2027.")},
    "syria": {"lv": "orange", "d": AD8, "t": ("<b>Transition fragile.</b> Pouvoir de transition issu de la chute d'Assad, violences communautaires et présence militaire israélienne dans le sud : la situation peut évoluer rapidement.",
              "<b>Fragile transition.</b> A transitional government born of Assad's fall, sectarian violence and an Israeli military presence in the south: the situation can change quickly.")},
    "palestine": {"lv": "orange", "d": AD8, "t": ("<b>Territoires en crise.</b> Cessez-le-feu fragile à Gaza, occupation et violences en Cisjordanie, transition internationale en cours : la situation peut changer d'un jour à l'autre.",
                  "<b>Territories in crisis.</b> A fragile ceasefire in Gaza, occupation and violence in the West Bank, an international transition under way: the situation can change from one day to the next.")},
    "sudan": {"lv": "red", "d": AD8, "t": ("<b>Pays en guerre.</b> Guerre entre l'armée et les Forces de soutien rapide depuis 2023 et crise humanitaire majeure.",
              "<b>Country at war.</b> War between the army and the Rapid Support Forces since 2023, and a major humanitarian crisis.")},
    "venezuela": {"lv": "orange", "d": AD8, "t": ("<b>Transition incertaine.</b> Présidence par intérim depuis la capture de Nicolás Maduro par les États-Unis, élections sans date : la situation peut évoluer rapidement.",
                  "<b>Uncertain transition.</b> An interim presidency since the US capture of Nicolás Maduro and elections with no date: the situation can change quickly.")},
    "mali": {"lv": "red", "d": AD8, "t": ("<b>Régime militaire en conflit.</b> Junte au pouvoir, partis dissous, blocus jihadiste de Bamako et attaques jusque dans la capitale.",
             "<b>Military regime in conflict.</b> A ruling junta, parties dissolved, a jihadist blockade of Bamako and attacks reaching the capital.")},
    "niger": {"lv": "red", "d": AD8, "t": ("<b>Régime militaire en conflit.</b> Junte au pouvoir depuis 2023, partis dissous, mutinerie en 2026 et attaques jihadistes.",
              "<b>Military regime in conflict.</b> A junta in power since 2023, parties dissolved, a mutiny in 2026 and jihadist attacks.")},
}

SEARCH_ALIASES = {"eppo": "Parquet europeen European Public Prosecutor Office EPPO OLAF fraude fraud Ritter Kovesi Kövesi", "tanzania": "Tanzanie Tanzania Dodoma Dar es Salaam Zanzibar Samia Suluhu Hassan CCM Chadema Nchemba", "uganda": "Ouganda Uganda Kampala Museveni Bobi Wine NRM NUP Muhoozi", "angola": "Angola Luanda Lourenco Lourenço MPLA UNITA", "mozambique": "Mozambique Mocambique Maputo Chapo FRELIMO RENAMO Mondlane Cabo Delgado", "zambia": "Zambie Zambia Lusaka Hichilema UPND Mundubile", "zimbabwe": "Zimbabwe Harare Mnangagwa ZANU-PF Chamisa Mugabe", "chad": "Tchad Chad N Djamena Ndjamena Deby Déby MPS Masra", "somalia": "Somalie Somalia Mogadiscio Mogadishu Hassan Sheikh Mohamud Shebab al-Shabaab Puntland Somaliland", "south-sudan": "Soudan du Sud South Sudan Djouba Juba Salva Kiir Riek Machar SPLM", "benin": "Benin Bénin Porto-Novo Cotonou Wadagni Talon UPR Bloc republicain", "brics": "BRICS BRIC Nouvelle banque de developpement New Development Bank", "oif": "OIF Francophonie Organisation internationale de la Francophonie Mushikiwabo", "commonwealth": "Commonwealth CHOGM Botchwey Commonwealth of Nations", "sco": "OCS SCO Organisation de cooperation de Shanghai Shanghai Cooperation Organisation", "opec": "OPEP OPEC OPEP+ OPEC+ petrole oil al-Ghais", "gcc": "CCG GCC Conseil de cooperation du Golfe Gulf Cooperation Council", "oas": "OEA OAS Organisation des Etats americains Organization of American States Ramdin", "caricom": "CARICOM Communaute caribeenne Caribbean Community", "sadc": "SADC Communaute de developpement de l Afrique australe Southern African Development Community", "eac": "CAE EAC Communaute d Afrique de l Est East African Community Arusha", "bhutan": "Bhoutan Bhutan Thimphou Thimphu Druk Wangchuck Tobgay PDP Tendrel", "cambodia": "Cambodge Cambodia Kampuchea Phnom Penh Hun Manet Hun Sen Sihamoni PPC CPP Khmers rouges Khmer Rouge", "laos": "Laos Lao Vientiane Thongloun Sisoulith Saleumxay Kommasith Sonexay Siphandone PPRL LPRP", "maldives": "Maldives Male Malé Muizzu PNC MDP Nasheed Yameen Solih Majlis", "nepal": "Nepal Népal Katmandou Kathmandu Balen Balendra Shah RSP Oli Prachanda Paudel Gen Z", "sri-lanka": "Sri Lanka Ceylan Ceylon Colombo Dissanayake AKD Amarasuriya NPP JVP Rajapaksa Premadasa SJB", "east-timor": "Timor oriental Timor-Leste East Timor Dili Ramos-Horta Xanana Gusmao Gusmão CNRT Fretilin", "uzbekistan": "Ouzbekistan Ouzbékistan Uzbekistan Tachkent Tashkent Mirziyoyev Mirziyoïev Aripov", "turkmenistan": "Turkmenistan Turkménistan Achgabat Ashgabat Berdimuhamedow Berdimouhamedov Serdar Gurbanguly", "kyrgyzstan": "Kirghizistan Kyrgyzstan Bichkek Bishkek Japarov Djaparov Tachiev Tashiev Kassymaliev", "tajikistan": "Tadjikistan Tajikistan Douchanbe Douchanbé Dushanbe Rahmon Rustam Emomali", "guatemala": "Guatemala Arevalo Arévalo Semilla", "belize": "Belize Belmopan Briceno Briceño PUP", "honduras": "Honduras Tegucigalpa Asfura Nasralla Libre Castro", "el-salvador": "Salvador El Salvador San Salvador Bukele Nuevas Ideas", "nicaragua": "Nicaragua Managua Ortega Murillo FSLN sandiniste Sandinista", "costa-rica": "Costa Rica San Jose San José Laura Fernandez Fernández Chaves", "panama": "Panama Panamá Mulino canal", "dominican-republic": "Republique dominicaine République dominicaine Dominican Republic Saint-Domingue Santo Domingo Abinader PRM", "jamaica": "Jamaique Jamaïque Jamaica Kingston Holness Golding JLP PNP", "bahamas": "Bahamas Nassau Philip Davis PLP FNM", "trinidad-and-tobago": "Trinite-et-Tobago Trinité-et-Tobago Trinidad Tobago Port of Spain Port-d'Espagne Persad-Bissessar Kamla UNC PNM", "dominica": "Dominique Dominica Roseau Skerrit", "saint-lucia": "Sainte-Lucie Saint Lucia St Lucia Castries Pierre", "guyana": "Guyana Georgetown Irfaan Ali Jagdeo Azruddin Mohamed Essequibo", "suriname": "Suriname Surinam Paramaribo Simons Geerlings-Simons NDP", "greenland": "Groenland Greenland Kalaallit Nunaat Nuuk Nielsen Naleraq", "papua-new-guinea": "Papouasie-Nouvelle-Guinee Papouasie-Nouvelle-Guinée Papua New Guinea PNG Port Moresby Marape Bougainville", "western-sahara": "Sahara occidental Western Sahara Polisario RASD SADR Laayoune Laâyoune MINURSO Ghali", "myanmar": "Birmanie Myanmar Burma Naypyidaw Rangoun Yangon Min Aung Hlaing Aung San Suu Kyi USDP LND NLD", "libya": "Libye Libya Tripoli Benghazi Dbeibah Dbeibah Haftar Menfi Hammad", "haiti": "Haiti Haïti Port-au-Prince Fils-Aime Fils-Aimé CPT gangs", "cameroon": "Cameroun Cameroon Yaounde Yaoundé Douala Biya RDPC Tchiroma Dion Ngute", "yemen": "Yemen Sanaa Aden Houthis Ansar Allah al-Alimi Zindani", "kuwait": "Koweit Kuwait Koweït Mishal Michaal Al-Sabah", "oman": "Oman Mascate Muscat Haitham Qabous Qaboos", "bahrain": "Bahrein Bahrain Bahreïn Manama Hamad Al Khalifa", "rwanda": "Rwanda Kigali Kagame FPR RPF Nsengiyumva", "paraguay": "Paraguay Asuncion Asunción Alliana Pena Peña Colorado", "north-korea": "Coree du Nord North Korea Corée du Nord RPDC DPRK Pyongyang Kim Jong-un Kim Jong Un", "mongolia": "Mongolie Mongolia Oulan-Bator Ulaanbaatar Khurelsukh Uchral", "bangladesh": "Bangladesh Dacca Dhaka Tarique Rahman BNP Hasina Awami Yunus Jamaat", "taiwan": "Taiwan Formose Formosa Republique de Chine Republic of China Taipei Lai Ching-te DPP KMT", "singapore": "Singapour Singapore Lawrence Wong PAP Tharman", "ivory-coast": "Cote d'Ivoire Cote dIvoire Ivory Coast Abidjan Yamoussoukro Ouattara RHDP Gbagbo Thiam", "ghana": "Ghana Accra Mahama NDC NPP Bawumia", "uruguay": "Uruguay Montevideo Orsi Frente Amplio Lacalle", "nigeria": "Nigeria Abuja Lagos Tinubu APC Atiku Obi", "kenya": "Kenya Nairobi Ruto Odinga", "philippines": "Philippines Pilipinas Manille Manila Marcos Duterte", "malaysia": "Malaisie Malaysia Kuala Lumpur Putrajaya Anwar UMNO", "jordan": "Jordanie Jordan Amman Abdallah Abdullah", "ecuador": "Equateur Ecuador Quito Guayaquil Noboa Correa", "bolivia": "Bolivie Bolivia La Paz Sucre Rodrigo Paz Evo Morales", "thailand": "Thailande Thailand Bangkok Siam Anutin Bhumjaithai", "new-zealand": "Nouvelle-Zelande New Zealand Aotearoa Wellington Luxon Hipkins", "kazakhstan": "Kazakhstan Astana Almaty Tokayev Tokaiev Kurultai", "vietnam": "Vietnam Viet Nam Hanoi Hanoi To Lam", "ethiopia": "Ethiopie Ethiopia Addis-Abeba Addis Ababa Abiy Tigre Tigray", "uae": "Emirats arabes unis EAU UAE Emirates Abou Dhabi Abu Dhabi Dubai Dubai MBZ", "qatar": "Qatar Doha Tamim Al Thani", "india": "Inde India New Delhi Modi BJP", "brazil": "Bresil Brazil Brasilia Lula Bolsonaro", "saudi-arabia": "Arabie Saudi Riyad Riyadh MBS Salmane Salman", "south-africa": "Afrique du Sud South Africa Pretoria Ramaphosa ANC", "south-korea": "Coree du Sud South Korea Seoul Lee Jae-myung", "argentina": "Argentine Argentina Buenos Aires Milei", "indonesia": "Indonesie Indonesia Jakarta Prabowo", "syria": "Syrie Syria Damas Damascus al-Sharaa Charaa", "palestine": "Palestine Gaza Cisjordanie West Bank Ramallah Abbas Hamas", "sudan": "Soudan Sudan Khartoum Burhan", "venezuela": "Venezuela Caracas Maduro Rodriguez Machado", "mali": "Mali Bamako Goita", "niger": "Niger Niamey Tiani", "iran": "Teheran Tehran Perse Persia Khamenei Pezeshkian", "iraq": "Iraq Irak Bagdad Baghdad Kurdistan", "lebanon": "Liban Lebanon Beyrouth Beirut Hezbollah Aoun Salam", "senegal": "Senegal Dakar Sonko Faye", "drc": "RDC DRC RD Congo DR Congo Congo-Kinshasa Kinshasa Zaire Tshisekedi", "congo": "Congo-Brazzaville Republique du Congo Republic of the Congo Brazzaville Sassou", "burkina-faso": "Burkina Ouagadougou Traore", "australia": "Australie Canberra Albanese", "brunei": "Brunei Darussalam Bandar Seri Begawan Bolkiah", "uk": "Grande-Bretagne Angleterre Britain England", "usa": "USA Amerique America", "eu": "UE EU Bruxelles Brussels", "czechia": "Republique tcheque Czech Republic",
                  "netherlands": "Hollande Holland", "north-macedonia": "Macedonia Macedoine", "bosnia": "Bosnie Bosnia", "belarus": "Bielorussie Belarus Bielorussia", "un": "ONU UN United Nations Nations unies Conseil de securite Security Council Guterres", "nato": "NATO OTAN Alliance atlantique North Atlantic Treaty Organization Rutte", "coe": "Conseil de l Europe Council of Europe Strasbourg CEDH ECHR Cour europeenne des droits de l homme", "osce": "OSCE OSZE Organisation pour la securite et la cooperation en Europe Organization for Security and Co-operation in Europe", "g7": "G7 G8 groupe des sept Group of Seven", "g20": "G20 groupe des vingt Group of Twenty", "imf": "FMI IMF Fonds monetaire international International Monetary Fund Georgieva", "wb": "Banque mondiale World Bank BIRD IBRD Banga", "wto": "OMC WTO Organisation mondiale du commerce World Trade Organization", "oecd": "OCDE OECD PISA Organisation de cooperation et de developpement economiques", "icc": "CPI ICC Cour penale internationale International Criminal Court La Haye Hague", "unga": "Assemblee generale AG UNGA General Assembly ONU UN", "unsc": "Conseil de securite CSNU UNSC Security Council veto ONU UN P5", "unsg": "Secretaire general Secretariat Secretary-General Guterres Grynspan ONU UN", "ecosoc": "ECOSOC Conseil economique et social Economic and Social Council ONU UN", "icj": "CIJ ICJ Cour internationale de justice International Court of Justice La Haye Hague Palais de la Paix Peace Palace", "turkey": "Turkiye Turkey Turquie", "afghanistan": "Afghanistan Kaboul Kabul talibans Taliban Akhundzada", "pakistan": "Pakistan Islamabad Shehbaz Sharif Imran Khan Munir", "tunisia": "Tunisie Tunisia Tunis Saied Kais Saied", "egypt": "Egypte Egypt Le Caire Cairo Sissi Sisi Madbouli", "colombia": "Colombie Colombia Bogota De la Espriella Petro", "chile": "Chili Chile Santiago Kast", "peru": "Perou Peru Lima Fujimori Keiko", "cuba": "Cuba La Havane Havana Diaz-Canel Castro",  "china": "Chine RPC PRC Pekin Beijing Xi Jinping", "japan": "Japon Nippon Tokyo Takaichi", "canada": "Ottawa Carney Quebec", "mexico": "Mexique Mexico Sheinbaum", "algeria": "Algerie Alger Algiers Tebboune", "morocco": "Maroc Rabat Maroc Mohammed VI", "vatican": "Saint-Siege Holy See Vatican City Cite du Vatican pape pope", "euco": "Conseil europeen European Council sommet summit Costa dirigeants leaders", "council": "Conseil de l UE Conseil des ministres Council of the EU Council of Ministers Coreper presidence tournante rotating presidency", "commission": "Commission europeenne European Commission von der Leyen commissaires commissioners Berlaymont", "african-union": "UA AU Union africaine African Union OUA OAU Addis-Abeba Addis Ababa Youssouf", "asean": "ASEAN ANASE Association des nations de l Asie du Sud-Est Association of Southeast Asian Nations Jakarta", "arab-league": "Ligue arabe Arab League Ligue des Etats arabes League of Arab States Nabil Fahmy", "mercosur": "Mercosur Mercosul Marche commun du Sud Southern Common Market", "ecowas": "Cedeao ECOWAS Communaute economique des Etats de l Afrique de l Ouest Economic Community of West African States Abuja", "aes": "AES Alliance des Etats du Sahel Alliance of Sahel States Confederation Sahel Liptako-Gourma", "ep": "Parlement europeen European Parliament PE EP eurodeputes MEP Metsola Strasbourg hemicycle"}
CMP_DEFAULT = ["france", "germany", "uk", "spain", "italy", "eu"]

CMP_ROWS = [
    ("regime", ("Régime", "System")),
    ("state", ("Chef de l'État", "Head of state")),
    ("gov", ("Chef du gouvernement", "Head of government")),
    ("coalition", ("Qui gouverne", "Governing parties")),
    ("lower", ("Chambre élue", "Elected chamber")),
    ("upper", ("Seconde chambre", "Second chamber")),
    ("system", ("Mode de scrutin", "Voting system")),
    ("fall", ("Renverser le gouvernement", "Toppling the government")),
    ("last", ("Dernière élection nationale", "Last national election")),
    ("next", ("Prochaine échéance nationale", "Next national milestone")),
]

CMP = {
    "france": {
        "name": ("France", "France"),
        "regime": [("République semi-présidentielle", "Semi-presidential republic"), ("Ve République, 1958", "Fifth Republic, 1958")],
        "state": [("Emmanuel Macron", "Emmanuel Macron"), ("Président élu au suffrage direct, jusqu'en mai 2027", "Directly elected president, until May 2027")],
        "gov": [("Sébastien Lecornu", "Sébastien Lecornu"), ("Premier ministre depuis septembre 2025", "Prime Minister since September 2025")],
        "coalition": [("Bloc central et LR, minoritaires", "Central bloc and LR, in minority"), ("Soutien texte par texte", "Support text by text")],
        "lower": [("Assemblée nationale, 577 sièges", "National Assembly, 577 seats"), ("Majorité : 289", "Majority: 289")],
        "upper": [("Sénat, 348 sièges", "Senate, 348 seats"), ("Élu au suffrage indirect", "Indirectly elected")],
        "system": [("Majoritaire à deux tours", "Two-round majority vote"), ("Une circonscription, un député", "One deputy per constituency")],
        "fall": [("Motion de censure", "Censure motion"), ("289 voix ; dernière réussie en 2024", "289 votes; last success in 2024")],
        "last": [("Législatives, juillet 2024", "Legislative, July 2024"), ("Sénatoriales en septembre 2026", "Senate elections in September 2026")],
        "next": [("Présidentielle, 18 avril et 2 mai 2027", "Presidential, 18 April and 2 May 2027"), ("", "")],
        "stack": {"h": ("Assemblée nationale", "National Assembly"), "items": [(("Gauche", "Left"), 193, "#d6453d"), ("LIOT", 24, "#c9a96e"), (("Bloc central", "Central bloc"), 162, "#f0b429"), (("Droite républicaine", "Republican Right"), 46, "#3d6db5"), (("RN et UDR", "RN and UDR"), 137, "#1c2a5a"), (("Non-inscrits et vacants", "Non-attached and vacant"), 15, "#a7adb8")]},
    },
    "germany": {
        "name": ("Allemagne", "Germany"),
        "regime": [("République fédérale parlementaire", "Federal parliamentary republic"), ("Loi fondamentale, 1949", "Basic Law, 1949")],
        "state": [("Frank-Walter Steinmeier", "Frank-Walter Steinmeier"), ("Président fédéral, jusqu'en mars 2027", "Federal President, until March 2027")],
        "gov": [("Friedrich Merz", "Friedrich Merz"), ("Chancelier depuis mai 2025", "Chancellor since May 2025")],
        "coalition": [("CDU/CSU et SPD", "CDU/CSU and SPD"), ("Majoritaire, 328 sièges sur 630", "Majority, 328 of 630 seats")],
        "lower": [("Bundestag, 630 sièges", "Bundestag, 630 seats"), ("Majorité : 316", "Majority: 316")],
        "upper": [("Bundesrat, 69 voix", "Bundesrat, 69 votes"), ("Gouvernements des Länder", "State governments")],
        "system": [("Proportionnelle personnalisée", "Mixed-member proportional"), ("Seuil de 5 %", "5% threshold")],
        "fall": [("Défiance constructive", "Constructive no-confidence"), ("Élire un successeur ; une seule fois, en 1982", "Elect a successor; once, in 1982")],
        "last": [("Fédérales, 23 février 2025", "Federal, 23 February 2025"), ("", "")],
        "next": [("Président fédéral, 30 janvier 2027", "Federal President, 30 January 2027"), ("Fédérales au plus tard en mars 2029", "Federal election by March 2029")],
        "stack": {"h": ("Bundestag", "Bundestag"), "items": [("Linke", 64, "#b5179e"), ("SPD", 120, "#e3000f"), (("Verts", "Greens"), 85, "#46962b"), ("CDU/CSU", 208, "#1d1d1b"), ("AfD", 150, "#0489db"), (("Non-inscrits", "Non-attached"), 3, "#a7adb8")]},
    },
    "uk": {
        "name": ("Royaume-Uni", "United Kingdom"),
        "regime": [("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution non codifiée", "Uncodified constitution")],
        "state": [("Charles III", "Charles III"), ("Roi depuis 2022", "King since 2022")],
        "gov": [("Andy Burnham", "Andy Burnham"), ("Premier ministre depuis juillet 2026", "Prime Minister since July 2026")],
        "coalition": [("Parti travailliste seul", "Labour alone"), ("Majoritaire, 404 sièges sur 650", "Majority, 404 of 650 seats")],
        "lower": [("Chambre des communes, 650 sièges", "House of Commons, 650 seats"), ("Majorité : 326", "Majority: 326")],
        "upper": [("Chambre des lords", "House of Lords"), ("Environ 800 membres nommés", "About 800 appointed members")],
        "system": [("Uninominal à un tour", "First past the post"), ("Une circonscription, un député", "One MP per constituency")],
        "fall": [("Vote de défiance aux Communes", "Commons no-confidence vote"), ("Ou changement de chef du parti majoritaire", "Or a change of majority party leader")],
        "last": [("Générales, 4 juillet 2024", "General, 4 July 2024"), ("Écosse et pays de Galles en mai 2026", "Scotland and Wales in May 2026")],
        "next": [("Générales au plus tard le 15 août 2029", "General election by 15 August 2029"), ("", "")],
        "stack": {"h": ("Chambre des communes", "House of Commons"), "items": [(("Gauche et nationalistes", "Left and nationalists"), 29, "#326760"), ("Labour", 404, "#e4003b"), (("Lib-dém.", "Lib Dems"), 71, "#faa61a"), (("Indép. et autres", "Independents and others"), 13, "#a7adb8"), (("Conservateurs", "Conservatives"), 118, "#0087dc"), (("Unionistes", "Unionists"), 6, "#d46a4c"), (("Reform UK et Restore Britain", "Reform UK and Restore Britain"), 9, "#12b6cf")]},
    },
    "spain": {
        "name": ("Espagne", "Spain"),
        "regime": [("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution de 1978", "1978 Constitution")],
        "state": [("Felipe VI", "Felipe VI"), ("Roi depuis 2014", "King since 2014")],
        "gov": [("Pedro Sánchez (en fonctions)", "Pedro Sánchez (caretaker)"), ("Investiture du successeur à venir", "Successor's investiture pending")],
        "coalition": [("Gouvernement en fonctions", "Caretaker government"), ("PSOE et Sumar jusqu'aux élections", "PSOE and Sumar until the election")],
        "lower": [("Congrès des députés, 350 sièges", "Congress of Deputies, 350 seats"), ("Majorité : 176", "Majority: 176")],
        "upper": [("Sénat, 267 sièges", "Senate, 267 seats"), ("Majorité absolue du PP", "PP absolute majority")],
        "system": [("Proportionnelle par province", "Proportional by province"), ("Méthode d'Hondt", "D'Hondt method")],
        "fall": [("Motion de censure constructive", "Constructive censure motion"), ("Réussie une fois, en 2018", "Succeeded once, in 2018")],
        "last": [("Générales, 29 novembre 2026", "General, 29 November 2026"), ("", "")],
        "next": [("Consultations du roi les 28 et 29 décembre 2026", "King's consultations on 28 and 29 December 2026"), ("Puis vote d'investiture", "Then the investiture vote")],
        "stack": {"h": ("Congrès des députés", "Congress of Deputies"), "items": [(("Gauche alternative", "Alternative left"), 13, "#e51c55"), (("Régionalistes", "Regionalists"), 34, "#ffb232"), ("PSOE", 117, "#e30613"), ("PP", 132, "#1d84ce"), ("UPN", 2, "#2a52be"), ("Vox", 52, "#63be21")]},
    },
    "italy": {
        "name": ("Italie", "Italy"),
        "regime": [("République parlementaire", "Parliamentary republic"), ("Constitution de 1948", "1948 Constitution")],
        "state": [("Sergio Mattarella", "Sergio Mattarella"), ("Président élu par le Parlement, jusqu'en 2029", "Elected by Parliament, until 2029")],
        "gov": [("Giorgia Meloni", "Giorgia Meloni"), ("Présidente du Conseil depuis octobre 2022", "Prime Minister since October 2022")],
        "coalition": [("FdI, Lega, Forza Italia", "FdI, Lega, Forza Italia"), ("Majoritaire dans les deux chambres", "Majority in both chambers")],
        "lower": [("Chambre des députés, 400 sièges", "Chamber of Deputies, 400 seats"), ("Majorité : 201", "Majority: 201")],
        "upper": [("Sénat, 205 sièges", "Senate, 205 seats"), ("Mêmes pouvoirs que la Chambre", "Same powers as the Chamber")],
        "system": [("Proportionnelle avec prime", "PR with majority bonus"), ("Loi de 2026 : +105 sièges au-delà de 42 %", "2026 law: +105 seats above 42%")],
        "fall": [("Retrait de la confiance", "Withdrawal of confidence"), ("Dans l'une ou l'autre chambre", "In either chamber")],
        "last": [("Générales, 25 septembre 2022", "General, 25 September 2022"), ("Référendum en mars 2026", "Referendum in March 2026")],
        "next": [("Générales en 2027", "General election in 2027"), ("Au plus tard fin 2027", "By late 2027")],
        "stack": {"h": ("Chambre des députés", "Chamber of Deputies"), "items": [(("Gauche et M5S", "Left and M5S"), 125, "#e2001a"), (("Centre", "Centre"), 17, "#d6418c"), (("Mixte", "Mixed"), 28, "#a7adb8"), (("Centre droit", "Centre-right"), 229, "#03386a"), (("Vacant", "Vacant"), 1, "#e4e2dc")]},
    },
    "usa": {
        "name": ("États-Unis", "United States"),
        "regime": [("République fédérale présidentielle", "Federal presidential republic"), ("Constitution de 1787", "1787 Constitution")],
        "state": [("Donald Trump", "Donald Trump"), ("Président, chef de l'État et du gouvernement", "President, head of state and government")],
        "gov": [("Donald Trump", "Donald Trump"), ("Depuis janvier 2025, mandat jusqu'en 2029", "Since January 2025, term until 2029")],
        "coalition": [("Républicains à la Maison-Blanche", "Republicans in the White House"), ("Démocrates majoritaires au Congrès en 2027", "Democrats control Congress from 2027")],
        "lower": [("Chambre des représentants, 435 sièges", "House of Representatives, 435 seats"), ("Majorité : 218", "Majority: 218")],
        "upper": [("Sénat, 100 sièges", "Senate, 100 seats"), ("Deux sénateurs par État", "Two senators per state")],
        "system": [("Scrutin majoritaire à un tour", "First past the post"), ("Collège électoral pour la présidence", "Electoral College for the presidency")],
        "fall": [("Impossible, sauf destitution", "Not possible, except impeachment"), ("Deux tiers du Sénat requis", "Two thirds of the Senate required")],
        "last": [("Élections de mi-mandat, 3 novembre 2026", "Midterms, 3 November 2026"), ("Démocrates majoritaires dans les deux chambres", "Democrats win both chambers")],
        "next": [("Présidentielle, 7 novembre 2028", "Presidential, 7 November 2028"), ("Nouveau Congrès le 3 janvier 2027", "New Congress on 3 January 2027")],
        "stack": {"h": ("Chambre des représentants (2027)", "House of Representatives (2027)"), "items": [(("Démocrates", "Democrats"), 260, "#1a5fb4"), (("Républicains", "Republicans"), 175, "#c01c28")]},
    },
    "israel": {
        "name": ("Israël", "Israel"),
        "regime": [("République parlementaire", "Parliamentary republic"), ("Lois fondamentales, sans constitution écrite", "Basic Laws, no written constitution")],
        "state": [("Isaac Herzog", "Isaac Herzog"), ("Président élu par la Knesset, jusqu'en 2028", "Elected by the Knesset, until 2028")],
        "gov": [("Gadi Eisenkot", "Gadi Eisenkot"), ("Yashar, depuis le 10 décembre 2026", "Yashar, since 10 December 2026")],
        "coalition": [("Gouvernement minoritaire", "Minority government"), ("Yashar, Démocrates, Israël Beytenou, Yesh Atid, Judaïsme unifié de la Torah ; soutien extérieur de Ra'am", "Yashar, Democrats, Yisrael Beiteinu, Yesh Atid, United Torah Judaism; outside support from Ra'am")],
        "lower": [("Knesset, 120 sièges", "Knesset, 120 seats"), ("Majorité : 61", "Majority: 61")],
        "upper": [("Aucune", "None"), ("Parlement monocaméral", "Unicameral parliament")],
        "system": [("Proportionnelle intégrale", "Full proportional representation"), ("Circonscription nationale, seuil de 3,25 %", "Single national district, 3.25% threshold")],
        "fall": [("Défiance constructive", "Constructive no-confidence"), ("Avec un nouveau Premier ministre désigné", "With a new prime minister named")],
        "last": [("Législatives, 27 octobre 2026", "General, 27 October 2026"), ("Participation : 77,98 %", "Turnout: 77.98%")],
        "next": [("Législatives de 2030", "2030 general election"), ("Au plus tard, sauf dissolution", "At the latest, barring dissolution")],
        "stack": {"h": ("Knesset", "Knesset"), "items": [(("Partis arabes", "Arab parties"), 19, "#2e8b57"), (("Opposition sioniste à Netanyahou", "Zionist opposition to Netanyahu"), 48, "#1a5fb4"), (("Bloc de Netanyahou", "Netanyahu bloc"), 53, "#203a7a")]},
    },
    "russia": {
        "name": ("Russie", "Russia"),
        "regime": [("Fédération, présidence dominante", "Federation, dominant presidency"), ("Constitution de 1993, révisée en 2020", "1993 Constitution, amended 2020")],
        "state": [("Vladimir Putin", "Vladimir Putin"), ("Président depuis 2000, mandat jusqu'en 2030", "President since 2000, term until 2030")],
        "gov": [("Mikhaïl Michoustine", "Mikhail Mishustin"), ("Président du gouvernement depuis 2020", "Prime Minister since 2020")],
        "coalition": [("Russie unie", "United Russia"), ("Majorité constitutionnelle à la Douma", "Constitutional majority in the Duma")],
        "lower": [("Douma d'État, 450 sièges", "State Duma, 450 seats"), ("Majorité : 226", "Majority: 226")],
        "upper": [("Conseil de la Fédération", "Federation Council"), ("Deux membres par sujet fédéral", "Two members per federal subject")],
        "system": [("Mixte : moitié liste, moitié uninominal", "Mixed: half list, half single-member"), ("Seuil de 5 %", "5% threshold")],
        "fall": [("Défiance de la Douma", "Duma no-confidence"), ("Le président garde le dernier mot", "The president has the final say")],
        "last": [("Douma, 18-20 septembre 2026", "Duma, 18-20 September 2026"), ("Ni libres ni équitables selon les observateurs", "Neither free nor fair, per observers")],
        "next": [("Présidentielle, mars 2030", "Presidential, March 2030"), ("Régionales en septembre 2027", "Regional elections in September 2027")],
        "stack": {"h": ("Douma d'État", "State Duma"), "items": [(("Communistes", "Communists"), 37, "#cc1111"), (("Russie juste", "A Just Russia"), 17, "#ffc003"), (("Nouvelles personnes", "New People"), 19, "#00b2c8"), (("Russie unie", "United Russia"), 349, "#2e4ea4"), ("LDPR", 23, "#4488cc"), (("Autres", "Others"), 5, "#a7adb8")]},
    },
    "eu": {
        "name": ("Union européenne", "European Union"),
        "regime": [("Union de 27 États", "Union of 27 states"), ("Traité de Lisbonne, 2009", "Treaty of Lisbon, 2009")],
        "state": [("António Costa", "António Costa"), ("Président du Conseil européen", "President of the European Council")],
        "gov": [("Ursula von der Leyen", "Ursula von der Leyen"), ("Présidente de la Commission", "President of the Commission")],
        "coalition": [("PPE, S&D, Renew", "EPP, S&D, Renew"), ("Majorités variables au Parlement", "Shifting majorities in Parliament")],
        "lower": [("Parlement européen, 720 sièges", "European Parliament, 720 seats"), ("Majorité : 361", "Majority: 361")],
        "upper": [("Conseil de l'UE", "Council of the EU"), ("Les ministres des 27", "Ministers of the 27")],
        "system": [("Proportionnelle dans chaque pays", "PR in each country"), ("Élections tous les 5 ans", "Elections every 5 years")],
        "fall": [("Motion de censure contre la Commission", "Censure motion against the Commission"), ("Deux tiers des voix ; jamais adoptée", "Two thirds of votes; never passed")],
        "last": [("Européennes, juin 2024", "European, June 2024"), ("", "")],
        "next": [("Présidence du Parlement, janvier 2027", "Parliament presidency, January 2027"), ("Européennes en 2029", "European elections in 2029")],
        "stack": {"h": ("Parlement européen", "European Parliament"), "items": [(("Gauche", "Left"), 44, "#8b1a1a"), ("S&D", 135, "#e02020"), (("Verts", "Greens"), 53, "#3fa66b"), ("Renew", 78, "#f0b429"), (("PPE", "EPP"), 185, "#3d6db5"), ("ECR", 84, "#1e5fa8"), ("PfE", 87, "#2a2f6b"), ("ESN", 27, "#0b2a4a"), ("NI", 27, "#a7adb8")]},
    },
}

CMP.update(CMP1)
CMP.update(CMP2)
CMP.update(CMP3)
CMP.update(CMP4)
CMP.update(CMP5)

HOME = {
    "notice": ("<b>La vie politique change vite.</b> Chaque fiche indique la date de sa dernière vérification et ses sources. Un doute ? Vérifiez la source avant de vous y fier.",
               "<b>Politics moves fast.</b> Each profile states when it was last checked and its sources. In doubt? Check the source before relying on it."),
    "lead": ("Pour chaque pays : le régime en clair, les personnes au pouvoir, la composition du parlement, les partis, les élections et les enjeux du moment. Neutre, daté et sourcé.",
             "For each country: the system in plain words, the people in power, the make-up of parliament, the parties, elections and current issues. Neutral, dated and sourced."),
    "facts": [
        (("Le nom", "The name"), ("ἀρχή, arkhè", "ἀρχή, arkhè"), ("En grec : le commencement, et le pouvoir", "Greek for the beginning, and power")),
        (("Fiches disponibles", "Profiles available"), ("{n} pays, 13 organisations internationales, 6 organisations régionales, 4 institutions de l'UE et 4 organes de l'ONU", "{n} countries, 13 international organisations, 6 regional organisations, 4 EU institutions and 4 UN organs"), ("Chaque fiche porte sa date de vérification", "Each profile shows when it was checked")),
        (("Principe", "Principle"), ("Aucune prise de position", "No side-taking"), ("Des faits, des dates et des sources", "Facts, dates and sources")),
    ],
    "countries_i": ("Toute l'Europe est en ligne, avec les grands pays des autres continents, les principales organisations internationales et régionales, et les institutions de l'Union européenne. Cherchez un pays par son nom, en français ou en anglais, ou ouvrez la liste complète. Chaque fiche est vérifiée avant d'être publiée.", "All of Europe is online, along with the major countries of other continents, the main international and regional organisations, and the institutions of the European Union. Search for a country by name, in English or French, or open the full list. Each profile is checked before publication."),
    "soon": [("Belgique", "Belgium"), ("Pays-Bas", "Netherlands"), ("Pologne", "Poland"), ("Portugal", "Portugal"), ("Suisse", "Switzerland"), ("Suède", "Sweden")],
    "features": [
        {"k": ("1", "1"), "h": ("Les prochaines dates", "Upcoming dates"), "p": ("Élections, votes décisifs et échéances, avec l'actualité des derniers mois.", "Elections, decisive votes and deadlines, with the news of recent months.")},
        {"k": ("2", "2"), "h": ("Le régime en clair", "The system, plainly"), "p": ("Qui fait quoi, comment naît une loi, comment on renverse un gouvernement.", "Who does what, how a law is made, how a government can fall.")},
        {"k": ("3", "3"), "h": ("Qui gouverne", "Who governs"), "p": ("Les plus hautes fonctions, avec photo, et la liste des ministres.", "The highest offices, with photos, and the list of ministers.")},
        {"k": ("4", "4"), "h": ("Le parlement, siège par siège", "Parliament, seat by seat"), "p": ("Un hémicycle interactif. En France : chaque élu, sa fiche officielle, ses votes et la recherche de vos élus.", "An interactive hemicycle. In France: every member, their official page, their votes and a search for your representatives.")},
        {"k": ("5", "5"), "h": ("Les partis et les élections", "Parties and elections"), "p": ("Les forces en présence et les derniers résultats, chiffres officiels à l'appui.", "The forces at play and the latest results, with official figures.")},
        {"k": ("6", "6"), "h": ("Les enjeux et l'histoire", "Issues and history"), "p": ("Ce qui fait débat aujourd'hui, et les dates qui l'expliquent.", "What is being debated today, and the dates that explain it.")},
    ],
    "method": [
        {"k": ("Neutralité", "Neutrality"), "h": ("Des faits, pas d'opinion", "Facts, not opinions"), "p": ("Archè ne soutient aucun parti et ne publie pas de sondages d'intentions de vote.", "Archè supports no party and publishes no voting-intention polls.")},
        {"k": ("Sources", "Sources"), "h": ("Officielles d'abord", "Official first"), "p": ("Parlements, gouvernements, résultats électoraux officiels, puis presse et encyclopédies, toujours citées.", "Parliaments, governments, official election results, then press and encyclopaedias, always cited.")},
        {"k": ("Fraîcheur", "Freshness"), "h": ("Daté et mis à jour", "Dated and updated"), "p": ("Chaque fiche porte sa date de vérification ; la liste des élus français se met à jour chaque semaine.", "Each profile carries its check date; the list of French members updates every week.")},
    ],
}


# Hémicycles ajoutés le 9 décembre 2026 (c_hemi.py)
import c_hemi as _H
for _k, _v in _H.NEW.items():
    _d = COUNTRIES[_k]
    if _d.get("parl"):
        assert not _d["parl"]["chambers"], _k
        _d["parl"]["chambers"] = _v["chambers"]
    else:
        _d["parl"] = {"intro": _v["intro"], "chambers": _v["chambers"]}
for _k, (_intro, _cards) in _H.NOPARL.items():
    assert not COUNTRIES[_k].get("parl"), _k
    COUNTRIES[_k]["parl"] = {"intro": _intro, "chambers": [], "cards": _cards}
for _k, _c in _H.UPPER.items():
    _ch = COUNTRIES[_k]["parl"]["chambers"]
    assert len(_ch) == 1, _k
    _ch.append(_c)
for _k in list(_H.NEW) + list(_H.NOPARL):
    _s = COUNTRIES[_k]["sections"]
    if not any(s[0] == "parlement" for s in _s):
        _i = [s[0] for s in _s].index("gouvernent") + 1
        _s.insert(_i, ("parlement", ("Parlement", "Parliament")))


# Revérification du 20 décembre 2026 (fiches signalées « en retard » ou « à vérifier » par l'espace Archè du SaaS) :
# dirigeants comparés à Wikidata, échéances passées relues, actualité depuis la vérification précédente
# (portail « Current events » de Wikipédia, 8 au 20 décembre) ajoutée aux fiches ; bandeaux relus.
D20 = ("20 décembre 2026", "20 December 2026")
REVERIFIED_20 = ['aes', 'aes-about', 'afghanistan', 'african-union', 'african-union-about', 'albania', 'algeria', 'andorra', 'arab-league', 'arab-league-about', 'argentina', 'armenia', 'asean', 'asean-about', 'australia', 'austria', 'azerbaijan', 'bahrain', 'bangladesh', 'belarus', 'belgium', 'bolivia', 'bosnia', 'brazil', 'brunei', 'bulgaria', 'burkina-faso', 'canada', 'chile', 'china', 'coe', 'colombia', 'commission', 'commission-about', 'congo', 'council', 'council-about', 'croatia', 'cuba', 'cyprus', 'czechia', 'denmark', 'ecowas', 'ecowas-about', 'ecuador', 'egypt', 'ep', 'ep-about', 'estonia', 'ethiopia', 'eu', 'euco', 'euco-about', 'finland', 'g7', 'georgia', 'germany', 'ghana', 'greece', 'hungary', 'icc-about', 'iceland', 'icj', 'icj-about', 'imf', 'india', 'indonesia', 'iran', 'iraq', 'ireland', 'israel', 'italy', 'ivory-coast', 'japan', 'jordan', 'kazakhstan', 'kenya', 'kosovo', 'kuwait', 'latvia', 'lebanon', 'liechtenstein', 'lithuania', 'luxembourg', 'madagascar', 'malaysia', 'mali', 'malta', 'mercosur', 'mercosur-about', 'mexico', 'moldova', 'monaco', 'mongolia', 'montenegro', 'morocco', 'nato', 'nato-about', 'netherlands', 'new-zealand', 'niger', 'nigeria', 'north-korea', 'north-macedonia', 'oecd', 'oman', 'osce', 'pakistan', 'palestine', 'paraguay', 'peru', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'rwanda', 'san-marino', 'saudi-arabia', 'senegal', 'serbia', 'singapore', 'slovakia', 'slovenia', 'south-africa', 'spain', 'sudan', 'sweden', 'switzerland', 'syria', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'ukraine', 'un-about', 'uruguay', 'usa', 'vatican', 'venezuela', 'vietnam', 'wb', 'wto', 'yemen']
def _reverify():
    from c_about import ABOUT as _AB
    for _k in REVERIFIED_20:
        if _k.endswith("-about"):
            _AB[_k[:-6]]["date"] = D20
        else:
            COUNTRIES[_k]["date"] = D20
            if _k in ALERTS:
                ALERTS[_k]["d"] = D20
_reverify()

# Fiches revérifiées le 27 décembre 2026
D27 = ("27 décembre 2026", "27 December 2026")
REVERIFIED_27 = ['aes', 'afghanistan', 'african-union', 'albania', 'algeria', 'andorra', 'arab-league', 'argentina', 'armenia', 'asean', 'australia', 'austria', 'azerbaijan', 'bahamas', 'bahrain', 'bangladesh', 'belarus', 'belgium', 'belize', 'bolivia', 'bosnia', 'brazil', 'brunei', 'bulgaria', 'burkina-faso', 'cameroon', 'canada', 'chile', 'china', 'coe', 'colombia', 'commission', 'congo', 'costa-rica', 'council', 'croatia', 'cuba', 'cyprus', 'czechia', 'denmark', 'dominica', 'dominican-republic', 'drc', 'ecowas', 'ecuador', 'egypt', 'el-salvador', 'ep', 'estonia', 'ethiopia', 'eu', 'euco', 'finland', 'g20', 'g7', 'georgia', 'germany', 'ghana', 'greece', 'greenland', 'guatemala', 'guyana', 'haiti', 'honduras', 'hungary', 'icc', 'iceland', 'icj', 'imf', 'india', 'indonesia', 'iran', 'iraq', 'ireland', 'israel', 'italy', 'ivory-coast', 'jamaica', 'japan', 'jordan', 'kazakhstan', 'kenya', 'kosovo', 'kuwait', 'kyrgyzstan', 'latvia', 'lebanon', 'libya', 'liechtenstein', 'lithuania', 'luxembourg', 'madagascar', 'malaysia', 'mali', 'malta', 'mercosur', 'mexico', 'moldova', 'monaco', 'mongolia', 'montenegro', 'morocco', 'myanmar', 'nato', 'netherlands', 'new-zealand', 'nicaragua', 'niger', 'nigeria', 'north-korea', 'north-macedonia', 'norway', 'oecd', 'oman', 'osce', 'pakistan', 'palestine', 'panama', 'papua-new-guinea', 'paraguay', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'rwanda', 'saint-lucia', 'san-marino', 'saudi-arabia', 'senegal', 'serbia', 'singapore', 'slovakia', 'slovenia', 'south-africa', 'south-korea', 'spain', 'sudan', 'suriname', 'sweden', 'switzerland', 'syria', 'taiwan', 'tajikistan', 'thailand', 'trinidad-and-tobago', 'tunisia', 'turkey', 'turkmenistan', 'uae', 'uk', 'ukraine', 'un', 'unga', 'unsc', 'unsg', 'uruguay', 'usa', 'uzbekistan', 'vatican', 'venezuela', 'vietnam', 'wb', 'western-sahara', 'wto', 'yemen']
for _k in REVERIFIED_27:
    COUNTRIES[_k]["date"] = D27
    if _k in ALERTS:
        ALERTS[_k]["d"] = D27

# Fiches revérifiées le 28 décembre 2026
D28 = ("28 décembre 2026", "28 December 2026")
for _k in ["cuba", "usa"]:
    COUNTRIES[_k]["date"] = D28
    if _k in ALERTS:
        ALERTS[_k]["d"] = D28


# 2 janvier 2027 : reprise de la guerre contre l'Iran. Trois fiches revérifiées en entier ;
# pour Cuba, le Golfe, la Jordanie et l'Irak, seuls l'actualité et le bandeau ont été mis à jour.
for _k in ["iran", "israel", "usa"]:
    COUNTRIES[_k]["date"] = AJ2
for _k in ["iran", "israel", "cuba", "uae", "qatar", "kuwait", "bahrain", "saudi-arabia", "jordan", "iraq"]:
    ALERTS[_k]["d"] = AJ2


def _home_count():
    n = sum(len(ks) for _g, ks in GROUPS[:5]) - (1 if any("western-sahara" in ks for _g, ks in GROUPS[:5]) else 0)
    f = HOME["facts"][1]
    HOME["facts"][1] = (f[0], (f[1][0].replace("{n}", str(n)), f[1][1].replace("{n}", str(n))), f[2])
_home_count()
