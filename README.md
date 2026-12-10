<div align="center">

# 🤖 Gold Scalping Bot (Python + MT5)

**Built in public by [Quant & Candles](https://www.youtube.com/@quantandcandles)**
Trading strategies turned into running code · Forex · Gold · Crypto · Prop firms · AI

[![YouTube](https://img.shields.io/badge/YouTube-Watch%20the%20build-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@quantandcandles)
[![Telegram](https://img.shields.io/badge/Telegram-Free%20Bots-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/quantandcandles)
[![Instagram](https://img.shields.io/badge/Instagram-Follow-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/quantandcandles)

</div>

---

## ⚡ What it does

A simple gold (XAUUSD) scalper on the 1-minute chart.

- Two closed candles in a row, same colour → trade in that direction at the next candle open
- Exits are checked only when a candle closes, never mid-candle
- At a candle close: in profit → close it. Still open after the time stop → close it, win or lose
- After a trade closes, the bot waits a few candles before looking for the next signal
- Lot size comes from a risk % of your balance

Every number above is a setting in `config.py`.

## 🚀 Setup (5 minutes)

1. Install Python 3.10+ and MetaTrader 5 from your broker
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your MT5 login, password, server and the path to `terminal64.exe`
4. Open MT5, log in once, leave it running
5. `python bot.py`

You should see `Connected | balance ...` and then `Watching XAUUSD M1 ...`

## 📦 Files

| File | Job |
|------|-----|
| `config.py` | every setting |
| `connect.py` | attaches to the right MT5 terminal and account |
| `candles.py` | pulls candles into a table |
| `entry.py` | the entry rule |
| `lot_size.py` | risk % → lot size the broker accepts |
| `trade.py` | opens and closes orders |
| `exits.py` | profit-at-close and time-stop rules |
| `bot.py` | the loop |

## 🛠️ Want this built for your own strategy?

Send me your rules, your market and your platform, and I turn it into a bot that runs on your account. MT5 EAs, Telegram signal copiers, prop firm safe bots, crypto bots.

**DM [@fxwithalex](https://t.me/fxwithalex) on Telegram**

---

<div align="center">

⚠️ **Trading involves risk.** This bot is shared for education. Test on a demo account first. You are responsible for what runs on your account.

Made with ☕ by Quant & Candles

</div>
