import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import write
import pp2_x_d3_a
pp2_x_d3_a.run()
for m in ("pp2_x_d3_b","pp2_x_d3_c"):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),m+".py")):
        __import__(m).run()
write("ext-d3.json")
