import streamlit as st

# Production tabs
from .trade_log import run_trade_log_tab
from .broker_settings import run_broker_settings_tab

# Dev/synthetic bootstrap
try:
    from dev_bootstrap import bootstrap_dev
except ImportError:
    bootstrap_dev = None

# Evaluation panel
import re
import pandas as pd

LOG_FILE = "logs/evaluate.log"

def parse_eval_log():
    records = []
    try:
        with open(LOG_FILE) as f:
            for line in f:
                if "acc=" in line:
                    match = re.search(r"acc=(\d\.\d+), prec=(\d\.\d+), rec=(\d\.\d+)", line)
                    if match:
                        acc, prec, rec = match.groups()
                        records.append({
                            "accuracy": float(acc),
                            "precision": float(prec),
                            "recall": float(rec)
                        })
    except FileNotFoundError:
        pass
    return pd.DataFrame(records)

def run_evaluation_tab():
    st.title("Model Evaluation")
    df = parse_eval_log()
    if not df.empty:
        st.subheader("Metrics Table")
        st.dataframe(df)
        st.subheader("Accuracy / Precision / Recall Trends")
        st.line_chart(df[["accuracy","precision","recall"]])
    else:
        st.write("No evaluation results found. Run evaluate.py first.")

def main():
