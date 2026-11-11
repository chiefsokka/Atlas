import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
S = "Extended Mathematics"
FG = "Functions and graphs"; SS = "Sequences and series"; CA = "Calculus"

def run():
    # E1 linear + inverse
    PP(S, "A-SET", FG, "EASY",
       "In a nursery in Kerala, a bamboo shoot is 18 cm tall when first measured and then grows at a steady 7.5 cm per day. Its height h cm after d days is modelled by h = 18 + 7.5d.",
       [part("Select", "Select the description of the graph of h against d.  A: straight line through (0, 18) with gradient 7.5   B: straight line through (18, 0) with gradient 7.5   C: curve that rises more steeply each day   D: straight line through (0, 0) with gradient 18.  Justify your choice.", 2,
             ["Selects A (1)", "At d = 0, h = 18 so the line passes through (0, 18); constant growth gives a straight line of gradient 7.5 (1)"], "C", "A"),
        part("Complete", "Complete the table.  d: 0, 4, 10   h: 18, ?, ?", 2, ["h = 48 when d = 4 (1)", "h = 93 when d = 10 (1)"], "A", "48 and 93"),
        part("State", "State what the number 7.5 represents in this model.", 1, ["Growth rate: the shoot grows 7.5 cm each day (1)"], "A", "7.5 cm per day"),
        part("Calculate", "Find the number of days for the shoot to reach 123 cm.", 2, ["7.5d = 105 (1)", "d = 14 days (1)"], "A", "14 days"),
        part("Rearrange", "Rearrange the formula to make d the subject.", 2, ["h − 18 = 7.5d (1)", "d = (h − 18)/7.5 (1)"], "A", "d = (h − 18)/7.5")])
    # E2 AP trail markers
    PP(S, "A-SET", SS, "EASY",
       "Stone markers along a trail in the Tatra Mountains show the distance from the trailhead. The first three markers read 120 m, 135 m and 150 m, and the readings continue in the same pattern.",
       [part("State", "Write down the common difference of this sequence.", 1, ["15 (1)"], "A", "15"),
        part("Select", "Select the formula for the reading u_n on marker n.  A: u_n = 15n + 120   B: u_n = 15n + 105   C: u_n = 120n + 15   D: u_n = 105n + 15.  Justify your choice.", 3,
             ["Selects B (1)", "u_1 = 15 + 105 = 120 (1)", "u_2 = 135, so common difference 15 matches (1)"], "C", "B: u_n = 15n + 105"),
        part("Calculate", "Find the reading on marker 20.", 1, ["u_20 = 15 × 20 + 105 = 405 m (1)"], "A", "405 m"),
        part("Calculate", "A mountain hut stands at 600 m. Find which marker is at the hut.", 2, ["15n + 105 = 600 (1)", "n = 33 (1)"], "A", "Marker 33")])
    # E3 GP rumour
    PP(S, "A-SET", SS, "EASY",
       "A rumour about a school holiday spreads through a village messaging group in Dhaka. On day 1 it is seen by 3 people. Each day the number of people who see it for the first time is three times the number on the previous day.",
       [part("Complete", "Write down the number of new people on day 2 and on day 3.", 2, ["9 (1)", "27 (1)"], "A", "9 and 27"),
        part("State", "State the common ratio of the sequence.", 1, ["3 (1)"], "A", "3"),
        part("Calculate", "Find the number of new people on day 6.", 2, ["3 × 3^5 or 3^6 (1)", "729 (1)"], "A", "729"),
        part("Determine", "Find the first day on which more than 1000 people see the rumour for the first time.", 2, ["Day 6 gives 729 < 1000 (1)", "Day 7 gives 2187 > 1000, so day 7 (1)"], "A", "Day 7")])
    # E4 quadratic factorised fountain
    PP(S, "A-SET", FG, "EASY",
       "A decorative water jet in a botanical garden in Kunming follows the path h = −(x − 2)(x − 8), where h is the height in metres above the pool surface and x is the horizontal distance in metres from the nozzle.",
       [part("State", "Write down the two values of x where the water is at pool level (h = 0).", 1, ["x = 2 and x = 8 (1)"], "A", "2 and 8"),
        part("Determine", "Find the equation of the axis of symmetry of the path.", 2, ["Midpoint of 2 and 8 (1)", "x = 5 (1)"], "A", "x = 5"),
        part("Calculate", "Find the maximum height of the jet.", 2, ["h = −(5 − 2)(5 − 8) (1)", "9 m (1)"], "A", "9 m"),
        part("Write", "Write the equation of the path in the form h = −(x − p)² + q.", 2, ["p = 5 (1)", "h = −(x − 5)² + 9 (1)"], "A", "h = −(x − 5)² + 9")])
    # E5 transformations of cubic, game dev
    PP(S, "A-SET", FG, "EASY",
       "A game developer draws a ramp using the curve y = f(x) = x³. The point P(2, 8) lies on the curve. The developer then creates new ramps g(x) = f(x) + 4, h(x) = −f(x) and k(x) = f(x − 3).",
       [part("Select", "Select the transformation that maps y = f(x) onto y = g(x).  A: translation 4 units right   B: translation 4 units up   C: reflection in the x-axis   D: translation 4 units down.  Justify your choice.", 2,
             ["Selects B (1)", "Adding 4 to every output moves each point up by 4 (1)"], "C", "B"),
        part("Describe", "Describe fully the transformation that maps y = f(x) onto y = h(x).", 1, ["Reflection in the x-axis (1)"], "A", "Reflection in the x-axis"),
        part("Determine", "Write down the coordinates of the image of P under the transformation to g(x).", 1, ["(2, 12) (1)"], "A", "(2, 12)"),
        part("Determine", "Write down the coordinates of the image of P under the transformation to k(x).", 2, ["Translation 3 units right (1)", "(5, 8) (1)"], "A", "(5, 8)")])
    # E6 composite currency
    PP(S, "A-SET", FG, "EASY",
       "A traveller exchanges US dollars (x) for Japanese yen at a kiosk using f(x) = 130x. The kiosk then takes a fixed fee of 500 yen using g(y) = y − 500.",
       [part("Calculate", "Find gf(40), the number of yen received after the fee when exchanging $40.", 2, ["f(40) = 5200 (1)", "g(5200) = 4700 yen (1)"], "A", "4700 yen"),
        part("Determine", "Find an expression for gf(x).", 1, ["gf(x) = 130x − 500 (1)"], "A", "130x − 500"),
        part("Calculate", "Find the number of dollars needed to receive 6000 yen after the fee.", 2, ["130x − 500 = 6000 (1)", "x = 50 dollars (1)"], "A", "$50"),
        part("Explain", "Explain why the traveller cannot use gf(x) to find the yen received for $3.", 1, ["130 × 3 = 390 < 500, so the fee exceeds the amount and gf(3) is negative (1)"], "C", "gf(3) = −110, negative")])
    # E7 inverse secret code
    PP(S, "A-SET", FG, "EASY",
       "Members of a secret-code club encode a whole number x by multiplying it by 3 and then subtracting 5. This is written f(x) = 3x − 5.",
       [part("Calculate", "Find the coded form of 7.", 1, ["f(7) = 16 (1)"], "A", "16"),
        part("Determine", "Find the inverse function f⁻¹(x).", 2, ["y = 3x − 5, so x = (y + 5)/3 (1)", "f⁻¹(x) = (x + 5)/3 (1)"], "A", "f⁻¹(x) = (x + 5)/3"),
        part("Calculate", "A coded message reads 22. Decode it.", 1, ["f⁻¹(22) = 27/3 = 9 (1)"], "A", "9"),
        part("Select", "Select the true statement.  A: f⁻¹(f(x)) = x   B: f⁻¹(f(x)) = 3x − 5   C: f⁻¹(f(x)) = 1/f(x)   D: f⁻¹(f(x)) = 0.  Justify your choice.", 2,
             ["Selects A (1)", "An inverse function undoes the original, returning the input (1)"], "C", "A")])
    # E8 exponential decay tea
    T5 = 20 + 60 * 0.9 ** 5
    PP(S, "A-SET", FG, "EASY",
       "A cup of tea is poured at 80 °C in a room at 20 °C. Its temperature T °C after t minutes is modelled by T = 20 + 60 × 0.9^t.",
       [part("Verify", "Show that the model gives T = 80 when t = 0.", 1, ["20 + 60 × 1 = 80 (1)"], "A", "80"),
        part("Calculate", "Find the temperature after 5 minutes, correct to 1 decimal place.", 2, ["20 + 60 × 0.9^5 (1)", f"{T5:.1f} °C (1)"], "A", f"{T5:.1f} °C"),
        part("State", "Write down the equation of the horizontal asymptote of the graph of T against t.", 1, ["T = 20 (1)"], "A", "T = 20"),
        part("Explain", "Explain what the asymptote means for the tea.", 2, ["The tea cools towards room temperature (1)", "It never falls below 20 °C in this model (1)"], "C", "Tea approaches room temperature")])
    # E9 reciprocal cycling
    PP(S, "A-SET", FG, "EASY",
       "A cyclist rides a 60 km stage of a tour across the Netherlands at a constant speed v km/h. The time taken is t = 60/v hours.",
       [part("Complete", "Complete the table.  v: 10, 20, 30   t: ?, ?, ?", 2, ["6 and 3 (1)", "2 (1)"], "A", "6, 3, 2"),
        part("Calculate", "Find the speed needed to complete the stage in 2.5 hours.", 2, ["60/v = 2.5 (1)", "v = 24 km/h (1)"], "A", "24 km/h"),
        part("Select", "Select the shape of the graph of t against v for v > 0.  A: straight line   B: parabola   C: curve decreasing and approaching the v-axis   D: curve increasing and approaching the t-axis.  Justify your choice.", 2,
             ["Selects C (1)", "As v increases the time falls but never reaches 0 (1)"], "C", "C")])
    # E10 cubic
    PP(S, "A-SET", FG, "EASY",
       "A designer sketches the middle section of a roller coaster using the cubic y = x³ − 4x, where x and y are measured in tens of metres.",
       [part("Determine", "Factorise x³ − 4x fully and hence write down the three x-intercepts.", 3, ["x(x² − 4) (1)", "x(x − 2)(x + 2) (1)", "x = −2, 0, 2 (1)"], "A", "x = −2, 0, 2"),
        part("Calculate", "Find the value of y when x = 1.", 1, ["1 − 4 = −3 (1)"], "A", "−3"),
        part("Select", "Select the end behaviour of the curve.  A: falls on the left, rises on the right   B: rises on both sides   C: rises on the left, falls on the right   D: falls on both sides.  Justify your choice.", 2,
             ["Selects A (1)", "The x³ term has positive coefficient: y is large and positive for large x, large and negative for very negative x (1)"], "C", "A")])
    # E11 AP prizes
    PP(S, "A-SET", SS, "EASY",
       "A chess tournament in Reykjavik pays prizes of $500 for first place, $450 for second place, $400 for third place and so on, falling by the same amount each place.",
       [part("State", "State the common difference.", 1, ["−50 (1)"], "A", "−50"),
        part("Determine", "Find an expression for the prize u_n for place n.", 2, ["u_n = 500 + (n − 1)(−50) (1)", "u_n = 550 − 50n (1)"], "A", "550 − 50n"),
        part("Determine", "Find the last place that wins a prize greater than $0.", 2, ["550 − 50n > 0 so n < 11 (1)", "10th place (1)"], "A", "10th place"),
        part("Calculate", "Find the total prize money paid to the first 8 places.", 2, ["S_8 = 8/2 (500 + 150) (1)", "$2600 (1)"], "A", "$2600")])
    # E12 calculus average rate
    d = lambda t: 0.5 * t * t + 3 * t
    avg = (d(6) - d(2)) / 4
    PP(S, "A-SET", CA, "EASY",
       "During a storm in Zermatt, the depth of snow d cm on a measuring post is modelled by d = 0.5t² + 3t, where t is the time in hours after the snowfall began.",
       [part("Calculate", "Find the depth of snow after 2 hours and after 6 hours.", 2, ["d(2) = 8 cm (1)", "d(6) = 36 cm (1)"], "A", "8 cm and 36 cm"),
        part("Calculate", "Find the average rate of snowfall between t = 2 and t = 6.", 2, ["(36 − 8)/4 (1)", f"{avg:g} cm per hour (1)"], "A", f"{avg:g} cm/h"),
        part("Determine", "Differentiate d with respect to t and find the instantaneous rate of snowfall when t = 5.", 3, ["dd/dt = t + 3 (2)", "8 cm per hour (1)"], "A", "8 cm/h")])
    # E13 quadratic equation garden
    PP(S, "A-SET", "Algebra" if False else FG, "EASY",
       "A school in Nairobi plans a rectangular vegetable bed. The width is x metres and the length is 3 metres more than the width. The area of the bed must be 54 m².",
       [part("Show", "Show that x² + 3x − 54 = 0.", 2, ["Area = x(x + 3) (1)", "x² + 3x = 54 so x² + 3x − 54 = 0 (1)"], "A", "x(x + 3) = 54"),
        part("Solve", "Solve the equation by factorising.", 2, ["(x + 9)(x − 6) = 0 (1)", "x = −9 or x = 6 (1)"], "A", "x = 6 (or −9)"),
        part("Calculate", "State the perimeter of the bed, giving a reason for rejecting one solution.", 3, ["Reject x = −9 since a length cannot be negative (1)", "Width 6, length 9 (1)", "Perimeter 30 m (1)"], "C", "30 m")])
    # E14 GP tournament
    PP(S, "A-SET", SS, "EASY",
       "A padel knockout tournament starts with 128 players. In each round half of the players are eliminated, so the numbers of players at the start of each round form a sequence 128, 64, 32, ... .",
       [part("State", "Write down the common ratio.", 1, ["1/2 or 0.5 (1)"], "A", "0.5"),
        part("Calculate", "Find the number of players at the start of round 5.", 2, ["128 × (1/2)^4 (1)", "8 (1)"], "A", "8"),
        part("Determine", "Find the number of rounds needed until one winner remains.", 2, ["128 × 0.5^(n − 1) = 1 so 2^7 = 2^(n − 1) (1)", "n = 8 rounds (1)"], "A", "8 rounds"),
        part("Calculate", "Each match eliminates exactly one player. Find the total number of matches played.", 1, ["127 (1)"], "A", "127")])
    # E15 parabolic dish
    PP(S, "A-SET", FG, "EASY",
       "The cross-section of a small satellite dish at a research station in Svalbard is modelled by y = 0.25x², where x and y are in centimetres and the vertex is at the origin.",
       [part("Complete", "Complete the table.  x: −4, 0, 6   y: ?, ?, ?", 2, ["4 and 0 (1)", "9 (1)"], "A", "4, 0, 9"),
        part("Calculate", "Find the width of the dish at the height y = 16.", 2, ["0.25x² = 16 so x = ±8 (1)", "16 cm (1)"], "A", "16 cm"),
        part("Select", "Select the line of symmetry.  A: y = 0   B: x = 0   C: x = 0.25   D: y = x.  Justify your choice.", 2,
             ["Selects B (1)", "Replacing x by −x gives the same y, so the graph is a mirror image in the y-axis (1)"], "C", "B")])
