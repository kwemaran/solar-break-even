"""Launch with streamlit run app.py."""
import streamlit as st
from economics import screen, viable_share_range

st.title("Solar break-even")
st.write("Compare an installation quote with the value of the electricity your building can use or sell. Starting values are hypothetical.")
currency = st.selectbox("Currency for all inputs and results", ["USD", "INR", "EUR", "GBP", "local currency"])
a, b = st.columns(2)
generation = a.number_input("First-year solar production (kWh)", 0, value=70000)
share = a.slider("Solar electricity used on site (%)", 0, 100, 60)
retail = a.number_input("Avoided import price per kWh", 0.0, value=0.18, format="%.3f")
export = a.number_input("Export payment per kWh", 0.0, value=0.04, format="%.3f")
quote = b.number_input("Installed price before grants", 0, value=85000)
grant = b.number_input("Confirmed upfront grant", 0, value=0)
upkeep = b.number_input("Annual maintenance cost", 0, value=1000)
years = b.number_input("Years of ownership", 1, 100, 20)
discount = b.number_input("Real discount rate (%)", 0.0, value=5.0)
decay = b.number_input("Annual production decline (%)", 0.0, 100.0, 0.5)
if grant > quote:
    st.error("Grant exceeds the installed price.")
    st.stop()

def scenario(percent):
    return screen(generation, percent / 100, retail, export, quote, grant,
                  upkeep, years, discount / 100, decay / 100)

npv, ceiling, payback = scenario(share)
st.metric("Lifetime net present value", f"{currency} {npv:,.0f}")
st.write(f"Break-even installed price including the grant: {currency} {ceiling:,.0f}.")
st.write("First year discounted savings cover the purchase:", payback if payback is not None else "Beyond the selected horizon")
st.subheader("How much does daytime use matter?")
viable = viable_share_range(scenario(0)[0], scenario(100)[0])
if viable is None:
    st.write("Even the most favorable demand timing leaves a shortfall.")
elif viable == (0.0, 1.0):
    st.write("The quote covers its costs at every on-site use share.")
else:
    low, high = viable
    st.write(f"Estimated break-even range: {low:.2%} to {high:.2%} used on site.")
st.table([{"Solar used on site": f"{pct}%", f"Net present value ({currency})": round(scenario(pct)[0])}
          for pct in sorted({0, 25, 50, share, 75, 100})])
st.caption("Owner-funded, grid-connected installation. Flat energy rates in today's money. Financing, taxes, demand charges, batteries and replacement costs require separate analysis.")

from commercial_models import compare

st.header("Compare third-party agreements")
st.write("Use the same installation, rates and horizon above. All prices are constant in today's money. The developer pays installation and upkeep and receives the grant.")
left, right = st.columns(2)
lease = left.number_input("Annual equipment lease payment from occupant", 0, value=6500)
ppa = left.number_input("PPA price per on-site kWh", 0.0, value=.12, format="%.3f")
rent = left.number_input("Annual community solar roof rent to owner", 0, value=1500)
enrolled = right.slider("Community generation allocated to subscribers (%)", 0, 100, 90)
credit = right.number_input("Utility bill credit per allocated kWh", 0.0, value=.16, format="%.3f")
price = right.number_input("Subscriber payment per allocated kWh", 0.0, value=.13, format="%.3f")
admin = right.number_input("Annual community program administration", 0, value=500)
connection = right.number_input("Additional community interconnection cost", 0, value=5000)
rows = compare(generation, share / 100, retail, export, quote, grant, upkeep, years,
               discount / 100, decay / 100, lease, ppa, rent, enrolled / 100,
               credit, price, admin, connection)
st.write(f"Lifetime net present value by participant ({currency}). A negative developer value means receipts fall short of the entered return.")
roles = ["Roof owner", "Occupant", "Developer", "Subscribers"]
st.table([{"Agreement": name, **dict(zip(roles, map(round, values)))} for name, values in rows.items()])
st.caption("For an owner-occupier add the first two columns. The equipment lessee keeps export receipts. The PPA developer sells surplus. Community solar allocates generation off site, with unallocated energy earning the export rate. Confirm local eligibility and credit rules.")
