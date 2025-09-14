# Quantitative Risk Analysis & Monte Carlo Simulation on Financial Data

This project is a full-stack quantitative finance pipeline combining **data analysis**, **risk modeling**, **Monte Carlo simulations**, and **machine learning for predictive trading strategies**.  
It was designed both as a practical finance research project and as a demonstration of computational methods in quantitative risk management.

---

## 📑 Project Structure

The workflow is organized into six modules:

1. **Data Loading**  
   - Load raw stock prices (AAPL, MSFT) and financial statement data.  
   - Convert to clean, structured CSV for further analysis.  

2. **Exploratory Data Analysis (EDA)**  
   - Inspect stock prices, returns, and distributions.  
   - Visualize trends and correlations.  

3. **Volatility Analysis**  
   - Compute log returns and rolling volatility.  
   - Compare historical volatility of AAPL vs MSFT.  
   - Calculate and visualize rolling correlation.  

4. **Risk Analysis**  
   - Compute portfolio statistics (expected return, volatility, Sharpe ratio).  
   - Estimate **beta** of AAPL vs MSFT.  
   - Generate risk-return scatter plots.  

5. **Monte Carlo Simulation**  
   - **Part A:** Simulate 1,000+ random future price paths (1-year horizon).  
   - **Part B:** Compute **Value-at-Risk (VaR)** and **Expected Shortfall (ES)** from simulations and historical data.  
   - Stress testing and recovery analysis after shocks (-10%, -20%, -30%).  

6. **Machine Learning (Predictive Modeling)**  
   - Build classification models (Logistic Regression, Random Forest) to predict next-day stock direction.  
   - Evaluate with precision/recall/F1.  
   - Backtest ML-driven trading strategy vs Buy & Hold.  
   - Compare Sharpe ratios and plot equity curves.  

---

## 📊 Key Outputs

- **Rolling volatility plots** (30-day annualized).  
- **Rolling correlation plots** (AAPL vs MSFT, 60-day window).  
- **Sharpe ratio comparison** (AAPL, MSFT, Portfolio).  
- **Monte Carlo simulated equity paths with confidence bands (5th–95th percentile)**.  
- **VaR & ES reports (95% and 99%)** – simulation-based and historical.  
- **ML-driven strategy vs Buy & Hold equity curves**.  
