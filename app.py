#!/usr/bin/env python3
import sys

def run_dashboard():
    import streamlit as st
    from dashboard.broker_settings import run_broker_settings_tab
    from dashboard.trade_log import run_trade_log_tab

    st.sidebar.title("Navigation")
    choice = st.sidebar.radio("Go to", ["Broker Settings", "Trade Log"])
    if choice == "Broker Settings":
        run_broker_settings_tab()
    elif choice == "Trade Log":
        run_trade_log_tab()

def run_live():
    from live.live_loop import run_live_loop
    from config.bot_settings import load_config
    config = load_config("config/config_dev.yaml")
    run_live_loop(config)

def run_backtest():
    from backtest.backtester import run_backtest_config
    from config.bot_settings import load_config
    config = load_config("config/config_dev.yaml")
    results = run_backtest_config(config)
    print(results)

def main():
    if len(sys.argv) > 1:
        mode = sys.argv[1]
        if mode == "live":
            run_live()
        elif mode == "backtest":
            run_backtest()
        else:
            print("Unknown mode. Use: python3 app.py [live|backtest]")
    else:
        run_dashboard()

if __name__ == "__main__":
    main()

