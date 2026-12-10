# exits.py - the two exit rules, checked only at a candle close

import MetaTrader5 as mt5
import config


def should_close(pos, candles_since_open):
    """Called once per new candle. Returns a reason to close, or None."""
    info = mt5.symbol_info(config.SYMBOL)
    tick = mt5.symbol_info_tick(config.SYMBOL)
    buffer = config.PROFIT_BUFFER_POINTS * info.point

    in_profit = (pos.type == mt5.POSITION_TYPE_BUY and tick.bid >= pos.price_open + buffer) or \
                (pos.type == mt5.POSITION_TYPE_SELL and tick.ask <= pos.price_open - buffer)
    if in_profit:
        return "profit at candle close"
    if candles_since_open >= config.TIME_STOP_CANDLES:
        return "time stop"
    return None
