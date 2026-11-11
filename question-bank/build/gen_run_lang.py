import sys, common
w = sys.argv[1]
if w == "en":
    import gen_lang_en as m; slug = "language-literature-english"
else:
    import gen_lang_bn as m; slug = "language-literature-bengali"
m.build()
common.write(slug)
