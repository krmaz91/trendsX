#!/bin/bash
# Run Twitter Trends Dashboard locally

echo "🐦 Starting Twitter Trends Dashboard..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

echo ""
echo "✅ Dependencies installed"
echo ""
echo "🚀 Starting Flask server..."
echo "📍 Dashboard will be available at: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop"
echo ""

python app.py
