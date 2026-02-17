#!/bin/bash
# Telegram Alert Script for Twitter Trends
# Run this via cron to send periodic alerts

# Set working directory
cd /home/orangepi/.openclaw/workspace/twitter-trends-dashboard

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Check for required environment variables
if [ -z "$TELEGRAM_BOT_TOKEN" ] || [ -z "$TELEGRAM_CHAT_ID" ]; then
    echo "Error: TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set"
    exit 1
fi

# Collect data and send alert
echo "📡 Collecting Twitter trend data..."
python trend_tracker.py

echo ""
echo "🔔 Sending Telegram alert..."
curl -s -X POST http://localhost:5000/api/alert

echo ""
echo "✅ Alert sent!"
