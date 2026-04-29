import sys
import pandas as pd
import ccxt
from strategies.ma_crossover import ma_crossover
from strategies.rsi import rsi_strategy
from strategies.bollinger import bollinger_strategy
from risk.risk_manager import apply_risk_controls

def run_backtest(symbol="BTC/USDT", timeframe="1h", limit=500):
    exchange = ccxt.binance()
    ohlcv = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
    df = pd.DataFrame(ohlcv, columns=['time','open','high','low','close','volume'])
    df['time'] = pd.to_datetime(df['time'], unit='ms')

    strategies = {
        "MA Crossover": ma_crossover,
        "RSI": rsi_strategy,
        "Bollinger Bands": bollinger_strategy
    }

    results = {}
    for name, strategy in strategies.items():
        df_copy = df.copy()
        df_copy = strategy(df_copy)
        df_copy = apply_risk_controls(df_copy)
        total_return = (df_copy['close'].iloc[-1] - df_copy['close'].iloc[0]) / df_copy['close'].iloc[0]
        results[name] = {"Total Return (%)": round(total_return*100, 2)}

    return pd.DataFrame(results).T

def run_backtest_config(config):
    """
    Wrapper so app.py can pass in a config dict.
    """
    symbol = config.get("symbol", "BTC/USDT")
    timeframe = config.get("timeframe", "1h")
    limit = config.get("limit", 500)
    return run_backtest(symbol, timeframe, limit)

def main():
    """
    Allows running from the command line directly.
    """
    print("Starting backtest...")
    df_results = run_backtest()
    print(df_results)
    log_backtest_results(df_results)

def log_backtest_results(results_df):
    timestamp = datetime.datetime.now().isoformat()
    with open("backtest_log.txt", "a") as f:
        f.write(f"{timestamp}\n")
        f.write(results_df.to_string())
        f.write("\n\n")

if __name__ == "__main__":
    # If run directly: python3 backtest/backtester.py [symbol] [timeframe] [limit]
    if len(sys.argv) > 1:
        symbol = sys.argv[1]
        timeframe = sys.argv[2] if len(sys.argv) > 2 else "1h"
        limit = int(sys.argv[3]) if len(sys.argv) > 3 else 500
        print(run_backtest(symbol, timeframe, limit))
    else:
        main()

