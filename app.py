import streamlit as st
import yfinance as yf
import pandas as pd

import datetime

# --- Configuration & Constants ---
DEFAULT_TICKERS = ["A", "AAL", "AAPL", "ABBV", "ABNB", "ABT", "ACGL", "ACN", "ADBE", "ADI", "ADM", "ADP", "ADSK", "AEE", "AEP", "AES", "AFG", "AFL", "AIG", "AIZ", "AJG", "AKAM", "ALB", "ALGN", "ALK", "ALL", "ALLE", "AMAT", "AMCR", "AMD", "AME", "AMGN", "AMP", "AMT", "AMZN", "ANET", "ANSS", "AON", "AOS", "APA", "APD", "APH", "APTV", "ARE", "ATO", "AVB", "AVGO", "AVY", "AWK", "AXON", "AXP", "AYI", "AZO", "BA", "BAC", "BALL", "BAX", "BBWI", "BBY", "BDX", "BEN", "BF-B", "BG", "BIIB", "BIO", "BK", "BKNG", "BKR", "BLK", "BMY", "BR", "BRK-B", "BRO", "BSX", "BWA", "BXP", "C", "CAG", "CAH", "CARR", "CAT", "CB", "CBOE", "CBRE", "CCI", "CCL", "CDNS", "CDW", "CE", "CEG", "CF", "CFG", "CHD", "CHRW", "CHTR", "CI", "CINF", "CL", "CLX", "CMA", "CMCSA", "CME", "CMG", "CMI", "CMS", "CNC", "CNP", "COF", "COO", "COP", "COST", "CPB", "CPRT", "CPT", "CRL", "CRM", "CRWD", "CSCO", "CSX", "CTAS", "CTRA", "CTSH", "CTVA", "CVS", "CVX", "CZR", "D", "DAL", "DD", "DE", "DELL", "DFS", "DG", "DGX", "DHI", "DHR", "DIS", "DLR", "DLTR", "DOC", "DOV", "DOW", "DPZ", "DRI", "DTE", "DUK", "DVA", "DVN", "DXCM", "EA", "EBAY", "ECL", "ED", "EFX", "EG", "EIX", "EL", "ELV", "EMN", "EMR", "ENPH", "EOG", "EPAM", "EQIX", "EQR", "ES", "ESS", "ETN", "ETR", "ETSY", "EVRG", "EW", "EXC", "EXPD", "EXPE", "EXR", "F", "FANG", "FAST", "FCX", "FDS", "FDX", "FE", "FFIV", "FI", "FICO", "FIS", "FITB", "FLT", "FMC", "FOX", "FOXA", "FRT", "FSLR", "FTNT", "FTV", "GD", "GDDY", "GE", "GEHC", "GEN", "GILD", "GIS", "GL", "GLW", "GM", "GNRC", "GOOG", "GOOGL", "GPC", "GPN", "GRMN", "GS", "GWW", "HAL", "HAS", "HBAN", "HCA", "HD", "HES", "HIG", "HII", "HLT", "HOLX", "HON", "HPE", "HPQ", "HRL", "HSIC", "HST", "HSY", "HUBB", "HUM", "HWM", "IBM", "ICE", "IDXX", "IEX", "IFF", "ILMN", "INCY", "INTC", "INTU", "INVH", "IP", "IPG", "IQV", "IR", "IRM", "ISRG", "IT", "ITW", "IVZ", "J", "JBHT", "JCI", "JKHY", "JNJ", "JNPR", "JPM", "K", "KDP", "KEY", "KEYS", "KHC", "KIM", "KLAC", "KMB", "KMI", "KMX", "KO", "KR", "KVUE", "L", "LDOS", "LEN", "LH", "LHX", "LIN", "LKQ", "LLY", "LMT", "LNC", "LNT", "LOW", "LRCX", "LULU", "LUV", "LVS", "LW", "LYB", "LYV", "MA", "MAA", "MAR", "MAS", "MCD", "MCHP", "MCK", "MCO", "MDLZ", "MDT", "MET", "META", "MGM", "MHK", "MKC", "MKTX", "MLM", "MMC", "MMM", "MNST", "MO", "MOH", "MOS", "MPC", "MPWR", "MRK", "MRNA", "MS", "MSCI", "MSFT", "MSI", "MTB", "MTCH", "MTD", "MU", "NCLH", "NDAQ", "NDSN", "NEE", "NEM", "NFLX", "NI", "NKE", "NOC", "NOW", "NRG", "NSC", "NTAP", "NTRS", "NUE", "NVDA", "NVR", "NWS", "NWSA", "NXPI", "O", "ODFL", "OGN", "OKE", "OMC", "ON", "ORCL", "ORLY", "OTIS", "OXY", "PANW", "PARA", "PAYC", "PAYX", "PCAR", "PCG", "PEG", "PEP", "PFE", "PFG", "PG", "PGR", "PH", "PHM", "PKG", "PLD", "PLTR", "PM", "PNC", "PNR", "PNW", "POOL", "PPG", "PPL", "PRU", "PSA", "PSX", "PTC", "PWR", "PYPL", "QCOM", "QRVO", "RCL", "REG", "REGN", "RF", "RHI", "RJF", "RL", "RMD", "ROK", "ROL", "ROP", "ROST", "RSG", "RTX", "RVTY", "SBAC", "SBUX", "SCHW", "SHW", "SJM", "SLB", "SNA", "SNPS", "SO", "SPG", "SPGI", "SRE", "STE", "STLD", "STT", "STX", "STZ", "SWK", "SWKS", "SYF", "SYK", "SYY", "T", "TAP", "TDG", "TDY", "TECH", "TEL", "TER", "TFC", "TFX", "TGT", "TJX", "TMO", "TMUS", "TPR", "TRGP", "TRMB", "TROW", "TRV", "TSCO", "TSLA", "TSN", "TT", "TTWO", "TXN", "TXT", "TYL", "UAL", "UBER", "UDR", "UHS", "ULTA", "UNH", "UNP", "UPS", "URI", "USB", "V", "VICI", "VLO", "VMC", "VNO", "VRSK", "VRSN", "VRTX", "VTR", "VTRS", "VZ", "WAB", "WAT", "WBA", "WBD", "WDC", "WEC", "WELL", "WFC", "WHR", "WM", "WMB", "WMT", "WRB", "WST", "WTW", "WY", "WYNN", "XEL", "XOM", "XRAY", "XYL", "YUM", "ZBH", "ZBRA", "ZION", "ZTS"]
CONFIDENCE_THRESHOLD = 50

