# config.py - every setting in one place. Change these, not the bot code.

SYMBOL    = "XAUUSD"
TIMEFRAME = "M1"          # candle size the bot watches

# entry: this many closed candles in a row, same colour -> trade in that direction
CANDLES_IN_A_ROW = 2

# exits are checked only when a candle closes, never mid-candle
# exit 1: at a candle close, if the trade is in profit by this many points, close it
PROFIT_BUFFER_POINTS = 10
# exit 2: if still open after this many candle closes, close at market, win or lose
TIME_STOP_CANDLES = 1

# after a trade closes, wait this many candles before looking for a new signal
COOLDOWN_CANDLES = 2

# money: risk this % of balance per trade. The "risk distance" is 1 x ATR(14),
# because the time stop has no fixed stop-loss price.
RISK_PERCENT = 1.0
ATR_PERIOD   = 14

MAGIC   = 240001          # tag so the bot only touches its own trades
COMMENT = "gold_scalper"
LOOP_SECONDS = 1          # how often the bot checks for a new candle
