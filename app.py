import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

# -----------------------------
# 1. Get Financial Data
# -----------------------------
@st.cache_data(show_spinner="Fetching financial data...")
def get_financials(ticker):
    stock = yf.Ticker(ticker)

    cashflow = stock.cashflow
    balance = stock.balance_sheet
    info = stock.info

    if cashflow.empty or balance.empty:
        raise ValueError(f"Could not fetch data for ticker {ticker}. Please check if the ticker is valid.")

    # Try to get Free Cash Flow directly
    if "Free Cash Flow" in cashflow.index and not pd.isna(cashflow.loc["Free Cash Flow"].iloc[0]):
        fcf = cashflow.loc["Free Cash Flow"].iloc[0]
    else:
        # fallback method: Operating Cash Flow - CapEx
        ocf = cashflow.loc["Total Cash From Operating Activities"].iloc[0] if "Total Cash From Operating Activities" in cashflow.index else 0
        capex = cashflow.loc["Capital Expenditures"].iloc[0] if "Capital Expenditures" in cashflow.index else 0
        fcf = ocf - capex

    debt = balance.loc["Total Debt"].iloc[0] if "Total Debt" in balance.index else 0
    cash = balance.loc["Cash And Cash Equivalents"].iloc[0] if "Cash And Cash Equivalents" in balance.index else 0
    shares = info.get("sharesOutstanding", None)
    price = info.get("currentPrice", None)

    return fcf, debt, cash, shares, price

# -----------------------------
# 2. DCF Model
# -----------------------------
def dcf_model(fcf, growth, wacc, terminal_growth, years=5):
    projected_fcfs = []

    for i in range(1, years + 1):
        projected = fcf * (1 + growth) ** i
        discounted = projected / (1 + wacc) ** i
        projected_fcfs.append(discounted)

    terminal_value = (
        fcf * (1 + growth) ** years * (1 + terminal_growth)
    ) / (wacc - terminal_growth)

    terminal_discounted = terminal_value / (1 + wacc) ** years

    enterprise_value = sum(projected_fcfs) + terminal_discounted

    return enterprise_value

# -----------------------------
# 3. Streamlit Application
# -----------------------------
def main():
    st.set_page_config(page_title="DCF Valuation Model", layout="centered")
    st.title("DCF Valuation Model")
    st.markdown("A simple interactive valuation screen.")
    
    st.sidebar.header("Model Inputs")
    ticker = st.sidebar.text_input("Stock Ticker", value="R")
    
    wacc = st.sidebar.number_input("WACC (Discount Rate)", value=0.09, step=0.01, format="%.3f")
    growth = st.sidebar.number_input("Growth Rate (Years 1-5)", value=0.04, step=0.01, format="%.3f")
    terminal_growth = st.sidebar.number_input("Terminal Growth Rate", value=0.025, step=0.005, format="%.3f")
    years = st.sidebar.slider("Projection Years", min_value=1, max_value=10, value=5)

    if st.sidebar.button("Run Valuation", type="primary"):
        with st.spinner(f"Running valuation for {ticker.upper()}..."):
            try:
                fcf, debt, cash, shares, price = get_financials(ticker)
                
                if not shares or shares == 0:
                    st.error("Could not retrieve shares outstanding for this ticker.")
                    return
                
                ev = dcf_model(fcf, growth, wacc, terminal_growth, years)
                equity_value = ev - debt + cash
                intrinsic_value = equity_value / shares
                
                # Display Metrics
                st.header(f"Valuation Results for {ticker.upper()}")
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Current Market Price", f"${price:,.2f}" if price else "N/A")
                col2.metric("Intrinsic Value / Share", f"${intrinsic_value:,.2f}")
                
                if price:
                    upside = (intrinsic_value - price) / price
                    # formatting delta positive/negative automatically handles color
                    col3.metric("% Upside / Downside", f"{upside * 100:,.2f}%", delta=f"{upside * 100:,.2f}%")
                else:
                    col3.metric("% Upside / Downside", "N/A")
                    
                st.write("") # spacer
                
                col4, col5 = st.columns(2)
                col4.metric("Enterprise Value", f"${ev:,.0f}")
                col5.metric("Equity Value", f"${equity_value:,.0f}")
                
                st.divider()
                
                # Sensitivity Table
                st.subheader("Sensitivity Analysis: Intrinsic Value per Share")
                st.markdown("**WACC** (rows) vs **Growth Rate** (columns)")
                
                # From 7% to 12% WACC
                wacc_range = np.arange(0.07, 0.121, 0.01)
                # From 2% to 6% Growth
                growth_range = np.arange(0.02, 0.061, 0.01)
                
                sensitivity_data = []
                for w in wacc_range:
                    row = []
                    for g in growth_range:
                        s_ev = dcf_model(fcf, g, w, terminal_growth, years)
                        s_equity = s_ev - debt + cash
                        s_iv = s_equity / shares
                        row.append(s_iv)
                    sensitivity_data.append(row)
                    
                # Create DataFrame for display
                df_sens = pd.DataFrame(
                    sensitivity_data, 
                    index=[f"{round(w*100, 1)}%" for w in wacc_range], 
                    columns=[f"{round(g*100, 1)}%" for g in growth_range]
                )
                
                # Display dataframe with currency formatting
                st.dataframe(
                    df_sens.style.format("${:,.2f}"),
                    use_container_width=True
                )
                
            except Exception as e:
                st.error(f"Error running valuation: {str(e)}")

if __name__ == "__main__":
    main()