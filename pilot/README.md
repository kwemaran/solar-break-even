# Investment thesis and first paid pilot

**Buyer hypothesis.** An independent facilities adviser who reviews multiple school or nonprofit roofs will pay for a reproducible second opinion on competing solar offers. Their client must decide how much unrestricted cash survives a weak month, which contract transfers export credits, and how large a grant would make both parties whole. Start with an adviser who has two live bids and a deadline. The adviser is a candidate recurring buyer; Avvai Home could be a design partner.

## Demonstrate it today

Run the Streamlit calculator as described in the main README. Compare the host and developer returns in the Granada replay, then run:

    python pilot_review.py pilot/fairfax.csv

The California procurement presentation gives Fairfax School District's Bakersfield project a prior utility expense of $162,883, a post-installation utility expense of $5,615 and a solar PPA payment of $76,400. The script recovers the reported $80,868 difference. Omitting the provider's invoice would overstate the benefit by $76,400. This reproduces a published annual reconciliation. One row covers one year; there are no independently verified monthly invoices here. [Source, slide 9](https://www.casbo.org/wp-content/uploads/2021/05/FFPWebinarPPT061219.pdf#page=9)

For that same year, a competing lease would tie the occupant's PPA spending at $76,400 **only if** grid charges, export rights, operating costs, tax effects and other fees were identical. Lower or higher fees favor the lease or PPA respectively. This threshold can guide negotiations even when no alternative price has been disclosed. The before/after difference also includes any other changes in site usage and rates. Community solar requires separate subscriber and roof-owner cash flows.

For a private pilot, copy the CSV schema into private-data/. Use matching billing periods in one currency and the full provider payment including applicable fees. Enter a prior-period comparison or a reconstructed baseline and document which was used. The CLI accepts unique period labels; the reviewer must check date continuity, meter boundaries, tariff versions, credits and completeness against the original statements. Keep invoices and account numbers out of Git.

## What an investor can inspect

| Claim | Evidence available today | Open question |
|---|---|---|
| Offer rankings can depend on the meter and who gets paid | Granada comparison of three meters and three agreements; weather and price sensitivity published | Do independent real quotes produce the same rankings on complete invoice data? |
| Field data can contradict a clean savings story | Pololu's purchase contract and first operating year, with changed loads and incomplete telemetry | How often can we reconcile actual bills and verify causal savings? |
| An executed school PPA can yield material budget differences | Fairfax year-one provider-reported reconciliation above | Would an adviser pay for our review before signing, or renew across sites? |

**Competition.** REopt already optimizes commercial energy investment. Energy Toolbase models leases and PPAs and sells a utility bill reconciliation service. Our testable distinction is a buyer-side review of actual competing terms, with a donor funding gap calculation and explicit reasons to withhold a recommendation. A spreadsheet or existing consultant is a credible substitute. [REopt manual](https://reopt.nrel.gov/tool/reopt-user-manual.pdf) · [ETB financing](https://www.energytoolbase.com/blog/project-development/etb-launches-financial-integrations-in-etb-developer/) · [ETB reconciliation](https://marketingdocuments.energytoolbase.com/productbrochures/ETBDeveloperPreProposalService.pdf)

## Thirty-day implementation and decision

1. Week one: show the Fairfax reconciliation to five independent advisers. Ask each for a recently completed project and a decision they would have changed with a second review. Ask for an introduction to the person who approves payment.
2. Week two: offer a fixed $500 review per site as a pricing experiment. Ask for two dated bids, twelve aligned bills, interval imports/exports, meter scope, PV data or estimate and tariff. Record refusals, missing inputs, and unpaid preparation hours.
3. Week three: select one completed installation and one live procurement. Freeze inputs and price assumptions before opening held-out invoices. For the completed site, measure monthly absolute dollar error divided in aggregate by total actual billed spending. For the live site, show each party's returns, weakest month, break-even grant, and what could reverse the decision. Compare the answer and review time with the adviser's existing workflow.
4. Week four: collect payment, ask whether the review changed sizing, terms or procurement, and seek a second site from the same buyer. Obtain permission before quoting identifiable customers.

**Proposed gates, not achieved results.** Seek two independent paying buyers, one repeat order, and one complete replay with annual aggregate absolute monthly billing error under 5%. Count the researcher's labor at a stated hourly cost before claiming margin. At $500 per review, 20 reviews/month would generate $10,000 in monthly sales; this is arithmetic, not recurring revenue or a market-size estimate. If buyers supply data but decline to pay, revisit the buyer or offer. If quotes are routinely inaccessible, the comparison product cannot yet scale. Pursue recurring portfolio pricing only after repeat use.

**Pitch now:** We help facilities advisers show a school exactly what it would keep under each solar offer, including what happens in its weakest month. Our open model already separates host and developer returns and reproduces a reported school PPA reconciliation. We are testing whether advisers will pay to use it on a live procurement. Customer demand, acquisition cost, sustained margins and a defensible dataset remain unverified.

### Manufacturer pilot decision
Target one owner-occupied light manufacturer with intermittent closures, material demand charges, and an existing rooftop PV meter. Facility manager supplies two years of aligned interval PV, utility import/export, outage and shift schedules; controller supplies invoices, credit ledger, dated tariff, competing offers and documented grant timing. Capital provider must approve hurdle, reserves, O&M and savings baseline; utility or counsel must confirm tariff and contract eligibility. Obtain site consent for private analysis. No buyer, grant, funder or utility approval has been obtained.

First freeze the billing model and savings baseline, then replay a separate year from interval data. Require aggregate absolute bill error below 5% of actual billed spend, investigate monthly residuals and bank balances, and withhold a ranking if residual uncertainty spans the difference between offers. A proposed commercial gate is positive host cash after payment in every month with positive verified savings, no payment on zero savings, and partner NPV at least zero at its written hurdle after O&M and reserves. Escalate negative gross savings months separately. Require explicit responsibility for deficits and a funded reserve before a live trial.
