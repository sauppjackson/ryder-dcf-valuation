# DCF Valuation Application

## Project Description
This application is an interactive Discounted Cash Flow (DCF) valuation tool built using Streamlit. It retrieves financial data for any publicly traded stock ticker and calculates an intrinsic value per share based on adjustable assumptions.

## Key Features
- Accepts any stock ticker
- Adjustable WACC (discount rate)
- Adjustable revenue growth rate
- Adjustable terminal growth rate
- Adjustable projection years
- Enterprise value calculation
- Equity value calculation
- Intrinsic value per share
- % Upside/Downside vs current price
- Sensitivity analysis table (WACC vs Growth)

## How It Works
The model:
1. Retrieves financial statements using yfinance
2. Extracts Free Cash Flow (or calculates OCF - CapEx)
3. Projects cash flows for 5 years
4. Discounts projected cash flows using WACC
5. Calculates terminal value using the Gordon Growth Model
6. Adjusts for debt and cash to derive equity value
7. Divides by shares outstanding to compute intrinsic value per share

## Sensitivity Analysis
The sensitivity table tests:
- WACC from 7% to 12%
- Growth rate from 2% to 6%

This demonstrates how valuation changes under different assumptions.

## How to Run
pip install -r requirements.txt  
streamlit run app.py

## AI Usage Disclosure
AI tools (ChatGPT and Gemini Pro in Anti-Gravity) were used for:
- Code scaffolding
- UI generation (Streamlit)
- Sensitivity table implementation
- Debugging

## Model Drivers
The primary drivers of valuation in this model include:

- Free Cash Flow (base year)
- WACC (discount rate)
- Growth rate (Years 1–5)
- Terminal growth rate
- Projection horizon
- Net debt (Total Debt – Cash)
- Shares outstanding

Changes in WACC and terminal growth have the largest impact on intrinsic value.

## DRIVER Framework Documentation

### Discover & Define
The objective was to build a DCF-based valuation application that retrieves live financial data, allows adjustable assumptions, and demonstrates sensitivity to valuation drivers.

### Represent
The valuation workflow was structured as:
Financial Data → Free Cash Flow → Projection → Discounting → Terminal Value → Enterprise Value → Equity Value → Intrinsic Value per Share.

User-adjustable inputs (WACC, growth, terminal growth, projection years) were intentionally separated from financial logic.

### Implement
The application was implemented in Python using Streamlit for the UI and yfinance for financial data retrieval. The DCF model was coded manually and integrated into an interactive interface.

### Validate
Outputs were validated by:
- Testing sensitivity to WACC and growth
- Confirming intrinsic value moves logically when discount rate changes
- Ensuring terminal growth < WACC to prevent mathematical errors

### Evolve
The model evolved from a static DCF script to an interactive Streamlit application with sensitivity analysis and error handling.

### Reflect
AI tools accelerated code scaffolding and UI generation, but financial logic and validation required independent judgment. This project demonstrates how AI can support implementation while human expertise ensures correctness.

## AI Usage and Reflection

AI tools including ChatGPT and Gemini Pro (via Anti-Gravity) were used to assist with:

- Code scaffolding
- Streamlit UI implementation
- Sensitivity table generation
- Debugging Python errors
- Structuring documentation

However, financial formulas (DCF logic, terminal value, discounting) were independently validated. All valuation assumptions and interpretation were determined by me.

This project demonstrates how AI can accelerate technical implementation while still requiring financial judgment and validation.