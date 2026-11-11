import gen_lang_bn as base
from lal_common import build_lal, L_BN
import lang_ext
import bn_long
from lang_ext_data import *
import bn_data_a, bn_data_b, bn_data_c

def build():
    base.build()
    passages = [d for m in (bn_data_a, bn_data_b, bn_data_c) for d in m.D]
    build_lal(base.S, passages, L_BN)
    lang_ext.build_ext(base.S, passages, lang_ext.B, BN_LIT, BN_NON, ANG_BN, GC_BN, ctexts=bn_long.D)
    lang_ext.tag_formats(L_BN)
