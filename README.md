<div align="center">

<img src="assets/banner.gif" alt="Gold Scalping Bot: opens and closes gold trades by itself" width="100%">

<br><br>

<a href="https://github.com/quantandcandles/gold-scalping-bot/archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/⬇_DOWNLOAD_THE_FREE_BOT-FFB31F?style=for-the-badge&labelColor=FFB31F" alt="Download The Free Bot" height="42"></a>&nbsp;
<a href="https://youtu.be/J7ap-A69sJg"><img src="https://img.shields.io/badge/▶_WATCH_THE_BUILD-FF0000?style=for-the-badge&labelColor=FF0000" alt="Watch the build on YouTube" height="42"></a>

<br>

![price](https://img.shields.io/badge/price-free-17B567?style=flat-square)
![language](https://img.shields.io/badge/language-Python_3.10%2B-3776AB?style=flat-square)
![platform](https://img.shields.io/badge/platform-MetaTrader_5-0A5FA8?style=flat-square)
![setup](https://img.shields.io/badge/setup-about_5_minutes-FFB31F?style=flat-square)
![market](https://img.shields.io/badge/market-XAUUSD-111827?style=flat-square)

[![YouTube](https://img.shields.io/badge/YouTube-Subscribe-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@quantandcandles)
[![Telegram](https://img.shields.io/badge/Telegram-Free%20Bots-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/quantandcandles)
[![Instagram](https://img.shields.io/badge/Instagram-Follow-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/quantandcandles)

**[What it does](#-what-it-does)** · **[Setup](#-setup)** · **[Settings](#%EF%B8%8F-settings)** · **[Files](#-files)** · **[Custom bots](#%EF%B8%8F-want-a-bot-for-your-own-strategy)**

</div>

---

## ⚡ What it does

A simple gold (XAUUSD) scalper on the 1-minute chart. It opens the trade, manages it and closes it by itself.

<img src="assets/how-it-works.png" alt="Example of what the terminal shows while the bot runs" width="100%">

| Step | What happens |
|---|---|
| 🟢 **Entry** | two closed candles in a row, same colour → trade in that direction at the next candle open |
| 🔴 **Exit** | checked only when a candle closes, never mid-candle. In profit → close it. Still open after the time stop → close it, win or lose |
| ⏳ **Pause** | after a trade closes, the bot waits a few candles before looking for the next signal |
| ⚖️ **Lot size** | comes from a risk % of your balance |

---

## 🚀 Setup

**1.** Install **Python 3.10+** and **MetaTrader 5** from your broker

**2.** Open a terminal in the bot folder and install what it needs

```bash
pip install -r requirements.txt
```

**3.** Copy `.env.example` to `.env` and fill in your MT5 login, password, server and the path to `terminal64.exe`

**4.** Open MT5, log in once and leave it running

**5.** Start the bot

```bash
python bot.py
```

You should see `Connected | balance ...` and then `Watching XAUUSD M1 ...` ✅

> [!WARNING]
> Never share your `.env` file. Your account password is inside.

> [!TIP]
> Run it on a demo account first.

---

## ⚙️ Settings

Everything is in `config.py`. Change the numbers there, not in the bot code.

| Setting | Default | What it does |
|---------|:-------:|--------------|
| `SYMBOL` | `XAUUSD` | what it trades |
| `TIMEFRAME` | `M1` | candle size the bot watches |
| `CANDLES_IN_A_ROW` | `2` | closed candles of the same colour needed for a trade |
| `PROFIT_BUFFER_POINTS` | `10` | profit in points needed to close at a candle close |
| `TIME_STOP_CANDLES` | `1` | close after this many candles, win or lose |
| `COOLDOWN_CANDLES` | `2` | candles to wait after a trade |
| `RISK_PERCENT` | `1.0` | % of balance used to work out the lot size |

---

## 📦 Files

<details>
<summary><b>See what every file does</b></summary>

<br>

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

</details>

---

## 🛠️ Want a bot for your own strategy?

Send me your rules, your market and your platform, and I turn it into a bot that runs on your account.

✅ MT5 EAs  ✅ Telegram signal copiers  ✅ Prop firm safe bots  ✅ Crypto bots

[![DM on Telegram](https://img.shields.io/badge/DM_%40fxwithalex-Tell_me_your_strategy-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/fxwithalex)

---

<div align="center">

### Did it help you? Give it a ⭐

**More free bots:** [on Telegram](https://t.me/quantandcandles) · **How they are built:** [on YouTube](https://www.youtube.com/@quantandcandles)

⚠️ **Trading involves risk.** This bot is shared for education. Test on a demo account first. You are responsible for what runs on your account.

**Built by [Quant & Candles](https://www.youtube.com/@quantandcandles)**

</div>
