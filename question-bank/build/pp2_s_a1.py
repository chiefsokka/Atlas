import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import write
import pp2_s_a1_easy, pp2_s_a1_med, pp2_s_a1_hard
pp2_s_a1_easy.run(); pp2_s_a1_med.run(); pp2_s_a1_hard.run()
write("std-a1.json")