st.set_page_config(
    page_title="Investment Oracle",
    page_icon="🔮",
    layout="wide",
)

# --- Data Ingestion ---
def fetch_data(ticker, period="3mo"):
    """Fetches historical data for a given ticker."""
    try:
        df = yf.download(ticker, period=period, progress=False, multi_level_index=False)
        if df.empty:
            return None
        return df
    except Exception as e:
        return None

# --- Analysis Engine ---
def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

# Improved RSI with EMA for typical standard (Wilder's Smoothing)
def calculate_rsi_smoothed(series, period=14):
    delta = series.diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    
    avg_gain = gain.ewm(alpha=1/period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1/period, adjust=False).mean()
    
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def calculate_macd(series, fast=12, slow=26, signal=9):
    exp1 = series.ewm(span=fast, adjust=False).mean()
    exp2 = series.ewm(span=slow, adjust=False).mean()
    macd_line = exp1 - exp2
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    return macd_line, signal_line

def calculate_bbands(series, length=20, std=2):
    sma = series.rolling(window=length).mean()
    rstd = series.rolling(window=length).std()
    upper = sma + std * rstd
    lower = sma - std * rstd
    return lower, upper

def calculate_confidence(df, info=None):
    """
    Analyzes the dataframe and analyst data to calculate a breakout confidence score.
    Returns: (score, signals_list)
    """
    if len(df) < 50: # Need enough data for indicators
        return 0, []

    score = 0
    signals = []
    
    # Ensure consistency
    close = df['Close']
    
    # 1. Technical Indicators Calculation
    df['RSI'] = calculate_rsi_smoothed(close, period=14)
    df['MACD'], df['MACD_Signal'] = calculate_macd(close, fast=12, slow=26, signal=9)
    df['BB_Lower'], df['BB_Upper'] = calculate_bbands(close, length=20, std=2)
    df['SMA_50'] = close.rolling(window=50).mean()
    df['Vol_SMA_20'] = df['Volume'].rolling(window=20).mean()

    curr = df.iloc[-1]
    prev1 = df.iloc[-2]
    
    # --- 1. Technical Scoring (Max 65 pts) ---
    
    # RSI (Max 15 pts)
    rsi_val = curr['RSI']
    rsi_score = 0
    if 20 <= rsi_val <= 50:
        dist = abs(rsi_val - 35)
        rsi_score = 15 * (1 - (dist / 15))
    if rsi_score > 0:
        score += rsi_score
        signals.append(f"RSI {rsi_val:.1f} (+{rsi_score:.1f})")

    # MACD (Max 20 pts)
    macd_score = 0
    days_ago = 0
    for i in range(1, 4): 
        if len(df) < i+1: break
        idx_now, idx_prev = -i, -(i+1)
        row_now, row_prev = df.iloc[idx_now], df.iloc[idx_prev]
        if row_prev['MACD'] < row_prev['MACD_Signal'] and row_now['MACD'] > row_now['MACD_Signal']:
            days_ago = i - 1
            macd_score = 20 - (days_ago * 4) # 20 -> 16 -> 12
            break
    if macd_score > 0:
        score += macd_score
        signals.append(f"MACD Cross {days_ago}d ago (+{macd_score})")

    # Bollinger Bands (Max 10 pts)
    bb_score = 0
    for i in range(1, 4):
        if len(df) < i: break
        if df.iloc[-i]['Low'] <= df.iloc[-i]['BB_Lower']:
            d_ago = i - 1
            bb_score = 10 - (d_ago * 2) # 10 -> 8 -> 6
            break
    if bb_score > 0 and curr['Close'] > prev1['Close']:
        score += bb_score
        signals.append(f"BB Bounce (+{bb_score})")

    # Volume (Max 15 pts)
    vol_score = 0
    if curr['Vol_SMA_20'] > 0:
        ratio = curr['Volume'] / curr['Vol_SMA_20']
        if ratio > 1.1:
            # 1.5 ratio -> 15 pts
            raw_v = (ratio - 1.0) * 30 
            vol_score = min(15, max(0, raw_v))
    if vol_score > 1:
        score += vol_score
        signals.append(f"Vol {ratio:.1f}x (+{vol_score:.1f})")

    # SMA Trend (Max 5 pts)
    if curr['Close'] > curr['SMA_50']:
        score += 5
        signals.append("Price > 50 SMA (+5)")

    # --- 2. Predictive Analysts & Consolidation (Max 35 pts) ---
    
    # Analyst Ratings (Max 15 pts)
    if info:
        mean_rec = info.get('recommendationMean')
        if mean_rec and 1.0 <= mean_rec <= 3.0:
            analyst_score = max(0, (3.0 - mean_rec) * 7.5)
            if analyst_score > 0:
                score += analyst_score
                signals.append(f"Analyst: {info.get('recommendationKey','?')} (+{analyst_score:.1f})")

    # Consolidation / Coiling Spring (Max 20 pts)
    # Check 10-day range window ending 2 days ago (before the potential breakout)
    if len(df) >= 12:
        window = df.iloc[-12:-2] # 10 days
        high_max = window['High'].max()
        low_min = window['Low'].min()
        avg_price = window['Close'].mean()
        
        if avg_price > 0:
            range_pct = (high_max - low_min) / avg_price
            # If range is under 4% (0.04), it's a tight squeeze
            if range_pct < 0.04:
                # 0% range = 20 pts, 4% range = 0 pts
                con_score = 20 * (1 - (range_pct / 0.04))
                score += con_score
                signals.append(f"Coiling Spring {range_pct*100:.1f}% range (+{con_score:.1f})")

    return round(score, 1), signals

