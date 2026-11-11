import gen_lang_en as base
from lal_common import build_lal, L_EN
import lang_ext
import en_long
from lang_ext_data import *
import en_data_a, en_data_b, en_data_c

SKIP = {"Hydrate", "My First Day", "Letter of Complaint"}  # already in the first bank

def build():
    base.build()
    passages = [d for m in (en_data_a, en_data_b, en_data_c) for d in m.D if d["t"] not in SKIP]
    build_lal(base.S, passages, L_EN)
    lang_ext.build_ext(base.S, passages, lang_ext.E, EN_LIT, EN_NON, ANG_EN, GC_EN, ctexts=en_long.D)
    lang_ext.tag_formats(L_EN)
