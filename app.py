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
