import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
S = "Standard Mathematics"
IR = "identities and relationships"
PC = "personal and cultural expression"
def f(x, d=2): return f"{x:,.{d}f}".replace(",", "")

def build():
    # N1
    inc = 640
    PP(S, "D-REALLIFE", "Number", "EASY", global_context=IR, calc=True,
       context="The Haddad family spends $640 a month on groceries. They plan the spending in fractions: fruit and vegetables 1/4 of the money, meat and fish 3/10, bread and grains 1/8, and everything else is labelled 'other'. The parents want the children to understand how the family shares its resources.",
       parts=[
        part("Calculate", "Calculate the amount spent on fruit and vegetables.", 1, ["$160"], "D", "$160"),
        part("Calculate", "Calculate the amount spent on meat and fish.", 1, ["$192"], "D", "$192"),
        part("Calculate", "Find the fraction of the budget spent on 'other', and the amount in dollars.", 3, ["Total of other fractions = 10/40 + 12/40 + 5/40 = 27/40 (1)", "Other = 13/40 (1)", "13/40 × 640 = $208 (1)"], "D", "13/40; $208"),
        part("Calculate", "Prices rise by 6% next month. Calculate the budget needed to buy the same groceries.", 2, ["640 × 1.06 (1)", "$678.40 (1)"], "D", "$678.40"),
        part("Calculate", "The family keeps the budget at $640 and cuts only the 'other' spending to pay for the price rise. Calculate the percentage decrease in 'other' spending, to 1 decimal place.", 3, ["Extra needed = 678.40 − 640 = $38.40 (1)", "38.40 ÷ 208 × 100 (1)", "18.5% (1)"], "D", "18.5%"),
        part("Justify", "Maya says: 'Fruit and vegetables together with meat and fish take more than half of the budget.' Justify whether Maya is correct.", 3, ["Fruit/veg 25% and meat/fish 30% (1)", "Together 55% (1)", "55% > 50% so Maya is correct (1)"], "C", "Correct: 55%"),
        part("Write", "Write the ratio of the money spent on fruit and vegetables to the money spent on meat and fish in its simplest form.", 2, ["160 : 192 (1)", "5 : 6 (1)"], "D", "5 : 6"),
       ])
    # N2
    fab = 48*35; plu = 120*18; tot = fab+plu
    PP(S, "D-REALLIFE", "Number", "EASY", global_context=PC, calc=True,
       context="A samba school in Rio de Janeiro is preparing costumes for a carnival parade. It buys 48 m of sequinned fabric at 35 reais (BRL) per metre and 120 feather plumes at 18 reais each. The school's budget for these items is 3500 reais. The exchange rate is 1 US dollar (USD) = 5 reais.",
       parts=[
        part("Calculate", "Calculate the cost of the fabric.", 1, ["1680 reais"], "D", "1680 BRL"),
        part("Calculate", "Calculate the cost of the plumes.", 1, ["2160 reais"], "D", "2160 BRL"),
        part("Calculate", "Show that the total cost is more than the budget, and find by how much.", 3, ["1680 + 2160 = 3840 (1)", "3840 > 3500 (1)", "Over budget by 340 reais (1)"], "D", "340 BRL over"),
        part("Calculate", "Convert the total cost to US dollars.", 2, ["3840 ÷ 5 (1)", "768 USD (1)"], "D", "768 USD"),
        part("Calculate", "The plume supplier offers a 15% discount. Calculate the new total cost and state whether it is now within budget.", 3, ["Plumes: 2160 × 0.85 = 1836 (1)", "New total 3516 reais (1)", "3516 > 3500 so still over budget (1)"], "D", "3516 BRL; no"),
        part("Calculate", "The school reduces the fabric order by a whole number of metres to meet the budget. Find the least number of metres it must remove.", 3, ["Must save 16 reais (1)", "16 ÷ 35 = 0.457... (1)", "1 metre (1)"], "D", "1 m"),
        part("Show", "A sponsor donates 800 USD when the rate is 1 USD = 4.8 reais. Show that the donation exactly covers the original total cost of 3840 reais.", 2, ["800 × 4.8 (1)", "= 3840 reais (1)"], "D", "3840"),
        part("Suggest", "Suggest one reason why the school's final spending may differ from these calculations.", 2, ["Exchange rate may change / fees for converting money (1)", "Prices or supplier discounts may change (1)"], "C", "Rates or prices change"),
       ])
    # N3
    PP(S, "D-REALLIFE", "Number", "MEDIUM", global_context=IR, calc=True,
       context="The Rahman family has a shared phone plan for 5 people: 2 parents and 3 children. The plan costs $90 per month and includes 60 GB of data. The bill and the data are shared in the ratio 3 : 3 : 2 : 2 : 2 (each parent : each child).",
       parts=[
        part("Calculate", "Calculate how much one child pays each month.", 2, ["90 ÷ 12 = 7.50 (1)", "2 × 7.50 = $15 (1)"], "D", "$15"),
        part("Calculate", "Find the percentage of the bill paid by the two parents together.", 2, ["6/12 (1)", "50% (1)"], "D", "50%"),
        part("Calculate", "The price rises by 8%. Calculate the new monthly bill.", 2, ["90 × 1.08 (1)", "$97.20 (1)"], "D", "$97.20"),
        part("Calculate", "Calculate the amount of data allowed for one child.", 2, ["60 ÷ 12 × 2 (1)", "10 GB (1)"], "D", "10 GB"),
        part("Calculate", "In one month a child uses 13.5 GB. Find this as a percentage over the child's allowance.", 2, ["3.5 ÷ 10 (1)", "35% (1)"], "D", "35%"),
        part("Calculate", "Extra data costs $0.80 for each whole GB or part of a GB over the allowance. Calculate the extra charge for the child in part (e).", 3, ["3.5 GB over, charged as 4 GB (1)", "4 × 0.80 (1)", "$3.20 (1)"], "D", "$3.20"),
        part("Justify", "Another provider offers the same 60 GB for $1.55 per GB. Justify whether the family should change provider after the 8% price rise.", 3, ["Other provider: 60 × 1.55 = $93 (1)", "93 < 97.20 so cheaper by $4.20 per month (1)", "Yes, saving $50.40 per year (accept clear conclusion with figures) (1)"], "C", "Cheaper by $4.20/month"),
        part("Suggest", "Suggest one non-financial factor the family should consider before changing provider.", 2, ["Signal coverage / reliability / customer service / contract length (1)", "Link to family need e.g. children's use in rural area (1)"], "C", "Coverage"),
       ])
    # N4
    price = 840; dep = 0.15*price; tot1 = dep+12*62; cash = price*0.95
    loan = 798*1.06**2
    PP(S, "D-REALLIFE", "Number", "MEDIUM", global_context=PC, calc=True,
       context="Sana wants an electric guitar with a price of $840 to join a school band. Option 1: pay a 15% deposit, then 12 monthly payments of $62. Option 2: pay the full price in cash with a 5% discount. She has saved $500 and adds $35 each month.",
       parts=[
        part("Calculate", "Calculate the deposit for Option 1.", 1, ["$126"], "D", "$126"),
        part("Calculate", "Calculate the total Option 1 cost.", 3, ["12 × 62 = 744 (1)", "126 + 744 (1)", "$870 (1)"], "D", "$870"),
        part("Calculate", "Express the extra cost of Option 1 over the price of $840 as a percentage of $840, to 1 decimal place.", 2, ["30 ÷ 840 × 100 (1)", "3.6% (1)"], "D", "3.6%"),
        part("Calculate", "Calculate the cash price in Option 2.", 2, ["840 × 0.95 (1)", "$798 (1)"], "D", "$798"),
        part("Calculate", "Find how much more Option 1 costs than Option 2, as a percentage of Option 2, to 1 decimal place.", 2, ["72 ÷ 798 (1)", "9.0% (1)"], "D", "9.0%"),
        part("Calculate", "Find the smallest whole number of months before Sana can pay the cash price from her savings.", 3, ["Needs 798 − 500 = 298 (1)", "298 ÷ 35 = 8.51... (1)", "9 months (1)"], "D", "9 months"),
        part("Evaluate", "A bank offers a loan of $798 at 6% compound interest per year for 2 years. Calculate the total repaid and evaluate this against Option 1.", 4, ["798 × 1.06² (1)", "$896.63 (1)", "896.63 > 870 (1)", "Option 1 is cheaper than the loan by about $26.63 (1)"], "C", "$896.63; Option 1 cheaper"),
       ])
    # N5
    jun, sen, adu = 120, 72, 48
    inc = jun*80+sen*110+adu*150
    PP(S, "D-REALLIFE", "Number", "MEDIUM", global_context=IR, calc=True,
       context="A youth sports club has 240 members. The numbers of juniors, seniors and adults are in the ratio 5 : 3 : 2. The yearly fees are $80 for a junior, $110 for a senior and $150 for an adult. The club's yearly costs are $23 500.",
       parts=[
        part("Calculate", "Calculate the number of juniors, seniors and adults.", 3, ["240 ÷ 10 = 24 (1)", "Juniors 120, seniors 72 (1)", "Adults 48 (1)"], "D", "120, 72, 48"),
        part("Calculate", "Calculate the club's total yearly income from fees.", 3, ["120 × 80 = 9600 and 72 × 110 = 7920 (1)", "48 × 150 = 7200 (1)", "$24 720 (1)"], "D", "$24 720"),
        part("Calculate", "Fees rise by 5%. Calculate the new total yearly income.", 2, ["24 720 × 1.05 (1)", "$25 956 (1)"], "D", "$25 956"),
        part("Calculate", "Find the percentage of the original income that comes from juniors, to 1 decimal place.", 2, ["9600 ÷ 24 720 (1)", "38.8% (1)"], "D", "38.8%"),
        part("Calculate", "15 families each have two juniors, and the second junior in each family pays 20% less. Calculate the total income lost.", 3, ["20% of 80 = $16 (1)", "15 × 16 (1)", "$240 (1)"], "D", "$240"),
        part("Calculate", "Using the original fees and the family discount, calculate the club's profit as a percentage of its costs, to 1 decimal place.", 3, ["24 720 − 240 − 23 500 = 980 (1)", "980 ÷ 23 500 × 100 (1)", "4.2% (1)"], "D", "4.2%"),
        part("Suggest", "Suggest one reason why the club may not want to raise fees every year.", 2, ["Families may not afford it / members may leave (1)", "Club wants sport to stay accessible to all young people (1)"], "C", "Affordability"),
       ])
    # N6
    streams = 3.2e7; rate = 0.004; rev = streams*rate
    PP(S, "D-REALLIFE", "Number", "HARD", global_context=PC, calc=True,
       context="A four-member band releases a song that is streamed 3.2 × 10⁷ times in its first year. The streaming service pays $0.004 per stream. The record label keeps 70% of the income and the band receives the other 30%. The band members share their part in the ratio 5 : 3 : 2 : 2.",
       parts=[
        part("Calculate", "Calculate the total income from the streams. Give your answer in standard form.", 2, ["3.2 × 10⁷ × 0.004 = 128 000 (1)", "1.28 × 10⁵ dollars (1)"], "D", "1.28 × 10⁵"),
        part("Calculate", "Calculate the amount the band receives.", 2, ["0.30 × 128 000 (1)", "$38 400 (1)"], "D", "$38 400"),
        part("Calculate", "Calculate the amount received by each band member.", 3, ["38 400 ÷ 12 = 3200 (1)", "5 parts $16 000 and 3 parts $9600 (1)", "2 parts $6400 each (1)"], "D", "16 000; 9600; 6400; 6400"),
        part("Calculate", "Find the share of the original total income that the drummer, who has 2 parts, receives. Give your answer as a percentage.", 2, ["6400 ÷ 128 000 (1)", "5% (1)"], "D", "5%"),
        part("Show", "Next year the number of streams rises by 25% but the rate falls to $0.0032 per stream. Show that the total income does not change.", 3, ["3.2 × 10⁷ × 1.25 = 4.0 × 10⁷ (1)", "4.0 × 10⁷ × 0.0032 (1)", "= 128 000, the same (1)"], "D", "128 000"),
        part("Calculate", "At the rate of $0.0032 per stream, calculate the number of streams needed for the drummer to receive $10 000. Give your answer in standard form.", 3, ["Drummer receives 5% so total needed = 10 000 ÷ 0.05 = 200 000 (1)", "200 000 ÷ 0.0032 (1)", "6.25 × 10⁷ (1)"], "D", "6.25 × 10⁷"),
        part("Calculate", "Each stream lasts 3.5 minutes. Calculate the total listening time of the 3.2 × 10⁷ streams in years (1 year = 525 600 minutes), to 3 significant figures.", 3, ["3.2 × 10⁷ × 3.5 = 1.12 × 10⁸ minutes (1)", "1.12 × 10⁸ ÷ 525 600 (1)", "213 years (1)"], "D", "213 years"),
        part("Comment", "A critic claims: 'If streams rise by 25%, income rises by 25%.' Use your answer to part (e) to comment on this claim.", 2, ["Claim is not always true: income also depends on the rate per stream (1)", "In (e) streams rose 25% but income stayed the same (1)"], "C", "Not always true"),
       ])
    # N7
    a = 12000*1.045**6; b = 18000*1.03**6; sf = b-a
    extra = sf/1.045**6
    q = 12000*(1+0.045/4)**24
    PP(S, "D-REALLIFE", "Number", "HARD", global_context=IR, calc=True,
       context="The Chowdhury family wants to pay for a daughter's wedding in 6 years' time. They invest $12 000 at 4.5% compound interest per year. A similar wedding costs $18 000 today, and wedding costs are expected to rise by 3% each year.",
       parts=[
        part("Calculate", "Calculate the value of the investment after 6 years, to the nearest dollar.", 2, ["12 000 × 1.045⁶ (1)", f"${a:,.0f}".replace(",", " ") + " (1)"], "D", f"${a:,.0f}"),
        part("Calculate", "Calculate the expected cost of the wedding in 6 years, to the nearest dollar.", 2, ["18 000 × 1.03⁶ (1)", f"${b:,.0f}".replace(",", " ") + " (1)"], "D", f"${b:,.0f}"),
        part("Calculate", "Find the shortfall between the cost and the investment, using your rounded answers to (a) and (b).", 1, [f"${round(b)-round(a):,.0f}".replace(",", " ")], "D", f"${round(b)-round(a):,.0f}"),
        part("Calculate", "The family decides to add one extra lump sum to the investment now, so that it reaches the cost in 6 years. Calculate the size of this lump sum, to the nearest dollar.", 3, [f"Shortfall (1)", "Divide by 1.045⁶ (1)", f"${extra:,.0f}".replace(",", " ") + " (accept small rounding differences)(1)"], "D", f"${extra:,.0f}"),
        part("Calculate", "Find the least whole number of years for $12 000 at 4.5% compound interest to exceed $18 000.", 3, ["12 000 × 1.045ⁿ > 18 000 (1)", "n = 9 gives 17 838, n = 10 gives 18 636 (1)", "10 years (1)"], "D", "10 years"),
        part("Calculate", "The investment instead earns 4.5% per year compounded quarterly (1.125% per quarter). Calculate the value after 6 years, to the nearest dollar, and say whether it closes the shortfall.", 3, ["12 000 × 1.01125²⁴ (1)", f"${q:,.0f}".replace(",", " ") + " (1)", "Still below the wedding cost so shortfall remains (1)"], "D", f"${q:,.0f}; no"),
        part("Comment", "The family says: 'Our real growth after wedding cost inflation is 4.5% − 3% = 1.5% a year.' Comment on this statement.", 3, ["Real growth factor is 1.045 ÷ 1.03 (1)", "= 1.01456, about 1.46% (1)", "1.5% is a close but not exact approximation (1)"], "C", "About 1.46%"),
        part("Suggest", "Suggest one reason why this model may not predict the actual cost of the wedding.", 2, ["Inflation or interest rates may not stay constant (1)", "Guest numbers / plans of the family may change (1)"], "C", "Rates change"),
       ])
    # N8
    PP(S, "D-REALLIFE", "Number", "EASY", global_context=PC, calc=True,
       context="A family stall prepares Diwali gift boxes. Each box holds 6 sweets costing $0.45 each, 1 candle costing $1.20 and 1 decorated box costing $0.80. Each gift box is sold for $7.50. The family prepares 150 boxes for a cultural festival.",
       parts=[
        part("Calculate", "Calculate the cost of the sweets in one box.", 1, ["$2.70"], "D", "$2.70"),
        part("Calculate", "Calculate the total cost of making one box.", 1, ["$4.70"], "D", "$4.70"),
        part("Calculate", "Calculate the profit on one box.", 1, ["$2.80"], "D", "$2.80"),
        part("Calculate", "Calculate the profit if all 150 boxes are sold.", 1, ["$420"], "D", "$420"),
        part("Calculate", "Calculate the percentage profit on the cost of one box, to 1 decimal place.", 2, ["2.80 ÷ 4.70 × 100 (1)", "59.6% (1)"], "D", "59.6%"),
        part("Calculate", "Only 120 boxes sell at $7.50. The other 30 are sold at 40% off $7.50. Calculate the total profit from all 150 boxes.", 3, ["Discounted price 7.50 × 0.6 = $4.50 (1)", "Income 900 + 135 = 1035 (1)", "Profit 1035 − 705 = $330 (1)"], "D", "$330"),
        part("Justify", "The family says: 'If every box sells at $7.50 our profit is more than 60% of the cost.' Justify whether this is correct.", 3, ["Percentage profit is 59.6% (1)", "59.6% < 60% (1)", "So the family is not correct (1)"], "C", "No, 59.6%"),
        part("Calculate", "The price of sweets rises by 10%. Find the new cost of one box and the new profit percentage on cost, to 1 decimal place.", 3, ["Sweets 2.97 so cost 4.97 (1)", "Profit 7.50 − 4.97 = 2.53 (1)", "2.53 ÷ 4.97 = 50.9% (1)"], "D", "$4.97; 50.9%"),
       ])
    # N9
    PP(S, "D-REALLIFE", "Number", "HARD", global_context=IR, calc=True,
       context="A school's prom committee sells tickets online. The advertised ticket price of $34.56 includes an 8% service fee added to the base ticket price. A group of 6 or more people receives a 15% discount on the base price, before the fee is added. The hall costs $7800. In total 180 individual tickets and 12 group bookings of 8 people are sold.",
       parts=[
        part("Calculate", "Calculate the base ticket price before the service fee.", 2, ["34.56 ÷ 1.08 (1)", "$32.00 (1)"], "D", "$32.00"),
        part("Calculate", "Find the service fee in dollars on one individual ticket.", 1, ["$2.56"], "D", "$2.56"),
        part("Calculate", "Calculate the amount a group of 8 pays, including the fee, to the nearest cent.", 3, ["Discounted base 32 × 0.85 = 27.20 (1)", "27.20 × 1.08 (1)", "× 8 = $235.01 (1)"], "D", "$235.01"),
        part("Calculate", "Calculate the total paid by buyers for all the tickets sold.", 3, ["180 × 34.56 = 6220.80 (1)", "12 × 235.008 = 2820.10 (1)", "$9040.90 (1)"], "D", "$9040.90"),
        part("Calculate", "The committee only receives the base price paid, and not the service fee. Calculate the committee's profit after paying for the hall.", 4, ["Individuals 180 × 32 = 5760 (1)", "Groups 96 × 27.20 = 2611.20 (1)", "Income 8371.20 (1)", "Profit $571.20 (1)"], "D", "$571.20"),
        part("Justify", "A student says: 'A 15% discount and an 8% fee means the group saves only 7% compared with buying individual tickets.' Justify whether the student is correct.", 3, ["Group ticket is 0.85 × 32 × 1.08 (1)", "= 0.85 × 34.56, so the saving is 15% (1)", "The student is not correct (1)"], "C", "Not correct: 15%"),
        part("Suggest", "Suggest how the committee could make a larger profit, and justify your suggestion with one calculation.", 3, ["A valid suggestion, e.g. raise the base price by $1 (1)", "Calculation, e.g. 276 tickets × $1 = $276 extra (1)", "Links to profit effect and a possible drawback on sales (1)"], "C", "Valid suggestion with calculation"),
       ])
