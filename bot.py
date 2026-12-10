# bot.py - the loop that ties everything together. Run:  python bot.py

import time
import config
from connect import connect
from candles import get_candles, last_closed_time
from entry import get_signal
from lot_size import lot_size
from trade import open_trade, close_trade, my_position
from exits import should_close


def run():
    connect()
    last_candle = last_closed_time()
    candles_since_open = 0      # candles closed while a trade is open
    cooldown = 0                # candles still to wait after a trade closed
    print(f"Watching {config.SYMBOL} {config.TIMEFRAME} ...")

    while True:
        now_candle = last_closed_time()
        if now_candle != last_candle:           # a candle just closed
            last_candle = now_candle
            pos = my_position()

            if pos:
                candles_since_open += 1
                reason = should_close(pos, candles_since_open)
                if reason:
                    print(f"exit: {reason}")
                    if close_trade(pos):
                        candles_since_open = 0
                        cooldown = config.COOLDOWN_CANDLES
            elif cooldown > 0:
                cooldown -= 1
                print(f"cooldown: {cooldown} candle(s) left")
            else:
                df = get_candles(100)
                side = get_signal(df)
                if side:
                    open_trade(side, lot_size(df))
                    candles_since_open = 0

        time.sleep(config.LOOP_SECONDS)


if __name__ == "__main__":
    run()
