# 🐦 Twitter Trends Dashboard

A Flask-based web dashboard for tracking AI & Marketing keyword trends on Twitter/X with historical analysis and Telegram alerts.

## Features

- 📊 **Bar Chart** - Keyword volume comparison
- 📈 **Historical Tracking** - 48-hour trend analysis
- 🔔 **Telegram Alerts** - Get notified of trend spikes
- 📉 **Rank Analysis** - Track position changes over time
- 🆕 **New Entry Detection** - Spot emerging keywords
- 📊 **Velocity Tracking** - See what's rising/falling

## Quick Start

### Run Locally

```bash
cd twitter-trends-dashboard
chmod +x run.sh
./run.sh
```

Then open http://localhost:5000

### Manual Run

```bash
pip install flask requests gunicorn
python app.py
```

---

## 📊 Historical Trends

The dashboard now tracks **48-hour trends** instead of absolute numbers:

| Metric | Description |
|--------|-------------|
| **Rank Change** | Keyword moved from #3 → #1 |
| **Velocity** | Rising fast, stable, or declining |
| **New Entries** | First appearance of a keyword |
| **Top Performer** | Biggest gainer |

---

## 🔔 Telegram Alerts

### Setup

1. **Create a Telegram Bot**
   - Message @BotFather on Telegram
   - Run `/newbot`
   - Copy your Bot Token

2. **Get Chat ID**
   - Add bot to your group/channel
   - Message @userinfobot to get your Chat ID

3. **Set Environment Variables**

   **Local (.env file):**
   ```bash
   TELEGRAM_BOT_TOKEN=your_bot_token
   TELEGRAM_CHAT_ID=your_chat_id
   ```

   **Render.com:**
   - Add to Environment Variables:
     - `TELEGRAM_BOT_TOKEN`
     - `TELEGRAM_CHAT_ID`

### Send Alert

```bash
# Local (server must be running)
./send_alert.sh

# Or via API
curl -X POST http://localhost:5000/api/alert
```

### Alert Format

```
🔔 **Twitter Trend Alert**

📈 **RISING FAST:**
   🔥 Claude AI: #3 → #1 (+2)
   📈 AI automation: #5 → #2 (+3)

📉 **DECLINING:**
   📉 DeFi marketing: #4 → #7 (-3)

🆕 **NEW ENTRY:**
   ✨ AI content creation: 15 tweets

➡️ **STABLE (5 keywords):**
   AI tools, ChatGPT marketing, ...

🏆 **TOP PERFORMER:** Claude AI (+2 positions)
```

---

## ⏱️ Cron Setup (Automatic Monitoring)

### Add to Crontab

```bash
crontab -e

# Add these lines:
# Every 6 hours
0 */6 * * * cd /path/to/twitter-trends-dashboard && ./send_alert.sh >> /var/log/trends_alert.log 2>&1

# Every 12 hours
0 */12 * * * cd /path/to/twitter-trends-dashboard && python trend_tracker.py >> /var/log/trends.log 2>&1
```

---

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard |
| `/api/trends` | GET | Current trend data |
| `/api/refresh` | GET | Collect data + update history |
| `/api/analyze` | GET | Get trend analysis |
| `/api/history` | GET | Get historical data |
| `/api/report` | GET | Get formatted report |
| `/api/alert` | POST | Send Telegram alert |

---

## 🛠️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `TWITTER241_API_KEY` | RapidAPI Twitter241 key | Yes |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token | For alerts |
| `TELEGRAM_CHAT_ID` | Telegram chat ID | For alerts |
| `PORT` | Local dev port | No (default: 5000) |

### Keywords

Edit `app.py` or `trend_tracker.py`:

```python
KEYWORDS = [
    'AI marketing',
    'ChatGPT marketing',
    'Claude AI',
    'Your keyword here',
]
```

---

## 🚀 Deploy to Render.com

### 1. Push to GitHub

```bash
git add .
git commit -m "Add historical trends and Telegram alerts"
git push origin main
```

### 2. Deploy

1. Go to [Render Dashboard](https://dashboard.render.com)
2. New → Web Service
3. Connect your GitHub repo
4. Configure:
   - **Build:** `pip install -r requirements.txt`
   - **Start:** `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Add Environment Variables:
   - `TWITTER241_API_KEY`
   - `TELEGRAM_BOT_TOKEN` (optional)
   - `TELEGRAM_CHAT_ID` (optional)
6. Create Web Service

---

## 📂 Files

| File | Description |
|------|-------------|
| `app.py` | Flask web server |
| `trend_tracker.py` | Data collection & analysis |
| `templates/index.html` | Dashboard UI |
| `send_alert.sh` | Telegram alert script |
| `data/` | Historical data storage |

---

## 🔒 Security Notes

- ⚠️ Never commit API keys to GitHub
- ⚠️ Use environment variables for secrets
- ⚠️ Rotate API keys periodically
- ⚠️ Revoke unused tokens

---

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML + Chart.js
- **Deployment:** Render.com (Free tier)
- **Data Source:** Twitter241 API (RapidAPI)
- **Alerts:** Telegram Bot API

---

## License

MIT License
