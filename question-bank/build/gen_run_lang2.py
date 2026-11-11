import sys, common
w = sys.argv[1]
if w == "en":
    import gen_lang_en2 as m; slug = "language-literature-english"
else:
    import gen_lang_bn2 as m; slug = "language-literature-bengali"
m.build()
common.write(slug)
