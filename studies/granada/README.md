# Replaying historical loads and tariffs in Granada

The source is [Economic Optimization of the Energy Supply for a Logistics Center Considering Variable-Rate Energy Tariffs and Integration of Photovoltaics (2019)](https://doi.org/10.3390/app9214711), published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The CSV adapts Figure 6 by digitizing and interpolating its charts. Treat it as approximate. The facility includes several separately contracted meters. We analyze the warehouse refrigeration circuit, administration building and wastewater treatment meter individually. The refrigeration result excludes warehouse lighting.

**Observed inputs.** Figure 3 reports 649.8 MWh across the site; multiplying by its rounded meter shares gives approximate annual consumption. Figure 6 shows January and July hourly profiles. Figure 5 gives the site's historical Endesa 3.0A energy prices from 2017 bills: EUR 0.109321/kWh 13:00–23:00, 0.059067 01:00–07:00 and 0.086337 otherwise. No demand savings are credited, since a reduction in billed capacity is unverified.

**Reconstruction.** Use each of the two weeks equally, rescale the resulting annual demand to Figure 3, and match solar and load within each hour before assigning retail value. Grid lines obscure day boundaries and some bars are indistinct: 85 of 1,008 points use neighbor interpolation or the nearest endpoint. The full raw meter year and invoices were unavailable to this replay. The smooth production profile assumes 1,500 annual kWh per kWp and illustrative winter/summer daylight windows. Smoothing can overestimate coincident use. Annual-average sunlight, two sampled weeks, and a constant lifetime self-use share limit precision.

**Offer assumptions, all in real EUR.** Compare 10, 20 and 30 kWp over 20 years at 5% real discount and 0.5% annual production decline. Choose the highest occupant NPV among tested offers with nonnegative developer and other participant NPVs. Assumed cost is 1,000/kWp, upkeep 12/kWp/year, equipment lease 100/kWp/year, PPA 0.082/on-site kWh, export 0.03/kWh, no grants. Community solar assumes 90% allocation, 0.10/kWh subscriber credit, 0.09/kWh subscriber price, rent 12/kWp/year, admin 8/kWp/year and extra connection cost 150/kWp. These hypothetical community terms test the calculator; local eligibility is unverified. Rates, roof suitability, costs and contract offers need confirmation before procurement.

**Findings.** The warehouse refrigeration meter favors the 10 kWp PPA, yielding about EUR 2,372 for the occupant and only EUR 411 of developer headroom. The administration building favors the 20 kWp PPA (EUR 4,023 for the occupant) over the 10 kWp lease (EUR 3,802); that narrow difference merits fresh load data before choosing. Water treatment favors the 30 kWp lease (EUR 13,622 for the occupant). Every community scenario misses the developer target under the stated terms. Because subscriber revenue is independent of the host meter here, building choice alone cannot fix it.

From the repo root run:

    python granada_study.py
    python -m unittest

[Participant results for all 27 comparisons](../../results/granada.csv). To regenerate the committed load transcription, use Pillow and the [source PNG](https://mdpi-res.com/applsci/applsci-09-04711/article_deploy/html/images/applsci-09-04711-g006.png), SHA-256 9b746c2c38b329d11f2a8fcf69bdcafa173f69700f1684de7c2687c5ba564954:

    python studies/granada/extract_profiles.py figure6.png > studies/granada/profiles.csv
