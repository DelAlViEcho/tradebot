#!/usr/bin/env python3
import sys
import datetime

def run_dashboard():
    import streamlit as st
    from dashboard.broker_settings import run_broker_settings_tab
    from dashboard.trade_log import run_trade_log_tab
    from healthcheck import run_healthcheck
    from config.bot_settings import load_config

    st.sidebar.title("Navigation")
    choice = st.sidebar.radio("Go to", ["Broker Settings", "Trade Log", "Health Check"])

    if choice == "Broker Settings":
        run_broker_settings_tab()
    elif choice == "Trade Log":
        run_trade_log_tab()
    elif choice == "Health Check":
        # 1. Load threshold from config
        config = load_config("config/config_dev.yaml")
        threshold_minutes = config.get("healthcheck", {}).get("threshold_minutes", 10)

        # 2. Initialize defaults so variables always exist
        status, message, latest_ts, threshold = "ERROR", "Healthcheck not run", None, threshold_minutes

        # 3. Try running healthcheck
        try:
            status, message, latest_ts, threshold = run_healthcheck(threshold_minutes)
        except Exception as e:
            message = f"Healthcheck failed: {e}"

        # 4. Display results
        st.subheader("Ingestion Health Status")

        if status == "OK":
            st.success(f"✅ Healthy — {message}")
        elif status == "WARNING":
            st.warning(f"⚠️ Lagging — {message}")
        else:
            st.error(f"❌ Error — {message}")

        if latest_ts:
            st.info(f"Last trade timestamp: {latest_ts}")

            import matplotlib.pyplot as plt
            age_minutes = (datetime.datetime.utcnow() - latest_ts).total_seconds() / 60

            st.subheader("Ingestion Age (minutes)")
            fig, ax = plt.subplots()
            ax.bar(["Age"], [age_minutes], color="skyblue")
            ax.axhline(y=threshold, color="red", linestyle="--", label=f"Threshold ({threshold} min)")
            ax.set_ylabel("Minutes since last trade")
            ax.set_title("Ingestion Age vs Threshold")
            ax.legend()
            st.pyplot(fig)

        # 5. Download report
        report_text = f"Status: {status}\nMessage: {message}\nLast trade: {latest_ts}\nThreshold: {threshold} minutes"
        st.download_button(
            label="Download Health Report",
            data=report_text.encode("utf-8"),
            file_name="healthcheck_report.txt",
            mime="text/plain"
        )


def run_live():
    from live.live_loop import run_live_loop
    from config.bot_settings import load_config
    config = load_config("config/config_dev.yaml")
    run_live_loop(config)

def run_backtest():
    from backtest.backtester import run_backtest_config, log_backtest_results
    from config.bot_settings import load_config
    config = load_config("config/config_dev.yaml")
    results_df, equity_curves, equity_df = run_backtest_config(config)
    print(results_df)
    log_backtest_results(results_df)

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

