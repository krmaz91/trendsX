from flask import Flask, render_template, jsonify, request
import requests
import os
import time
from datetime import datetime
from trend_tracker import (
    collect_data, add_snapshot, analyze_trends, 
    generate_report, get_telegram_message, load_history
)

app = Flask(__name__)

# Twitter API Configuration
RAPIDAPI_KEY = os.environ.get('TWITTER241_API_KEY', '74c0b63579msh65b66c5a4ea1dcfp16ebb3jsn783ad3b70f36')
RAPIDAPI_HOST = 'twitter241.p.rapidapi.com'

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

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/trends')
def trends_api():
    """API endpoint for current trend data"""
    try:
        data = collect_data()
        return jsonify({
            'timestamp': datetime.now().isoformat(),
            'data': data
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/api/refresh')
def refresh():
    """Manual refresh endpoint - collects new data and updates history"""
    try:
        data = collect_data()
        add_snapshot(data)
        return jsonify({
            'status': 'success',
            'timestamp': datetime.now().isoformat(),
            'data': data
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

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

@app.route('/api/keywords')
def keywords():
    """Get list of tracked keywords"""
    return jsonify({'keywords': KEYWORDS})

@app.route('/api/alert', methods=['POST'])
def send_alert():
    """Send Telegram alert"""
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
