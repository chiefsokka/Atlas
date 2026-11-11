from pp2_s_d2_lib import *

# 5 Toronto-Reykjavik
dist = 4320; ft = 5 + 20/60; gs = dist/ft; wind = gs - 750; back = dist/(750-wind)
Q("Number", "EASY",
 "In winter, Toronto uses UTC−5 and Reykjavik uses UTC+0. A flight leaves Toronto at 21:40 local time and takes 5 hours 20 minutes. The flight distance is 4320 km. The aircraft flies at an air speed of 750 km/h and the jet stream gives it a tailwind on this westbound-to-eastbound route.",
 [P("State", "State the time difference between Reykjavik and Toronto, in hours, and say which city is ahead.", 2, ["5 hours (1)", "Reykjavik is ahead of Toronto (1)"], "5 hours, Reykjavik ahead"),
  P("Calculate", "Calculate the local time in Reykjavik when the flight lands.", 2, ["21:40 + 5 h 20 min = 03:00 Toronto time (1)", "Add 5 hours: 08:00 Reykjavik time (1)"], "08:00"),
  P("Calculate", "Calculate the average ground speed of the flight, in km/h.", 2, ["4320 ÷ 5.333... (1)", "810 km/h (1)"], "810 km/h"),
  P("Calculate", "Find the speed of the tailwind.", 1, ["810 − 750 = 60 km/h (1)"], "60 km/h"),
  P("Calculate", "On the return flight the same wind is a headwind. Calculate the flight time for the return flight, in hours and minutes.", 3, ["Ground speed 750 − 60 = 690 km/h (1)", "4320 ÷ 690 = 6.26 h (1)", "6 h 16 min (1)"], "6 h 16 min"),
  C("Justify", "A passenger says, \"The wind is only 8% of the air speed, so the return flight will take only about 8% longer.\" Justify whether this is correct.", 3, ["Return time ÷ outward time = 6.26 ÷ 5.33 (1)", "= 1.174, an increase of about 17% (1)", "17% is much more than 8%, so the passenger is not correct (1)"], "Not correct, 17%"),
  P("Determine", "A friend in Reykjavik wants to phone the passenger at 07:00 Reykjavik time. Write down the time in Toronto.", 2, ["07:00 − 5 hours (1)", "02:00 (1)"], "02:00")])

# 6 Copenhagen cycle superhighway
Q("Algebra", "EASY",
 "Copenhagen plans a new cycle superhighway. The cost of building a lane of length d kilometres is 6 million Danish kroner (DKK) for site preparation plus 2.4 million DKK for each kilometre. The city budget is 40 million DKK. There are currently 52 000 daily trips on the route corridor and 38% of them are by bike.",
 [P("Write", "Write an expression for the total cost, C million DKK, of a lane of length d km.", 1, ["C = 6 + 2.4d (1)"], "C = 6 + 2.4d"),
  P("Calculate", "Calculate the cost of a 9 km lane.", 2, ["6 + 2.4 × 9 (1)", "27.6 million DKK (1)"], "27.6 million DKK"),
  P("Calculate", "Find the greatest whole number of kilometres of lane that can be built within the 40 million DKK budget.", 3, ["6 + 2.4d ≤ 40 (1)", "d ≤ 14.17 (1)", "14 km (1)"], "14 km"),
  P("State", "State what the number 2.4 represents in the cost expression.", 2, ["The cost per kilometre (1)", "2.4 million DKK for each extra km (1)"], "Cost per km"),
  P("Calculate", "After the lane opens, the share of trips by bike is expected to rise by 5 percentage points. Calculate the number of daily bike trips before and after.", 3, ["Before 0.38 × 52 000 = 19 760 (1)", "After 0.43 × 52 000 (1)", "22 360 (1)"], "19 760 and 22 360"),
  C("Justify", "The preferred route is 13.6 km long. Justify whether it can be built within the budget.", 2, ["Cost 6 + 2.4 × 13.6 = 38.64 million (1)", "38.64 < 40, so it is affordable (1)"], "Yes, 38.64 million"),
  C("Suggest", "Suggest one reason why the real cost per kilometre may not be constant.", 2, ["Different terrain / bridges / land purchase in some sections (1)", "Which would make some kilometres cost more than others (1)"], "Varies with terrain")])

