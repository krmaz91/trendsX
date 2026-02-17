import requests
import json
import os
from datetime import datetime, timedelta
from collections import OrderedDict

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

# Data storage
DATA_FILE = 'data/trends_history.json'
HISTORY_FILE = 'data/trends_history_48h.json'

import requests
import json
import os
import time
import random
from datetime import datetime, timedelta
from collections import OrderedDict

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

# Data storage
DATA_FILE = 'data/trends_history.json'
HISTORY_FILE = 'data/trends_history_48h.json'

def search_twitter(query, count=10):
    """Search Twitter with cache-busting and delays"""
    try:
        url = f"https://{RAPIDAPI_HOST}/search-v3"
        # Use "Latest" for real-time data, add random param to bypass cache
        params = {
            'query': query,
            'type': 'Latest',  # Changed from "Top" to "Latest"
            'count': count,
            'cursor': str(random.randint(1000000, 9999999))  # Cache busting
        }
        headers = {
            'X-RapidAPI-Key': RAPIDAPI_KEY,
            'X-RapidAPI-Host': RAPIDAPI_HOST
        }
        response = requests.get(url, params=params, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.text.count('"tweet_results"')
        return 0
    except Exception as e:
        print(f"Error searching {query}: {e}")
        return 0

def search_twitter_detailed(query, count=5):
    """Search Twitter and return detailed tweet data"""
    try:
        url = f"https://{RAPIDAPI_HOST}/search-v3"
        params = {
            'query': query,
            'type': 'Latest',
            'count': count,
            'cursor': str(random.randint(1000000, 9999999))
        }
        headers = {
            'X-RapidAPI-Key': RAPIDAPI_KEY,
            'X-RapidAPI-Host': RAPIDAPI_HOST
        }
        response = requests.get(url, params=params, headers=headers, timeout=15)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"Error searching {query}: {e}")
        return None

def collect_detailed_data(keywords=None):
    """Collect detailed tweet data for analysis"""
    if keywords is None:
        keywords = KEYWORDS
    
    detailed_data = {
        'timestamp': datetime.now().isoformat(),
        'tweets': [],
        'keywords_found': []
    }
    
    for i, keyword in enumerate(keywords):
        print(f"   Collecting: {keyword}")
        data = search_twitter_detailed(keyword, 5)
        if data:
            detailed_data['keywords_found'].append(keyword)
            # Parse tweets from response
            entries = data.get('timeline', {}).get('instructions', [{}])[0].get('entries', [])
            for entry in entries[:5]:
                tweet_info = {}
                content = entry.get('content', {})
                tweet_data = content.get('tweet_results', {}).get('result', {})
                details = tweet_data.get('details', {})
                core = tweet_data.get('core', {}).get('user_results', {}).get('result', {})
                
                tweet_info['keyword'] = keyword
                tweet_info['text'] = details.get('full_text', '')[:280]
                tweet_info['created_at'] = details.get('created_at_ms', 0)
                tweet_info['views'] = tweet_data.get('views', {}).get('count', 0)
                tweet_info['likes'] = tweet_data.get('counts', {}).get('favorite_count', 0)
                tweet_info['retweets'] = tweet_data.get('counts', {}).get('retweet_count', 0)
                
                # User info
                user_core = core.get('core', {})
                tweet_info['username'] = user_core.get('screen_name', '')
                tweet_info['followers'] = core.get('relationship_counts', {}).get('followers', 0)
                tweet_info['verified'] = core.get('verification', {}).get('is_blue_verified', False)
                
                if tweet_info['text']:
                    detailed_data['tweets'].append(tweet_info)
        
        # Delay between keywords
        if i < len(keywords) - 1:
            delay = random.uniform(3, 5)
            time.sleep(delay)
    
    return detailed_data

def analyze_sentiment(detailed_data):
    """Analyze sentiment from detailed tweet data"""
    if not detailed_data.get('tweets'):
        return None
    
    tweets = detailed_data['tweets']
    
    # Categorize by keywords
    keyword_tweets = {}
    for tweet in tweets:
        kw = tweet.get('keyword', 'unknown')
        if kw not in keyword_tweets:
            keyword_tweets[kw] = []
        keyword_tweets[kw].append(tweet)
    
    # Calculate stats
    total_tweets = len(tweets)
    total_views = sum(t.get('views', 0) for t in tweets)
    total_likes = sum(t.get('likes', 0) for t in tweets)
    total_retweets = sum(t.get('retweets', 0) for t in tweets)
    
    # Top accounts by followers
    top_accounts = sorted(tweets, key=lambda x: x.get('followers', 0), reverse=True)[:5]
    
    analysis = {
        'timestamp': detailed_data['timestamp'],
        'total_tweets': total_tweets,
        'total_views': total_views,
        'total_likes': total_likes,
        'total_retweets': total_retweets,
        'keywords_analyzed': len(keyword_tweets),
        'keyword_breakdown': {kw: len(v) for kw, v in keyword_tweets.items()},
        'top_accounts': [
            {
                'username': t['username'],
                'followers': t['followers'],
                'verified': t['verified'],
                'keyword': t['keyword']
            }
            for t in top_accounts
        ],
        'sample_tweets': tweets[:10]
    }
    
    return analysis

def collect_data():
    """Collect current trend data with delays to avoid rate limiting"""
    results = {}
    for i, keyword in enumerate(KEYWORDS):
        count = search_twitter(keyword, 10)
        results[keyword] = count
        # Add delay between queries (2-4 seconds)
        if i < len(KEYWORDS) - 1:
            delay = random.uniform(2, 4)
            time.sleep(delay)
    return results

