# candles.py - pull the last N candles into a pandas table

import MetaTrader5 as mt5
import pandas as pd
import config

TF = {"M1": mt5.TIMEFRAME_M1, "M5": mt5.TIMEFRAME_M5, "M15": mt5.TIMEFRAME_M15,
      "H1": mt5.TIMEFRAME_H1}


def get_candles(n=100):
    rates = mt5.copy_rates_from_pos(config.SYMBOL, TF[config.TIMEFRAME], 0, n)
    df = pd.DataFrame(rates)
    df["time"] = pd.to_datetime(df["time"], unit="s")
    return df                      # last row = the candle still forming


def last_closed_time():
    return get_candles(2)["time"].iloc[-2]
