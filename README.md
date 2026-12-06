# Solar Break-Even

Imagine your school would spend **$100 on electricity this month**. A company buys solar panels for the roof. The school uses the sunshine to make some of its own electricity, so the power company charges it **$70**. What happens to the **$30** the school saved?

In this **synthetic** (made-up) deal, the school pays the solar company 70 cents of every dollar saved. The company gets **$21**. The school spends **$91** altogether and keeps **$9** for things like books.

![The company pays for the panels. A $30 drop in the school’s utility bill leaves $21 for the company and $9 for the school.](figures/money-flow.svg)

**Now imagine a cloudy month.** The same $100 bill only drops to $90. The company gets $7 and the school keeps $3. If the panels save nothing, the company gets nothing that month.

The school can come out ahead while the solar company loses money. The company paid for all the panels at the start and still has to take care of them. Years of small payments might never cover that cost. **Solar Break-Even asks whether the deal works for both sides.** In a real building, the tricky part is figuring out what its bill would have been that same month without the panels.

## What we found

### When does the building use electricity?

**Modeled · Granada, Spain.** A building can use solar power as it’s made or send it to the grid. In this study, using it on site was worth more. We tried the same panels on three electricity-use patterns taken from published summer and winter weeks. We used those weeks to estimate a year.

![Maximum financeable prices: water treatment €21,403, administration €16,521, and warehouse refrigeration €14,214. Only water treatment exceeds the €20,000 price line.](figures/granada-prices.svg)

| Building use | Most the company could pay upfront | At a €20,000 price |
|---|---:|---|
| Water treatment | €21,403 | Works under these assumptions |
| Administration | €16,521 | Needs €3,479 upfront support |
| Warehouse refrigeration | €14,214 | Needs €5,786 upfront support |

The company keeps 70% of the modeled savings, pays for upkeep, and seeks a 5% annual return after inflation over 20 years. Even at the water-treatment site, buying outright gives the building about **€1,403 more lifetime value in today’s money**, if it can spare €20,000 today and values future money at the same rate. [Load profiles and tariff](studies/granada/README.md) · [Financing results](results/granada-ceilings.csv)

### Who gets the money from clean-energy certificates?

**Reported · Midd-West School District, Pennsylvania.** The district paid for solar electricity under a power purchase agreement (PPA). It also owned certificates representing the clean electricity produced and sold them for **$106,646**. The published 2021–22 figures cover two installations together.

![Compared with projected grid-only spending, utility and solar payments alone cost $26,098 more. Including certificate sales makes the district $80,548 better off.](figures/midd-west.svg)

The district projected it would spend **$630,000** buying only grid power. Its utility and PPA payments came to **$656,098**, or **$26,098 more**. After certificate sales, its net cost was **$549,452**, or **$80,548 less**. For a school comparing offers, one question can change the answer: *Who gets to sell those certificates?* The underlying individual invoices and signed contract still need independent verification. [Case and source](SPRINT.md) · [Budget calculation](midd_west.py)

### When should the calculator say “too close to call”?

**Synthetic · Pilot test.** We rebuilt a year of made-up bills. Adding up the size of each monthly mistake gave **0.75%** of the year’s billed spending. Yet the lease beat savings sharing by just **$11.58** for the year. If the difference between the offers could shift by **$100**, either could win. The calculator leaves the choice open. [Worked example and decision rules](pilot/intake/README.md)

## What can a building compare?

| Option | Who pays for what? |
|---|---|
| No solar | The building keeps buying electricity from its utility. |
| Buy the panels | The building pays upfront, covers upkeep, and keeps the savings. |
| Lease | The building pays a fixed fee to use the panels. |
| On-site PPA | The building pays an agreed price for each unit of solar electricity covered by the contract. |
| Share the savings | A partner buys the panels. Its payment depends on the bill savings the agreement counts. |
| Community solar | Where eligible, the building subscribes to a shared project and weighs the bill credits against the subscription cost. |

## Run it

From this branch’s repository folder, run these commands to open the calculator:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

The app explores purchases and third-party offers. For the research results and graphics, run:

```bash
python granada_ceiling.py
python midd_west.py
python pilot_gate.py
python readme_figures.py
python -m unittest discover
```

[Monthly savings-share model](SHARED_SAVINGS.md) · [Commercial agreements](COMMERCIAL.md) · [International cases](INTERNATIONAL.md) · [First-year factory study](studies/pololu/README.md)

**Next step:** Run one private review with a willing building. Collect two years of redacted bills and meter readings, its tariff, its signed agreement, and a second dated offer. Set the rules using the first year, then open the second year and check whether the predicted winner survives the billing errors. [Pilot intake templates](pilot/intake/)
