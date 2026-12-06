# A first operating year at Pololu, Las Vegas

**Finding.** This owner-operated electronics facility supplies evidence for a retrospective energy forecast check and a before/after bill comparison. Its public records do not identify a winning solar financing agreement.

## What was available at decision time?

Pololu describes signing a $650,000 purchase contract on January 3, 2023 for a roughly 305 kW system. The owner describes using a conservative 500,000 kWh/year at $0.10/kWh when deciding. These inputs were published retrospectively. They are the owner's decision assumptions, not a model fitted to the operating year or a prospectively registered forecast. We use them unchanged. The developer's proposal and the owner's target are separate estimates. [Owner's project and contract account](https://www.pololu.com/blog/962/pololus-305kw-solar-generation-system-was-it-worth-it)

## What did the held-out operating year establish?

Use the SolarEdge report window Oct 21, 2023 to Oct 21, 2024, aligned by the owner to twelve NV Energy bills. The portal reported roughly 461 MWh; the owner added an estimated 25 MWh for missing June reporting. Both versions are in the results. NV Energy's net grid usage is annual net energy, distinct from gross imports. The source provides annual totals and selected bill images. It does not provide the complete interval export/import file and twelve itemized invoices for independent reconstruction. The prior comparison year ended July 21, 2023; its seasonal alignment is imperfect.

Run `python pololu_holdout.py` from the root. [Results CSV](../../results/pololu-holdout.csv). The script calls the repository purchase calculator for a one-year gross energy value at the owner's fixed price. This intentionally leaves actual demand charges, monthly credit carryover and time-varying prices outside that check. The observed bill change includes production, operations, lighting/HVAC changes, staffing, weather and tariff changes. Attributing the difference entirely to solar would overstate the evidence. [Owner's meter and bill reconciliation](https://www.pololu.com/blog/968/energy-costs-after-a-year-of-operating-pololus-305-kw-solar-project)

## Could a deal ranking change?

For the same array, our lease lets the occupant keep export credits; our on-site PPA assigns those to the developer. Holding tariffs, eligible energy and all other terms fixed, the occupant is indifferent when the annual lease fee equals **PPA rate times directly consumed solar kWh plus the export credits the lessee can actually realize**. The annual net grid number cannot recover either quantity under this site's credit banking. The $49,112 before/after bill difference alone cancels from a comparison whenever both contracts deliver the same gross bill benefit. It cannot select a winner.

For ownership, the signed purchase price is known. Tax-credit timing matters: Pololu reports the price held and that it could not immediately use expected tax credits. Only the purchase was executed. No same-date competing lease, PPA, community-solar offer, or subscriber allocation was verified. Abstain from ranking both before and after; this is an unobservable ranking change, not evidence the winner stayed the same. [Owner's financial follow-up](https://www.pololu.com/blog/969/how-much-did-our-305-kw-solar-plant-cost-and-was-it-worth-it)

**To finish a financial validation:** Obtain aligned load, PV, gross imports/exports, monthly demand peaks, credit ledger and itemized bills. Reconstruct the no-solar bill under the same year's tariff and test the billing engine against actual with-solar invoices first. Then apply dated alternative offers to identical meter flows, including each offer's credit rights, fee escalators, upkeep, and terminal terms. Alternatives are counterfactual even with perfect data. One realized year can validate first-year charges; lifetime profitability also depends on future conditions.
