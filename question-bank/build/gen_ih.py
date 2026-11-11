import common, ih_common, ih_data_a, ih_data_b, ih_data_c
ih_common.build([d for m in (ih_data_a, ih_data_b, ih_data_c) for d in m.D])
common.write("integrated-humanities")
