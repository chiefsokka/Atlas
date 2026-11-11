import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
S = "Extended Mathematics"
FG = "Functions and graphs"; SS = "Sequences and series"; CA = "Calculus"

def run():
    # H1 alpaca paddock
    PP(S, "A-SET", FG, "HARD",
       "An alpaca farmer in Peru has 60 m of fencing to make a rectangular paddock against a straight stone wall. The wall forms one side, so fencing is needed for the other three sides. The two sides at right angles to the wall are each x metres long.",
       [part("Show", "Show that the area of the paddock is A = 60x − 2x².", 2, ["Side parallel to wall = 60 − 2x (1)", "A = x(60 − 2x) = 60x − 2x² (1)"], "A", "A = 60x − 2x²"),
        part("Determine", "Find the value of x that gives the maximum area and state this maximum area.", 3, ["x = −60/(2 × −2) or roots 0 and 30, midpoint (1)", "x = 15 (1)", "450 m² (1)"], "A", "x = 15, 450 m²"),
        part("Solve", "The farmer needs an area of at least 400 m². Solve 60x − 2x² ≥ 400.", 3, ["x² − 30x + 200 ≤ 0 (1)", "(x − 10)(x − 20) ≤ 0 (1)", "10 ≤ x ≤ 20 (1)"], "A", "10 ≤ x ≤ 20"),
        part("State", "State the possible values of x for a paddock to exist.", 1, ["0 < x < 30 (1)"], "C", "0 < x < 30")])
    # H2 tunnel
    PP(S, "A-SET", FG, "HARD",
       "A pedestrian tunnel under a railway in Utrecht has a parabolic roof. Taking the left foot of the arch as the origin, the roof is y = ax(x − 10), where x and y are in metres. The tunnel is 5 m high at its centre.",
       [part("Show", "Show that a = −0.2.", 2, ["At x = 5, y = 5: 5 = a(5)(−5) (1)", "a = −0.2 (1)"], "A", "a = −0.2"),
        part("Determine", "Find the two values of x at which the roof is 3 m high.", 3, ["−0.2x² + 2x = 3 so x² − 10x + 15 = 0 (1)", "x = (10 ± √40)/2 = 5 ± √10 (1)", "x = 1.84 or 8.16 (1)"], "A", "1.84 and 8.16"),
        part("Calculate", "Hence find the width of the tunnel at a height of 3 m.", 1, ["2√10 = 6.32 m (1)"], "A", "6.32 m"),
        part("Select", "A service truck is 3 m tall and 6.5 m wide (including mirrors). Select whether it can pass through the tunnel.  A: yes   B: no.  Justify your choice.", 2,
             ["Selects B (1)", "Width of tunnel at 3 m height is 6.32 m < 6.5 m (1)"], "C", "No")])
    # H3 self-inverse
    PP(S, "A-SET", FG, "HARD",
       "A data-encryption routine in a hospital system scrambles a code number x using the function f(x) = (x + 3)/(x − 1), where x ≠ 1.",
       [part("Calculate", "Find f(5) and f(f(5)).", 2, ["f(5) = 2 (1)", "f(2) = 5 (1)"], "A", "2 and 5"),
        part("Show", "Show that f(f(x)) = x.", 3, ["f(f(x)) = ((x + 3)/(x − 1) + 3) / ((x + 3)/(x − 1) − 1) (1)", "= (x + 3 + 3x − 3)/(x + 3 − x + 1) (1)", "= 4x/4 = x (1)"], "A", "f(f(x)) = x"),
        part("Explain", "Explain what f(f(x)) = x tells you about the inverse function f⁻¹.", 1, ["f is its own inverse, f⁻¹(x) = f(x) (1)"], "C", "f⁻¹ = f"),
        part("State", "Write down the equations of the asymptotes of y = f(x).", 2, ["x = 1 (1)", "y = 1 (1)"], "A", "x = 1, y = 1"),
        part("Solve", "Hence, or otherwise, solve f(x) = x.", 2, ["x + 3 = x² − x so x² − 2x − 3 = 0 (1)", "x = 3 or x = −1 (1)"], "A", "x = 3, −1")])
    # H4 lichen
    PP(S, "A-SET", FG, "HARD",
       "Ecologists monitor a lichen colony on a gravestone in Highgate cemetery. Its area A cm² after t years is modelled by A = a × b^t. They measure A = 36 when t = 2 and A = 81 when t = 4.",
       [part("Show", "Show that b = 1.5.", 3, ["a b² = 36 and a b⁴ = 81 (1)", "Dividing: b² = 2.25 (1)", "b = 1.5 as b > 0 (1)"], "A", "b = 1.5"),
        part("Determine", "Find the value of a.", 1, ["a = 36/2.25 = 16 (1)"], "A", "16"),
        part("Determine", "Find the smallest whole number of years for the area to exceed 1000 cm².", 3, ["t = 10: 16 × 1.5^10 = 923 cm² < 1000 (1)", "t = 11: 16 × 1.5^11 = 1384 cm² > 1000 (1)", "11 years (1)"], "A", "11 years"),
        part("Comment", "Comment on one limitation of using this model for large values of t.", 2, ["The model grows without limit (1)", "The gravestone has a finite surface so the lichen cannot keep growing exponentially (1)"], "C", "Finite surface")])
    # H5 bouncing ball
    PP(S, "A-SET", SS, "HARD",
       "A rubber ball is dropped from the top of a lift shaft 8 m above the floor. After each bounce it rises to 75% of the height of the previous fall. The heights reached after each bounce form a geometric sequence.",
       [part("Show", "Show that the first two rebound heights are 6 m and 4.5 m and state the common ratio.", 2, ["8 × 0.75 = 6 and 6 × 0.75 = 4.5 (1)", "r = 0.75 (1)"], "A", "r = 0.75"),
        part("Calculate", "Find the height of the 3rd rebound.", 1, ["6 × 0.75² = 3.375 m (1)"], "A", "3.375 m"),
        part("Determine", "Find the number of the first rebound that is lower than 0.5 m.", 3, ["6 × 0.75^(n − 1) < 0.5 (1)", "n = 9: 6 × 0.75^8 = 0.60 m; n = 10: 6 × 0.75^9 = 0.45 m (1)", "10th rebound (1)"], "A", "10th rebound"),
        part("Calculate", "Find the total distance the ball travels before it comes to rest, assuming it keeps bouncing.", 3, ["Each rebound counts up and down: 8 + 2 × (6 + 4.5 + ...) (1)", "S∞ = 6/(1 − 0.75) = 24 (1)", "8 + 48 = 56 m (1)"], "A", "56 m")])
    # H6 reading challenge
    PP(S, "A-SET", SS, "HARD",
       "Zara takes on a reading challenge for a 1455-page fantasy series. She reads 5 pages on day 1 and then reads 3 more pages each day than the day before.",
       [part("Show", "Show that the total number of pages read after n days is S_n = n(3n + 7)/2.", 3, ["u_n = 5 + 3(n − 1) (1)", "S_n = n/2 (2 × 5 + 3(n − 1)) (1)", "= n(3n + 7)/2 (1)"], "A", "S_n = n(3n + 7)/2"),
        part("Show", "Show that she finishes the series on the day when 3n² + 7n − 2910 = 0.", 1, ["n(3n + 7)/2 = 1455 gives 3n² + 7n = 2910 (1)"], "A", "3n² + 7n − 2910 = 0"),
        part("Solve", "Solve the equation, giving the value of n that is possible.", 3, ["(n − 30)(3n + 97) = 0 (1)", "n = 30 or n = −97/3 (1)", "Reject the negative: n = 30 days (1)"], "A", "30 days"),
        part("Calculate", "Find the number of pages she reads on the last day.", 1, ["5 + 3 × 29 = 92 pages (1)"], "A", "92 pages")])
    # H7 balloon
    PP(S, "A-SET", CA, "HARD",
       "A hot-air balloon flight over Cappadocia is modelled by h = −t³ + 12t², where h is the height in metres above the launch site and t is the time in minutes, 0 ≤ t ≤ 12.",
       [part("Differentiate", "Find dh/dt.", 2, ["−3t² (1)", "+ 24t (1)"], "A", "−3t² + 24t"),
        part("Determine", "Find the maximum height reached.", 3, ["dh/dt = 0 so −3t(t − 8) = 0 (1)", "t = 8 (1)", "h = 256 m (1)"], "A", "256 m at t = 8"),
        part("Show", "Show that the balloon climbs fastest at t = 4 and state its greatest rate of climb.", 3, ["dh/dt = −3(t − 4)² + 48 (2)", "Maximum 48 m/min at t = 4 (1)"], "A", "48 m/min"),
        part("Evaluate", "Calculate the rate of change of height at t = 12 and comment on whether this is a realistic landing.", 2, ["dh/dt = −432 + 288 = −144 m/min (1)", "A descent of 144 m/min at touchdown is too fast for a safe landing, so the model is unrealistic near t = 12 (1)"], "C", "−144 m/min; unrealistic")])
    # H8 glasshouse roof
    PP(S, "A-SET", FG, "HARD",
       "The roof of a glasshouse in a botanical garden has a parabolic cross-section with its highest point at (6, 9). Its equation is y = a(x − 6)² + 9, where x and y are in metres. The roof meets the ground at the origin O.",
       [part("Show", "Show that a = −0.25.", 2, ["0 = a(0 − 6)² + 9 (1)", "36a = −9 so a = −0.25 (1)"], "A", "a = −0.25"),
        part("Show", "Show that the equation can be written y = −0.25x² + 3x.", 2, ["−0.25(x² − 12x + 36) + 9 (1)", "−0.25x² + 3x (1)"], "A", "y = −0.25x² + 3x"),
        part("Determine", "Find the values of x at which the roof is 5 m high and hence the width of the glasshouse at that height.", 3, ["−0.25(x − 6)² + 9 = 5 gives (x − 6)² = 16 (1)", "x = 2 or x = 10 (1)", "8 m (1)"], "A", "x = 2, 10; width 8 m"),
        part("State", "Write down where the roof meets the ground on the right.", 1, ["(12, 0) (1)"], "A", "(12, 0)")])
    # H9 sponsors
    X = lambda n: 4 + 2.5 * (n - 1); Y = lambda n: 2 ** (n - 1)
    cx = lambda n: sum(X(i) for i in range(1, n + 1)); cy = lambda n: sum(Y(i) for i in range(1, n + 1))
    dday = next(n for n in range(1, 20) if Y(n) > X(n)); cday = next(n for n in range(1, 20) if cy(n) > cx(n))
    PP(S, "A-SET", SS, "HARD",
       "Two sponsors support a 7-day sponsored reading event at a school in Wellington. Sponsor X gives $4 on day 1 and $2.50 more each day than the day before. Sponsor Y gives $1 on day 1 and doubles the amount each day.",
       [part("Determine", "Write down formulae for the amount given on day n by sponsor X and by sponsor Y.", 3, ["X: 4 + 2.5(n − 1) (1)", "= 2.5n + 1.5 (1)", "Y: 1 × 2^(n − 1) (1)"], "A", "X: 2.5n + 1.5; Y: 2^(n − 1)"),
        part("Determine", "Find the first day on which sponsor Y gives more than sponsor X on that day.", 2, [f"Day {dday - 1}: X = {X(dday - 1):g}, Y = {Y(dday - 1)} (1)", f"Day {dday}: X = {X(dday):g}, Y = {Y(dday)}, so day {dday} (1)"], "A", f"Day {dday}"),
        part("Calculate", "Find each sponsor's total after 7 days.", 3, [f"X: S_7 = 7/2 (8 + 15) (1)", f"X = ${cx(7):g} (1)", f"Y: 2^7 − 1 = ${cy(7)} (1)"], "A", f"X ${cx(7):g}; Y ${cy(7)}"),
        part("Determine", "Find the first day on which sponsor Y's running total exceeds sponsor X's running total.", 2, [f"Day {cday - 1}: X total {cx(cday - 1):g}, Y total {cy(cday - 1)} (1)", f"Day {cday}: X total {cx(cday):g}, Y total {cy(cday)}, so day {cday} (1)"], "A", f"Day {cday}")])
    # H10 store composite
    PP(S, "A-SET", FG, "HARD",
       "An online shop in Ljubljana applies a 20% discount, f(x) = 0.8x, and adds $5 delivery, g(x) = x + 5, to an item priced $x. The shop is deciding whether to apply the discount first or add delivery first.",
       [part("Determine", "Find gf(x) and fg(x).", 2, ["gf(x) = 0.8x + 5 (1)", "fg(x) = 0.8(x + 5) = 0.8x + 4 (1)"], "A", "gf = 0.8x + 5; fg = 0.8x + 4"),
        part("Show", "Show that the two orders always differ by $1, whatever the price.", 2, ["(0.8x + 5) − (0.8x + 4) (1)", "= 1, independent of x (1)"], "C", "Difference $1"),
        part("Select", "Select the order that is cheaper for the customer.  A: discount first (gf)   B: delivery first (fg).  Justify your choice.", 2, ["Selects B (1)", "In fg the discount also applies to the delivery charge, so the customer pays $1 less (1)"], "C", "B"),
        part("Determine", "Find (gf)⁻¹(x).", 2, ["y = 0.8x + 5 so x = (y − 5)/0.8 (1)", "(gf)⁻¹(x) = (x − 5)/0.8 (1)"], "A", "(x − 5)/0.8"),
        part("Calculate", "A customer pays $53 when discount is applied first. Find the original price of the item.", 1, ["(53 − 5)/0.8 = $60 (1)"], "A", "$60")])
    # H11 box cubic
    PP(S, "A-SET", FG, "HARD",
       "A gift-box maker in Kyoto produces boxes whose volume in cm³ is V = x³ − 3x² − 4x + 12, where x is a positive length in centimetres.",
       [part("Show", "Show that V = (x − 3)(x² − 4).", 2, ["Group: x²(x − 3) − 4(x − 3) (1)", "(x − 3)(x² − 4) (1)"], "A", "(x − 3)(x² − 4)"),
        part("Determine", "Hence write V as the product of three linear factors, which are the dimensions of the box.", 1, ["(x − 3)(x − 2)(x + 2) (1)"], "A", "(x − 3)(x − 2)(x + 2)"),
        part("Calculate", "Find the dimensions and the volume of the box when x = 5.", 2, ["2 cm by 3 cm by 7 cm (1)", "42 cm³ (1)"], "A", "2, 3, 7; 42 cm³"),
        part("Calculate", "Show that a box with x = 6 has volume 96 cm³.", 1, ["3 × 4 × 8 = 96 (1)"], "A", "96"),
        part("Explain", "Explain why x must be greater than 3 for a real box to exist.", 2, ["The factor (x − 3) is a length (1)", "If x ≤ 3 it is zero or negative, so the volume would be zero or a dimension negative (1)"], "C", "x − 3 > 0")])
    # H12 trail
    e = lambda x: 2 * x ** 3 - 9 * x ** 2 + 12 * x
    PP(S, "A-SET", CA, "HARD",
       "A trail over a pass in the Dolomites has elevation e hundred metres above its start at a horizontal distance x km along the trail. The elevation is modelled by e = 2x³ − 9x² + 12x for 0 ≤ x ≤ 3.",
       [part("Differentiate", "Find de/dx.", 2, ["6x² (1)", "−18x + 12 (1)"], "A", "6x² − 18x + 12"),
        part("Determine", "Find the values of x at which the gradient of the trail is zero.", 3, ["6(x² − 3x + 2) = 0 (1)", "6(x − 1)(x − 2) = 0 (1)", "x = 1 and x = 2 (1)"], "A", "x = 1, 2"),
        part("Calculate", "Find the elevation at each of these points.", 2, [f"e(1) = {e(1)} so 500 m (1)", f"e(2) = {e(2)} so 400 m (1)"], "A", "500 m and 400 m"),
        part("Justify", "Justify which stationary point is the top of the pass (local maximum).", 3, ["Gradient at x = 0 is 12 > 0, at x = 1.5 is −1.5 < 0 (1)", "So gradient changes + to − at x = 1 (1)", "Hence x = 1, e = 500 m is the local maximum (1)"], "C", "x = 1")])
    # H13 drones
    PP(S, "A-SET", FG, "HARD",
       "Two survey drones fly over a lake in Finland. On a map with x > 0 (in km), drone A follows the curve y = 12/x and drone B follows the straight line y = x + 4. The pilots want to know if the paths cross.",
       [part("Show", "Show that the paths cross where x² + 4x − 12 = 0.", 2, ["12/x = x + 4 (1)", "12 = x² + 4x so x² + 4x − 12 = 0 (1)"], "A", "x² + 4x − 12 = 0"),
        part("Solve", "Solve the equation.", 2, ["(x + 6)(x − 2) = 0 (1)", "x = −6 or x = 2 (1)"], "A", "x = 2, −6"),
        part("Determine", "Write down the coordinates of the crossing point on the map.", 1, ["(2, 6) (1)"], "A", "(2, 6)"),
        part("Explain", "Explain why the solution x = −6 is rejected.", 1, ["The map is only defined for x > 0 (1)"], "C", "x > 0"),
        part("State", "Write down the equations of the asymptotes of drone A's curve.", 2, ["x = 0 (1)", "y = 0 (1)"], "A", "x = 0, y = 0")])
    # H14 photocopy
    PP(S, "A-SET", SS, "HARD",
       "A copy shop in Wellington reduces a square poster of side 40 cm. Each copy of a copy is made at 80% of the side length of the previous version, so the side lengths 40, 32, 25.6, ... form a geometric sequence.",
       [part("Calculate", "Find the side length of the 3rd reduced copy.", 2, ["40 × 0.8³ (1)", "20.48 cm (1)"], "A", "20.48 cm"),
        part("Determine", "Find the smallest number of reductions after which the side is less than 10 cm.", 3, ["40 × 0.8^n < 10 so 0.8^n < 0.25 (1)", "n = 6: 10.49 cm; n = 7: 8.39 cm (1)", "7 reductions (1)"], "A", "7"),
        part("Show", "Show that the areas of the successive copies form a geometric sequence with common ratio 0.64.", 2, ["Area = (side)² so ratio is 0.8² (1)", "= 0.64 (1)"], "A", "0.64"),
        part("Calculate", "Find the area of the 4th reduced copy, to 1 decimal place.", 2, ["1600 × 0.64⁴ (1)", "268.4 cm² (1)"], "A", "268.4 cm²")])
    # H15 exponential transformations
    PP(S, "A-SET", FG, "HARD",
       "A graphing-app tutorial explores f(x) = 2^x. The tutorial then draws g(x) = 2^(x + 2) and h(x) = 2^(x + 2) − 5.",
       [part("Show", "Show that 2^(x + 2) = 4 × 2^x.", 2, ["2^(x + 2) = 2^x × 2² (1)", "= 4 × 2^x (1)"], "A", "4 × 2^x"),
        part("Explain", "Hence explain how a translation of the graph of f can have the same effect as a stretch.", 2, ["Translating 2 units left gives g(x) (1)", "This equals a vertical stretch of scale factor 4 of f (1)"], "C", "Left 2 = vertical stretch × 4"),
        part("Determine", "For y = h(x), write down the equation of the horizontal asymptote and find the y-intercept.", 3, ["Asymptote y = −5 (1)", "h(0) = 4 − 5 (1)", "y-intercept −1 (1)"], "A", "y = −5; −1"),
        part("Solve", "Find the x-intercept of y = h(x), correct to 2 decimal places.", 2, ["2^(x + 2) = 5 so x + 2 = log₂5 = 2.3219 (1)", "x = 0.32 (1)"], "A", "0.32")])
