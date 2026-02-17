# 🐦 Twitter Trends Dashboard

A Flask-based web dashboard for tracking AI & Marketing keyword trends on Twitter/X.

## Features

- 📊 **Bar Chart** - Keyword volume comparison
- 🥧 **Pie Chart** - Market distribution
- 📋 **Table** - Detailed results with percentages
- 📈 **Line Chart** - Historical trends
- 🔄 **Auto-refresh** - Optional automatic updates

## Quick Start

### Option 1: Run Locally

```bash
cd twitter-trends-dashboard
chmod +x run.sh
./run.sh
```

Then open http://localhost:5000

### Option 2: Manual Run

```bash
cd twitter-trends-dashboard
pip install flask requests gunicorn
python app.py
```

## Deploy to Render.com (Free)

### 1. Push to GitHub

```bash
cd twitter-trends-dashboard
git init
git add .
git commit -m "Initial commit: Twitter Trends Dashboard"
git remote add origin https://github.com/YOUR_USERNAME/twitter-trends-dashboard.git
git push -u origin main
```

### 2. Deploy to Render

1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Add Environment Variable:
   - **Key:** `TWITTER241_API_KEY`
   - **Value:** Your RapidAPI Twitter241 API key
6. Click "Create Web Service"

### 3. Access Your Dashboard

After deployment, Render will provide a URL like:
```
https://twitter-trends-dashboard.onrender.com
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `TWITTER241_API_KEY` | RapidAPI Twitter241 API key | Provided default |
| `PORT` | Port for local development | 5000 |

### API Key

Get your free API key from:
1. [RapidAPI - Twitter241](https://rapidapi.com/davethebeast/api/twitter241)
2. Sign up (has free tier)
3. Copy your API key

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard |
| `/api/trends` | GET | Get current trend data |
| `/api/refresh` | GET | Force refresh data |

## Customization

### Add/Remove Keywords

Edit `app.py`:

```python
KEYWORDS = [
    'AI marketing',
    'ChatGPT marketing',
    'Your new keyword',  # Add here
]
```

### Change Colors

Edit `templates/index.html` - modify the Chart.js color arrays.

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML + Chart.js
- **Deployment:** Render.com (Free tier)
- **Data Source:** Twitter241 API (RapidAPI)

## License

MIT License

## Credits

- Built for OpenClaw
- Powered by Twitter241 API
