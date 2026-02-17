from flask import Flask, render_template, jsonify
import requests
import os
from datetime import datetime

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
            data = response.json()
            # Count tweet entries
            text = response.text
            tweet_count = text.count('"tweet_results"')
            return tweet_count
        else:
            return 0
    except Exception as e:
        print(f"Error searching {query}: {e}")
        return 0

def get_trending_data():
    """Get trending data for all keywords"""
    results = {}
    for keyword in KEYWORDS:
        count = search_twitter(keyword, 10)
        results[keyword] = count
    return results

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/trends')
def trends_api():
    """API endpoint for trend data"""
    data = get_trending_data()
    return jsonify({
        'timestamp': datetime.now().isoformat(),
        'data': data
    })

@app.route('/api/refresh')
def refresh():
    """Manual refresh endpoint"""
    data = get_trending_data()
    return jsonify({
        'status': 'success',
        'timestamp': datetime.now().isoformat(),
        'data': data
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
