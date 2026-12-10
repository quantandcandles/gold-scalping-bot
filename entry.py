# entry.py - two closed candles same colour -> trade that direction

import config


def get_signal(df):
    closed = df.iloc[:-1]                       # drop the forming candle
    last = closed.tail(config.CANDLES_IN_A_ROW)
    green = (last["close"] > last["open"]).all()
    red   = (last["close"] < last["open"]).all()
    if green:
        return "buy"
    if red:
        return "sell"
    return None
