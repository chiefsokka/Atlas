import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import write
import pp2_x_a2_e, pp2_x_a2_m, pp2_x_a2_h
pp2_x_a2_e.run(); pp2_x_a2_m.run(); pp2_x_a2_h.run()
write("ext-a2.json")
