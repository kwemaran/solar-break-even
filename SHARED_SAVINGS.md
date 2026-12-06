# When can a partner finance a school roof?

India's Bureau of Energy Efficiency describes shared savings in its [financing manual, section 9.2](https://beeindia.gov.in/sites/default/files/Training%20Manual%20for%20Energy%20Efficiency%20Financing%20in%20India.pdf). It provides a precedent from energy efficiency for arranging financing and sharing verified value. Tamil Nadu's [government rooftop procurement, sections 1.6–1.8](https://tnidb.tn.gov.in/media/tender_documents/cences-ot-no-1525-26-RESCORFS.pdf) provides a local solar comparator: developers bid a tariff for a RESCO project under net feed-in. A payment per unit and a percentage of bill savings produce different cash flows during holidays. Neither source establishes a private school's eligibility or actual tariff.

## Reproduce

    python contract_study.py examples/shared-contract.json results/shared-contract.csv
    python -m unittest

All price, load, return, weather and cost inputs are illustrative. The monthly profile repeats each year with degradation. All money is in today's INR. The school contributes zero upfront. A grant reduces partner capital at installation. Partner receipts equal the agreed percentage of positive bill savings, with zero minimum payment. The school bears any negative bill savings. O&M is paid monthly and the replacement at the end of its specified year. The contract ends with zero residual value to the partner.

The model asks whether any deal leaves the school its desired fraction of positive savings and covers the partner's costs at its target return. Discount the positive monthly savings pool and divide discounted costs by that pool to find the minimum partner share. A deal passes when that share fits and the school avoids a loss in every month. If the pool is zero the required percentage is undefined. The reported extra grant closes the partner NPV gap only. If this exceeds remaining capital cost, an installation grant alone cannot fix the deal.

## Decision from the example

Under the base assumptions the partner needs 77.75% while the school allows 70%. A school willing to retain about 22% could support the base quote without a grant. To preserve 30%, approximately ₹2.10 lakh in upfront grant funding is needed instead. A 20% yield reduction plus uncompensated exports raises the requirement to ₹7.29 lakh. These are sensitivity cases; their probabilities are unknown.

## What to verify before discussing terms

For each billing period reconstruct the bill for the same consumption without solar, then subtract the actual solar bill. For a site without storage or other generation, load equals imports plus solar generation minus exports. Align meter intervals and tariffs, include incremental charges, and agree when banked export credits count. Reconcile meter gaps and provisional payments with the school. Establish who pays for repairs, how losses and disputed credits are handled, and who owns the equipment after the term.

Obtain the site's tariff category, annual bills, interval load covering school and holiday periods, a roof-specific yield estimate, installed and replacement quotes, roof tenure, and a partner's written return requirement. Replace the synthetic profile with aligned site data. Demand charges, changing tariffs, tax, defaults, borrowing terms and repayment reserves need separate treatment. A positive partner NPV measures lifetime value; a lender still needs a debt-service schedule and a low-generation cash reserve test.
