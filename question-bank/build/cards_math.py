DECKS = []

def deck(subject, title, cards):
    DECKS.append({"subject": subject, "title": title, "cards": [{"front": f, "back": b} for f, b in cards]})

STD_CORE = {
"Number": [
 ("How do you find a percentage increase?", "(new − old) ÷ old × 100. Multiplier method: ×(1 + p/100)."),
 ("How do you find a percentage decrease multiplier for a 15% fall?", "Multiply by 0.85 (1 − 0.15)."),
 ("What is a reverse percentage problem and how do you solve it?", "Given the final value after a % change; divide by the multiplier (e.g. after +20%, original = final ÷ 1.2)."),
 ("Write 0.00047 in standard form.", "4.7 × 10⁻⁴"),
 ("State the compound interest formula.", "A = P(1 + r/100)ⁿ"),
 ("What does a ratio of 3 : 5 mean for a total of 40?", "8 parts; 1 part = 5; shares are 15 and 25."),
 ("What are upper and lower bounds of 7.4 (to 1 d.p.)?", "Lower 7.35, upper 7.45 (exclusive)."),
 ("What is x⁰ ?", "1 (for x ≠ 0)"),
 ("Simplify aᵐ × aⁿ and aᵐ ÷ aⁿ.", "aᵐ⁺ⁿ and aᵐ⁻ⁿ"),
 ("What does a⁻ⁿ equal?", "1/aⁿ"),
 ("What does a^(1/2) equal? a^(1/3)?", "√a and ∛a"),
 ("Formula linking speed, distance and time?", "speed = distance ÷ time"),
 ("Formula for density?", "density = mass ÷ volume"),
],
"Algebra": [
 ("How do you expand (x + a)(x + b)?", "x² + (a + b)x + ab"),
 ("Factorise the difference of two squares a² − b².", "(a − b)(a + b)"),
 ("State the quadratic formula.", "x = (−b ± √(b² − 4ac)) / 2a"),
 ("What does the discriminant b² − 4ac tell you?", "> 0 two real roots; = 0 one repeated root; < 0 no real roots."),
 ("How do you complete the square for x² + bx + c?", "(x + b/2)² − (b/2)² + c"),
 ("What is the equation of a straight line?", "y = mx + c (m gradient, c y-intercept)"),
 ("Gradient between (x₁, y₁) and (x₂, y₂)?", "(y₂ − y₁) ÷ (x₂ − x₁)"),
 ("Gradient of a line perpendicular to gradient m?", "−1/m"),
 ("What is the nth term of an arithmetic sequence?", "a + (n − 1)d"),
 ("What is the nth term of a geometric sequence?", "a·rⁿ⁻¹"),
 ("How do you solve a linear inequality when multiplying by a negative?", "Reverse the inequality sign."),
 ("What does f⁻¹(x) mean?", "The inverse function, which reverses f; swap x and y and rearrange."),
 ("What does fg(x) mean?", "f(g(x)): apply g first, then f."),
 ("What is direct proportion?", "y = kx: y increases at a constant ratio with x."),
 ("What is inverse proportion?", "y = k/x: y decreases as x increases; xy is constant."),
],
"Geometry and trigonometry": [
 ("State Pythagoras' theorem.", "a² + b² = c² (c is the hypotenuse)."),
 ("What do SOH CAH TOA stand for?", "sin = opp/hyp, cos = adj/hyp, tan = opp/adj."),
 ("State the sine rule.", "a/sin A = b/sin B = c/sin C"),
 ("State the cosine rule.", "a² = b² + c² − 2bc cos A"),
 ("Area of a triangle using two sides and the included angle?", "½ab sin C"),
 ("Circumference and area of a circle?", "C = 2πr; A = πr²"),
 ("Arc length and sector area?", "θ/360 × 2πr; θ/360 × πr²"),
 ("Volume of a cylinder / cone / sphere?", "πr²h; ⅓πr²h; 4/3 πr³"),
 ("Curved surface area of a cone / sphere?", "πrl (l = slant height); 4πr²"),
 ("Angle sum of an n-sided polygon?", "(n − 2) × 180°"),
 ("Each exterior angle of a regular n-gon?", "360° ÷ n"),
 ("If lengths scale by k, what happens to area and volume?", "Area × k²; volume × k³."),
 ("State the angle in a semicircle theorem.", "The angle in a semicircle is 90°."),
 ("State the angle at the centre theorem.", "The angle at the centre is twice the angle at the circumference on the same arc."),
 ("What are the cyclic quadrilateral angles?", "Opposite angles sum to 180°."),
 ("What does a tangent make with the radius?", "90° at the point of contact."),
 ("Midpoint of (x₁, y₁) and (x₂, y₂)?", "((x₁ + x₂)/2, (y₁ + y₂)/2)"),
 ("Distance between two points?", "√((x₂ − x₁)² + (y₂ − y₁)²)"),
],
"Statistics and probability": [
 ("How do you calculate a mean from a frequency table?", "Σ(f × x) ÷ Σf"),
 ("What is the median?", "The middle value when data are ordered."),
 ("What is the interquartile range?", "Upper quartile − lower quartile (spread of the middle 50%)."),
 ("What does a positive correlation look like?", "As x increases, y increases; line of best fit slopes up."),
 ("What is P(A or B) for mutually exclusive events?", "P(A) + P(B)"),
 ("What is P(A and B) for independent events?", "P(A) × P(B)"),
 ("How do tree diagrams work?", "Multiply along branches; add the outcomes you want."),
 ("What is relative frequency?", "frequency of event ÷ total trials (estimates probability)."),
 ("What is P(not A)?", "1 − P(A)"),
 ("What is stratified sampling?", "Sampling in proportion to the size of each group in the population."),
 ("Why is extrapolation unreliable?", "The relationship may not continue outside the data range."),
],
}
for t, c in STD_CORE.items():
    deck("Standard Mathematics", t, c)

