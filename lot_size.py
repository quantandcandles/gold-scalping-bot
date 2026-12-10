# lot_size.py - turn "1% of balance" into a lot size the broker accepts

import MetaTrader5 as mt5
import config


def atr(df, period=config.ATR_PERIOD):
    high, low, close = df["high"], df["low"], df["close"]
    prev_close = close.shift(1)
    tr = (high - low).combine(abs(high - prev_close), max).combine(abs(low - prev_close), max)
    return tr.rolling(period).mean().iloc[-2]      # ATR of the last closed candle


def lot_size(df):
    info = mt5.symbol_info(config.SYMBOL)
    balance = mt5.account_info().balance
    risk_money = balance * config.RISK_PERCENT / 100
    risk_points = atr(df) / info.point                 # assumed risk distance = 1 x ATR
    money_per_point_per_lot = info.trade_tick_value / (info.trade_tick_size / info.point)
    lots = risk_money / (risk_points * money_per_point_per_lot)
    lots = max(info.volume_min, min(info.volume_max, lots))
    lots = round(lots / info.volume_step) * info.volume_step
    return round(lots, 2)