# 7 Ethiopian calendar
Q("Number", "EASY",
 "The Ethiopian calendar has 12 months of 30 days each, followed by a short 13th month, Pagume, of 5 days (6 days in a leap year). The Ethiopian New Year, 1 Meskerem, falls on 11 September in the Gregorian calendar. The year 2017 in the Ethiopian calendar began on 11 September 2024.",
 [P("Calculate", "Calculate the number of days in the first 12 months of an Ethiopian year.", 1, ["12 × 30 = 360 (1)"], "360"),
  P("State", "Write down the number of days in an Ethiopian leap year.", 1, ["366 (1)"], "366"),
  P("Calculate", "Month 5 is Tir. Find the day number of the year for 15 Tir (day 1 of the year is 1 Meskerem).", 2, ["4 × 30 = 120 days in months 1 to 4 (1)", "120 + 15 = 135 (1)"], "135"),
  P("Calculate", "Calculate the number of days from 10 Yekatit (month 6) to 25 Megabit (month 7) in the same year.", 2, ["Days remaining in month 6: 20 (1)", "20 + 25 = 45 days (1)"], "45 days"),
  P("Calculate", "Calculate the length of Pagume as a percentage of a 365-day year, to 2 decimal places.", 2, ["5 ÷ 365 × 100 (1)", "1.37% (1)"], "1.37%"),
  C("Justify", "A friend says, \"The Ethiopian year is always exactly 7 years behind the Gregorian year.\" Use the information in the stem to justify whether this is correct.", 3, ["10 September 2024 is in Gregorian year 2024 (1)", "It is in Ethiopian year 2016, which is 8 years behind (1)", "So the difference is 8 years before 11 September and 7 years after: the claim is not correct (1)"], "Not correct"),
  P("Calculate", "Every 4 years there is one leap year. Calculate the mean length of an Ethiopian year over a 4-year cycle (3 years of 365 days and 1 year of 366 days).", 2, ["(3 × 365 + 366) ÷ 4 (1)", "365.25 days (1)"], "365.25 days"),
  C("Calculate", "The mean length of a Gregorian year is 365.2425 days. Calculate how many days the two calendars drift apart over 400 years.", 2, ["365.25 − 365.2425 = 0.0075 days per year (1)", "× 400 = 3 days (1)"], "3 days")])

# 8 GPS
R = 6371; h = 20200; r = R + h; circ = 2*math.pi*r; T_ = 11.97; v = circ/T_; tsig = h*1000/3e8
Q("Number", "EASY",
 "A GPS satellite orbits Earth in a circle at a height of 20 200 km above the surface. The radius of Earth is 6371 km. Radio signals travel at 3.0 × 10⁸ m/s. The satellite completes one orbit in 11.97 hours.",
 [P("Calculate", "Write the height of the satellite in metres, in standard form.", 2, ["20 200 km = 20 200 000 m (1)", "2.02 × 10⁷ m (1)"], "2.02 × 10⁷ m"),
  P("Calculate", "Calculate the time a signal takes to travel from the satellite to a receiver directly below it. Give your answer in seconds to 3 significant figures.", 2, ["2.02 × 10⁷ ÷ 3.0 × 10⁸ (1)", "0.0673 s (1)"], "0.0673 s"),
  P("Calculate", "Calculate the radius of the satellite's orbit, measured from the centre of Earth.", 1, ["6371 + 20 200 = 26 571 km (1)"], "26 571 km"),
  P("Calculate", "Calculate the length of one orbit, to 3 significant figures.", 2, ["2π × 26 571 (1)", "1.67 × 10⁵ km (1)"], "1.67 × 10⁵ km"),
  P("Calculate", "Calculate the speed of the satellite in km/h, to 3 significant figures.", 2, [f"{circ:.0f} ÷ 11.97 (1)", f"{sf(v)} km/h (1)"], f"{sf(v)} km/h"),
  P("Calculate", "Calculate how many orbits the satellite completes in 24 hours, to 1 decimal place, and state the number of complete orbits.", 2, [f"24 ÷ 11.97 = {24/T_:.1f} (1)", "2 complete orbits (1)"], f"{24/T_:.1f}; 2 complete"),
  P("Calculate", "The receiver clock has a timing error of 1 microsecond (1 × 10⁻⁶ s). Calculate the distance error this causes.", 2, ["3.0 × 10⁸ × 1 × 10⁻⁶ (1)", "300 m (1)"], "300 m"),
  C("Justify", "A map app needs a position accurate to within 5 m. Justify whether a timing error of 1 microsecond is acceptable.", 2, ["Distance error 300 m is much greater than 5 m (1)", "So the error is not acceptable (1)"], "Not acceptable")])
