# trade.py - open and close market orders

import MetaTrader5 as mt5
import config


def open_trade(side, lots):
    info = mt5.symbol_info(config.SYMBOL)
    tick = mt5.symbol_info_tick(config.SYMBOL)
    price = tick.ask if side == "buy" else tick.bid
    req = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": config.SYMBOL,
        "volume": lots,
        "type": mt5.ORDER_TYPE_BUY if side == "buy" else mt5.ORDER_TYPE_SELL,
        "price": price,
        "deviation": 20,
        "magic": config.MAGIC,
        "comment": config.COMMENT,
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": _filling(info),
    }
    res = mt5.order_send(req)
    if res.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"open failed: {res.retcode} {res.comment}")
        return None
    print(f"OPENED {side.upper()} {lots} @ {res.price}")
    return res.order


def close_trade(pos):
    info = mt5.symbol_info(config.SYMBOL)
    tick = mt5.symbol_info_tick(config.SYMBOL)
    is_buy = pos.type == mt5.POSITION_TYPE_BUY
    req = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": config.SYMBOL,
        "volume": pos.volume,
        "type": mt5.ORDER_TYPE_SELL if is_buy else mt5.ORDER_TYPE_BUY,
        "position": pos.ticket,
        "price": tick.bid if is_buy else tick.ask,
        "deviation": 20,
        "magic": config.MAGIC,
        "comment": config.COMMENT,
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": _filling(info),
    }
    res = mt5.order_send(req)
    if res.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"close failed: {res.retcode} {res.comment}")
        return False
    print(f"CLOSED #{pos.ticket} profit {pos.profit:+.2f}")
    return True


def my_position():
    for p in mt5.positions_get(symbol=config.SYMBOL) or []:
        if p.magic == config.MAGIC:
            return p
    return None


def _filling(info):
    # pick a filling mode the broker allows
    # filling_mode is a bit mask: 1 = FOK allowed, 2 = IOC allowed
    if info.filling_mode & 1:
        return mt5.ORDER_FILLING_FOK
    if info.filling_mode & 2:
        return mt5.ORDER_FILLING_IOC
    return mt5.ORDER_FILLING_RETURN
