import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Solana Arb Dashboard", layout="wide")

st.title("Solana Arb Paper Trading Dashboard")
st.caption("Lightweight monitoring app for scanner outputs")

DATA_DIR = Path("data")

def load_csv(filename):
    path = DATA_DIR / filename
    if path.exists():
        try:
            return pd.read_csv(path)
        except Exception as e:
            st.error(f"Failed to read {filename}: {e}")
            return pd.DataFrame()
    return pd.DataFrame()

paper_summary = load_csv("paper_trade_summary.csv")
paper_trades = load_csv("paper_trades.csv")
trigger_candidates = load_csv("trigger_candidates.csv")
confirmation_summary = load_csv("confirmation_summary.csv")
route_watchlist = load_csv("route_watchlist.csv")
top_candidates = load_csv("top_candidates.csv")

st.subheader("Overview")

col1, col2, col3, col4 = st.columns(4)

if not paper_summary.empty:
    latest = paper_summary.iloc[-1]

    col1.metric("Paper Trades", int(latest.get("total_trades", 0)))
    col2.metric("Win Rate", f"{latest.get('win_rate', 0):.2%}" if pd.notna(latest.get("win_rate", None)) else "N/A")
    col3.metric("Total PnL (SOL)", f"{latest.get('total_pnl_sol', 0):.4f}")
    col4.metric("Avg Trade PnL (SOL)", f"{latest.get('avg_pnl_sol', 0):.4f}")
else:
    col1.metric("Paper Trades", "N/A")
    col2.metric("Win Rate", "N/A")
    col3.metric("Total PnL (SOL)", "N/A")
    col4.metric("Avg Trade PnL (SOL)", "N/A")

st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Paper Trades",
    "Trigger Candidates",
    "Confirmation Summary",
    "Watchlist",
    "Top Candidates"
])

with tab1:
    st.subheader("Paper Trade Summary")
    if not paper_summary.empty:
        st.dataframe(paper_summary, use_container_width=True)
    else:
        st.info("No paper_trade_summary.csv found or file is empty.")

    st.subheader("Paper Trades")
    if not paper_trades.empty:
        st.dataframe(paper_trades.sort_index(ascending=False), use_container_width=True)
    else:
        st.info("No paper_trades.csv found or file is empty.")

with tab2:
    st.subheader("Trigger Candidates")
    if not trigger_candidates.empty:
        st.dataframe(trigger_candidates, use_container_width=True)
    else:
        st.info("No trigger_candidates.csv found or file is empty.")

with tab3:
    st.subheader("Confirmation Summary")
    if not confirmation_summary.empty:
        st.dataframe(confirmation_summary, use_container_width=True)
    else:
        st.info("No confirmation_summary.csv found or file is empty.")

with tab4:
    st.subheader("Route Watchlist")
    if not route_watchlist.empty:
        st.dataframe(route_watchlist, use_container_width=True)
    else:
        st.info("No route_watchlist.csv found or file is empty.")

with tab5:
    st.subheader("Top Candidates")
    if not top_candidates.empty:
        st.dataframe(top_candidates, use_container_width=True)
    else:
        st.info("No top_candidates.csv found or file is empty.")
