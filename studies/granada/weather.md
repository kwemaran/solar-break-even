# Does the commercial recommendation survive a weather replay?

Run from the repository root with Python 3.9+ and IANA time zone data:

    curl -fL "$(python -c 'from weather_feasibility import URL; print(URL)')" -o granada-weather.json
    python weather_feasibility.py granada-weather.json
    python -m unittest

The [hourly PVGIS tool](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-tools/hourly-radiation_en) supplies weather-based PV estimates. We retrieved 26,304 consecutive hourly records for 2019–2021, including leap day. The API input was 1 kWp crystalline silicon, 20-degree slope, south-facing, free-standing, 14% system losses and calculated horizon near Granada. The response identified SARAH3 radiation and ERA5 meteorology. We approximate hourly kWh from each sampled power value multiplied by one hour. We convert UTC to Europe/Madrid for the load and tariff alignment. API response SHA-256 for this run: 5733785c16345a5bbae2bce9c3208770828c4cb440349a2cdf52d0eb60582a49.

Use the [published meter shapes and historical energy rates](README.md). Blend winter and summer profiles by calendar month, preserve the working-week pattern and scale each year's reconstructed load to the same annual meter total. Each weather year independently supplies a representative first year for the 20-year screen. Rates, financing, degradation and offer terms match the earlier replay. The cost shock raises only the upfront array price by 15%, holding offered payments fixed. The comparison changes the weather and the load interpolation together; differences with the previous study cannot be attributed to weather alone.

Choose the highest occupant NPV among offers for which every participant has nonnegative NPV. Base selections for all three weather years were the 20 kWp refrigeration PPA, 10 kWp administration lease and 30 kWp treatment lease. Under the higher installation cost, PPAs win at 10, 10 and 30 kWp respectively. For a separate landlord, roof rent can make community solar more attractive than the occupant's choice. Confirm eligibility and contract terms separately. These are sensitivity outcomes, not probabilities.

The annual load totals constrain the reconstruction; this is not an independent measurement of hourly demand, realized generation, savings, or actual contract performance. To validate savings, freeze assumptions before obtaining a full year of site imports, exports, PV generation and bills. Replay the real tariff at the billing interval, including demand charges; measure monthly forecast errors and whether the winning agreement changes using written offers.