def load_history():
    """Load historical data"""
    try:
        with open(HISTORY_FILE, 'r') as f:
            return json.load(f)
    except:
        return {'snapshots': []}

def save_history(data):
    """Save historical data"""
    os.makedirs('data', exist_ok=True)
    with open(HISTORY_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def add_snapshot(current_data):
    """Add new snapshot to history"""
    history = load_history()
    snapshot = {
        'timestamp': datetime.now().isoformat(),
        'data': current_data
    }
    history['snapshots'].append(snapshot)
    
    # Keep only last 8 snapshots (48 hours at 6-hour intervals)
    history['snapshots'] = history['snapshots'][-8:]
    
    save_history(history)
    return history

def analyze_trends():
    """Analyze trends from historical data"""
    history = load_history()
    snapshots = history.get('snapshots', [])
    
    if len(snapshots) < 2:
        return None, "Need at least 2 snapshots for analysis"
    
    # Get latest and previous
    latest = snapshots[-1]['data']
    previous = snapshots[-2]['data']
    
    # Calculate ranks
    latest_ranked = sorted(latest.items(), key=lambda x: x[1], reverse=True)
    previous_ranked = sorted(previous.items(), key=lambda x: x[1], reverse=True)
    
    latest_ranks = {kw: i+1 for i, (kw, _) in enumerate(latest_ranked)}
    previous_ranks = {kw: i+1 for i, (kw, _) in enumerate(previous_ranked)}
    
    # Analyze changes
    rising = []
    declining = []
    stable = []
    new_entries = []
    
    for keyword in KEYWORDS:
        current_count = latest.get(keyword, 0)
        prev_count = previous.get(keyword, 0)
        current_rank = latest_ranks.get(keyword, 0)
        prev_rank = previous_ranks.get(keyword, 0)
        
        rank_change = prev_rank - current_rank  # Positive = rising
        pct_change = ((current_count - prev_count) / max(prev_count, 1)) * 100 if prev_count > 0 else 0
        
        entry = {
            'keyword': keyword,
            'current': current_count,
            'previous': prev_count,
            'current_rank': current_rank,
            'previous_rank': prev_rank,
            'rank_change': rank_change,
            'pct_change': pct_change
        }
        
        if prev_count == 0:
            new_entries.append(entry)
        elif rank_change >= 1:
            rising.append(entry)
        elif rank_change <= -1:
            declining.append(entry)
        else:
            stable.append(entry)
    
    # Sort by magnitude of change
    rising.sort(key=lambda x: x['rank_change'], reverse=True)
    declining.sort(key=lambda x: x['rank_change'])
    
    analysis = {
        'timestamp': datetime.now().isoformat(),
        'rising': rising[:5],
        'declining': declining[:5],
        'stable': stable,
        'new_entries': new_entries,
        'total_tweets': sum(latest.values())
    }
    
    return analysis, None

def generate_report(analysis):
    """Generate human-readable report"""
    if not analysis:
        return "📊 Not enough data for trend analysis yet. Keep monitoring!"
    
    report = []
    report.append("📊 **48-HOUR TREND ANALYSIS**")
    report.append(f"⏰ Updated: {analysis['timestamp'][:19]}")
    report.append("")
    
    # Rising
    if analysis['rising']:
        report.append("📈 **RISING FAST:**")
        for item in analysis['rising'][:3]:
            emoji = "🔥" if item['rank_change'] >= 2 else "📈"
            report.append(f"   {emoji} {item['keyword']}: #{item['previous_rank']} → #{item['current_rank']} (+{item['rank_change']})")
        report.append("")
    
    # Declining
    if analysis['declining']:
        report.append("📉 **DECLINING:**")
        for item in analysis['declining'][:3]:
            report.append(f"   📉 {item['keyword']}: #{item['previous_rank']} → #{item['current_rank']} ({item['rank_change']})")
        report.append("")
    
    # New entries
    if analysis['new_entries']:
        report.append("🆕 **NEW ENTRY:**")
        for item in analysis['new_entries']:
            report.append(f"   ✨ {item['keyword']}: {item['current']} tweets")
        report.append("")
    
    # Stable
    stable_count = len(analysis['stable'])
    if stable_count:
        report.append(f"➡️ **STABLE ({stable_count} keywords):**")
        stable_kws = [x['keyword'] for x in analysis['stable'][:5]]
        report.append(f"   {', '.join(stable_kws)}")
        report.append("")
    
    # Top performer
    if analysis['rising']:
        top = analysis['rising'][0]
        report.append(f"🏆 **TOP PERFORMER:** {top['keyword']} (+{top['rank_change']} positions)")
    
    return "\n".join(report)

def get_telegram_message():
    """Generate Telegram alert message"""
    analysis, error = analyze_trends()
    if error:
        return error
    return generate_report(analysis)

if __name__ == '__main__':
    print("=== Twitter Trend Tracker ===\n")
    
    # Collect current data
    print("📡 Collecting data...")
    current_data = collect_data()
    print(f"   Found: {sum(current_data.values())} total tweets\n")
    
    # Add to history
    print("💾 Saving to history...")
    add_snapshot(current_data)
    print("   Saved!\n")
    
    # Analyze
    print("📊 Analyzing trends...")
    analysis, error = analyze_trends()
    if error:
        print(f"   Error: {error}")
    else:
        print(generate_report(analysis))