EXT_EXTRA = {
"Number": [
 ("How do you rationalise 1/√a?", "Multiply top and bottom by √a: √a / a."),
 ("State the log laws.", "log a + log b = log(ab); log a − log b = log(a/b); n log a = log(aⁿ)."),
 ("How do you solve aˣ = b?", "Take logs: x = log b ÷ log a."),
 ("What does log_a b mean?", "The power you raise a to in order to get b."),
 ("What is log_a a?", "1"),
],
"Algebra": [
 ("How do you find an inverse function?", "Write y = f(x), swap x and y, then rearrange for y."),
 ("State the sum of an arithmetic series.", "Sₙ = n/2 (2a + (n − 1)d)"),
 ("State the sum of a geometric series.", "Sₙ = a(rⁿ − 1)/(r − 1)"),
 ("What is the vertex form of a quadratic?", "y = a(x − h)² + k with vertex (h, k)."),
 ("How do transformations f(x) + a, f(x + a), −f(x) and f(−x) act?", "Up a; left a; reflect in x-axis; reflect in y-axis."),
 ("What does the graph of y = 1/x look like?", "Two curves (hyperbola) with asymptotes x = 0 and y = 0."),
 ("How do exponential graphs y = aˣ behave?", "Pass through (0, 1); grow fast for a > 1; asymptote y = 0."),
],
"Geometry and trigonometry": [
 ("What are exact values for sin 30°, cos 60°, tan 45°?", "1/2, 1/2, 1"),
 ("State sin²x + cos²x.", "1"),
 ("What is tan x in terms of sin and cos?", "sin x ÷ cos x"),
 ("What is the amplitude and period of y = a sin(bx)?", "Amplitude |a|; period 360°/b."),
 ("How do you find the magnitude of a vector (a, b)?", "√(a² + b²)"),
 ("What does it mean if two vectors are parallel?", "One is a scalar multiple of the other."),
 ("How do you find the angle between a line and a plane in a cuboid?", "Use right-angled triangles: the height and the projection of the line on the base."),
],
"Statistics and probability": [
 ("How do you calculate frequency density?", "frequency ÷ class width"),
 ("What does the height of a histogram bar show?", "Frequency density (area = frequency)."),
 ("How do you identify an outlier using the IQR?", "Beyond Q1 − 1.5×IQR or Q3 + 1.5×IQR."),
 ("What is conditional probability P(A | B)?", "P(A ∩ B) ÷ P(B)"),
 ("How do you know if events are independent?", "P(A ∩ B) = P(A) × P(B)."),
],
}
for t, c in STD_CORE.items():
    deck("Extended Mathematics", t, c)
for t, c in EXT_EXTRA.items():
    deck("Extended Mathematics", t + " (extended)", c)
