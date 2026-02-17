from flask import Flask, render_template, jsonify, request
import requests
import os
from datetime import datetime
from trend_tracker import (
    collect_data, add_snapshot, analyze_trends, 
    generate_report, get_telegram_message, load_history, KEYWORDS
)

app = Flask(__name__)

# Twitter API Configuration
RAPIDAPI_KEY = os.environ.get('TWITTER241_API_KEY', '74c0b63579msh65b66c5a4ea1dcfp16ebb3jsn783ad3b70f36')
RAPIDAPI_HOST = 'twitter241.p.rapidapi.com'

# Keywords to track
KEYWORDS = [
    'AI marketing',
    'ChatGPT marketing',
    'Claude AI',
    'marketing automation',
    'AI tools',
    'AI content',
    'DeFi marketing',
    'crypto marketing',
    'Web3 marketing',
    'blockchain marketing'
]

def search_twitter(query, count=20):
    """Search Twitter and return tweet count"""
    try:
        url = f"https://{RAPIDAPI_HOST}/search-v3"
        params = {
            'query': query,
            'type': 'Top',
            'count': count
        }
        headers = {
            'X-RapidAPI-Key': RAPIDAPI_KEY,
            'X-RapidAPI-Host': RAPIDAPI_HOST
        }
        response = requests.get(url, params=params, headers=headers, timeout=10)
        if response.status_code == 200:
            tweet_count = response.text.count('"tweet_results"')
            return tweet_count
        else:
            return 0
    except Exception as e:
        print(f"Error searching {query}: {e}")
        return 0

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/trends')
def trends_api():
    """API endpoint for current trend data"""
    data = collect_data()
    return jsonify({
        'timestamp': datetime.now().isoformat(),
        'data': data
    })

@app.route('/api/refresh')
def refresh():
    """Manual refresh endpoint - collects new data and updates history"""
    data = collect_data()
    add_snapshot(data)
    return jsonify({
        'status': 'success',
        'timestamp': datetime.now().isoformat(),
        'data': data
    })

@app.route('/api/analyze')
def analyze():
    """Get trend analysis from historical data"""
    analysis, error = analyze_trends()
    if error:
        return jsonify({'status': 'error', 'message': error})
    return jsonify({
        'status': 'success',
        'analysis': analysis
    })

@app.route('/api/history')
def history():
    """Get historical data"""
    return jsonify(load_history())

@app.route('/api/report')
def report():
    """Get formatted text report"""
    return jsonify({
        'status': 'success',
        'report': get_telegram_message()
    })

@app.route('/api/detailed')
def detailed():
    """Collect detailed tweet data for sentiment analysis"""
    keywords = request.args.get('keywords', '').split(',') if request.args.get('keywords') else None
    if keywords == ['']:
        keywords = None
    
    # Collect data (this takes time)
    print("📡 Collecting detailed tweet data...")
    detailed_data = collect_detailed_data(keywords)
    
    # Analyze sentiment
    analysis = analyze_sentiment(detailed_data)
    
    return jsonify({
        'status': 'success',
        'data': detailed_data,
        'analysis': analysis
    })

@app.route('/api/collect', methods=['POST'])
def collect():
    """Force collect fresh data (bypasses cache)"""
    # Add random delay to force fresh API calls
    time.sleep(random.uniform(5, 10))
    data = collect_data()
    add_snapshot(data)
    return jsonify({
        'status': 'success',
        'timestamp': datetime.now().isoformat(),
        'data': data
    })

@app.route('/api/alert', methods=['POST'])
def send_alert():
    """Send Telegram alert (call this from cron)"""
    message = get_telegram_message()
    telegram_token = os.environ.get('TELEGRAM_BOT_TOKEN')
    chat_id = os.environ.get('TELEGRAM_CHAT_ID')
    
    if not telegram_token or not chat_id:
        return jsonify({
            'status': 'error',
            'message': 'TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID required'
        })
    
    url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"
    payload = {
        'chat_id': chat_id,
        'text': f"🔔 **Twitter Trend Alert**\n\n{message}",
        'parse_mode': 'Markdown'
    }
    
    try:
        response = requests.post(url, json=payload)
        return jsonify({'status': 'success', 'response': response.json()})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
