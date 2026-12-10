# connect.py - attach to the right MT5 terminal and make sure it's on our account

import os
import MetaTrader5 as mt5
from dotenv import load_dotenv
import config


def connect():
    load_dotenv()
    login = int(os.getenv("MT5_LOGIN"))
    path = os.getenv("MT5_PATH")

    # attach to the terminal at MT5_PATH (so we never grab a different broker's MT5)
    if not mt5.initialize(path=path):
        raise SystemExit(f"MT5 initialize failed: {mt5.last_error()}")

    # only log in if the terminal is not already on this account
    acc = mt5.account_info()
    if acc is None or acc.login != login:
        ok = mt5.login(login, password=os.getenv("MT5_PASSWORD"), server=os.getenv("MT5_SERVER"))
        if not ok:
            raise SystemExit(f"MT5 login failed: {mt5.last_error()}")
        acc = mt5.account_info()

    if not mt5.symbol_select(config.SYMBOL, True):
        raise SystemExit(f"Symbol {config.SYMBOL} not found on this broker")
    print(f"Connected | balance {acc.balance:.2f} {acc.currency}")
    return acc