# --- Main App ---
def main():
    st.title("🔮 Investment Oracle: Stock Breakout Analyzer")
    st.markdown("Identifies potential breakout stocks using weighted technical & analyst indicators.")

    # Sidebar
    st.sidebar.header("Configuration")
    
    # Ticker Input
    user_tickers = st.sidebar.text_area(
        "Enter Tickers (comma separated)", 
        value=", ".join(DEFAULT_TICKERS),
        height=100
    )
    
    ticker_list = [t.strip().upper() for t in user_tickers.split(",") if t.strip()]

    # Run Analysis Button
    if st.button("Run Analysis", type="primary"):
        results = []
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        total_tickers = len(ticker_list)
        
        for i, ticker_name in enumerate(ticker_list):
            status_text.text(f"Analyzing {ticker_name}...")
            
            # Fetch Data via Ticker Object
            ticker_obj = yf.Ticker(ticker_name)
            df = ticker_obj.history(period="3mo")
            
            if not df.empty and len(df) >= 50:
                # Fetch Catalyst Data (No News to optimize speed)
                info = ticker_obj.info
                
                # Analyze
                score, signals = calculate_confidence(df, info)
                
                # Always append to results for full view
                # Dynamic Target based on Confidence
                if score >= 80:
                    target_pct = 5.0
                elif score >= 65:
                    target_pct = 4.0
                else:
                    target_pct = 3.0
                    
                exit_price = df.iloc[-1]['Close'] * (1 + target_pct/100)
                
                results.append({
                    "Ticker": f"https://finance.yahoo.com/quote/{ticker_name}",
                    "Current Price": f"${df.iloc[-1]['Close']:.2f}",
                    "Suggested Exit": f"${exit_price:.2f}",
                    "Potential Gain": f"+{target_pct}%",
                    "Confidence Score": f"{score}%",
                    "Raw Score": score, # For sorting
                    "Signals Triggered": ", ".join(signals) if signals else "None"
                })
            
            progress_bar.progress((i + 1) / total_tickers)
            
        status_text.text("Analysis Complete.")
        
        if results:
            # Sort by Score Descending
            results.sort(key=lambda x: x["Raw Score"], reverse=True)
            
            display_cols = ["Ticker", "Current Price", "Suggested Exit", "Potential Gain", "Confidence Score", "Signals Triggered"]
            
            # Common column config
            column_config = {
                "Ticker": st.column_config.LinkColumn(
                    "Ticker", display_text="https://finance\\.yahoo\\.com/quote/(.*)"
                )
            }
            
            # 1. Show Qualified Candidates
            qualified = [r for r in results if r["Raw Score"] >= CONFIDENCE_THRESHOLD]
            
            if qualified:
                st.success(f"Found {len(qualified)} potential breakout candidates (>={CONFIDENCE_THRESHOLD}%):")
                st.dataframe(
                    pd.DataFrame(qualified)[display_cols],
                    use_container_width=True,
                    column_config=column_config
                )
            else:
                st.warning(f"No stocks met the {CONFIDENCE_THRESHOLD}% confidence threshold.")

            # 2. Show Full Breakdown
            st.divider()
            st.subheader("Full Analysis Breakdown (Ranked)")
            st.dataframe(
                pd.DataFrame(results)[display_cols], 
                use_container_width=True,
                column_config=column_config
            )

if __name__ == "__main__":
    main()
