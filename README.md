# Solar Break-Even

When does a rooftop solar quote make economic sense for a school, care home, charity, business or public building? Start with an owner-funded purchase. Enter the quote, local utility rates and estimated generation. The calculator reports the largest upfront price justified by future savings, the lifetime surplus or shortfall in today's money, and the first year discounted savings cover the purchase.

## Try the prototype

From the repository directory:

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    streamlit run app.py

Run the model tests with python -m unittest. The calculator starts with hypothetical values. Selecting a currency changes the label only. Replace all monetary inputs together.

## How the estimate works

For each solar kWh used immediately, the building avoids the variable import charge. Exported kWh earn the export rate. Each year, reduce generation by the assumed degradation, subtract upkeep and discount the net cash flow to today. Add the grant and subtract the installed quote to obtain net present value. A positive result means the purchase clears the chosen real discount rate under those assumptions.

Estimate self-use by matching consumption and expected solar generation in each interval across a year. Sum the smaller of load and generation in each interval and divide by total generation. A school's holidays can matter even if its annual electricity use exceeds solar production. With bills alone, use the sensitivity table to see whether the decision changes across plausible shares.

## Research program

1. Pilot at a willing school or residential nonprofit. Collect a dated installer quote, tariff, expected AC production, a full year of load and any confirmed grant. Keep identifiable bills and meter files in private-data/.
2. Compare candidate array sizes against interval load, including closures. Report the best-size range under low and high yield, export compensation and replacement costs.
3. Reconstruct the site's pre-solar bills. Validate those bills and compare the forecast against an independent model such as [SAM](https://sam.nrel.gov/) before adding demand charges, time-of-use pricing or financing.
4. With permission, compare the forecast to post-installation production and bills. Publish anonymized assumptions, errors and cases where the recommendation changes. Evaluate backup power and social benefits separately.

The current prototype assumes constant real tariffs and upkeep, constant self-use share and zero terminal value. The horizon should reflect who owns the roof and receives the savings. The public website is a future release.

## How much electricity must the building use on site?

The default hypothetical quote breaks even at approximately 54.42% self-use. With flat rates, shifting one kWh from export to local use always changes savings by the same amount. The calculator evaluates the two endpoints and interpolates the crossing. If exports earn more than imports cost, the crossing is an upper limit. Equal tariffs make the result independent of self-use.

## Partner-financed installations

See the [shared-savings study](SHARED_SAVINGS.md), [editable monthly assumptions](examples/shared-contract.json) and [scenario results](results/shared-contract.csv) for the partner return, school savings and grant needed to make a deal work.

[International school and nonprofit cases](INTERNATIONAL.md) compare how PPAs, community loans and resilience projects performed and distinguish forecasts from completed repayments.

[Commercial rooftop case studies](COMMERCIAL.md) cover warehouses, factories, a shopping mall and a logistics hub across six countries, including how tenant meters and community subscribers change who benefits.

The calculator now compares a fixed equipment lease, on-site PPA and community solar. Review the [commercial assumptions and experiment](COMMERCIAL.md#run-the-commercial-calculator-experiment) and [participant results](results/commercial-agreements.csv).

[Historical meter and tariff replay in Granada](studies/granada/README.md) compares three agreements and three array sizes for warehouse refrigeration, administration and water treatment using published load profiles and bill-derived tariff periods.

[Hourly weather feasibility replay](studies/granada/weather.md) stress-tests the agreement rankings using three PVGIS weather years and a higher installation cost. [All 162 results](results/weather-feasibility.csv).

[Pololu first-year holdout](studies/pololu/README.md) checks a commercial owner's pre-installation assumptions against a year of reported generation and utility bills, and explains why those records alone cannot select a financing contract.

[Investor evidence and first paid pilot](pilot/README.md) includes a runnable school PPA billing example, competitor comparison, pricing experiment and validation gates.
