"""
TRADING DASHBOARD
Prosta aplikacja Flask do monitorowania botów w czasie rzeczywistym
"""

from flask import Flask, render_template, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# HTML Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Trading Bots Dashboard</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        h1 {
            color: white;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .stat-card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            transition: transform 0.3s ease;
        }
        .stat-card:hover {
            transform: translateY(-5px);
        }
        .stat-title {
            font-size: 0.9em;
            color: #666;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }
        .stat-value {
            font-size: 2.5em;
            font-weight: bold;
            color: #667eea;
        }
        .stat-value.positive { color: #10b981; }
        .stat-value.negative { color: #ef4444; }
        
        .bot-section {
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .bot-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 2px solid #f0f0f0;
        }
        .bot-title {
            font-size: 1.8em;
            color: #333;
        }
        .bot-status {
            padding: 8px 20px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 0.9em;
        }
        .status-active {
            background: #10b981;
            color: white;
        }
        .status-inactive {
            background: #ef4444;
            color: white;
        }
        
        .trades-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        .trades-table th {
            background: #f8f9fa;
            padding: 12px;
            text-align: left;
            font-weight: 600;
            color: #666;
            text-transform: uppercase;
            font-size: 0.85em;
            letter-spacing: 1px;
        }
        .trades-table td {
            padding: 12px;
            border-bottom: 1px solid #f0f0f0;
        }
        .trades-table tr:hover {
            background: #f8f9fa;
        }
        .trade-profit { color: #10b981; font-weight: bold; }
        .trade-loss { color: #ef4444; font-weight: bold; }
        
        .refresh-btn {
            position: fixed;
            bottom: 30px;
            right: 30px;
            padding: 15px 30px;
            background: white;
            border: none;
            border-radius: 50px;
            font-size: 1em;
            font-weight: bold;
            color: #667eea;
            cursor: pointer;
            box-shadow: 0 5px 20px rgba(0,0,0,0.3);
            transition: all 0.3s ease;
        }
        .refresh-btn:hover {
            transform: scale(1.05);
            box-shadow: 0 8px 25px rgba(0,0,0,0.4);
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        .loading {
            animation: pulse 1.5s infinite;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🤖 Trading Bots Dashboard</h1>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-title">Total P&L</div>
                <div class="stat-value" id="total-pnl">$0.00</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">Win Rate</div>
                <div class="stat-value" id="win-rate">0%</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">Total Trades</div>
                <div class="stat-value" id="total-trades">0</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">Active Positions</div>
                <div class="stat-value" id="active-positions">0</div>
            </div>
        </div>
        
        <div class="bot-section">
            <div class="bot-header">
                <h2 class="bot-title">🪙 Crypto Scalping Bot</h2>
                <span class="bot-status status-inactive" id="crypto-status">Inactive</span>
            </div>
            <div id="crypto-stats"></div>
            <table class="trades-table" id="crypto-trades">
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Side</th>
                        <th>Entry</th>
                        <th>Exit</th>
                        <th>P&L</th>
                        <th>Reason</th>
                    </tr>
                </thead>
                <tbody></tbody>
            </table>
        </div>
        
        <div class="bot-section">
            <div class="bot-header">
                <h2 class="bot-title">📈 Stocks Day Trading Bot</h2>
                <span class="bot-status status-inactive" id="stocks-status">Inactive</span>
            </div>
            <div id="stocks-stats"></div>
            <table class="trades-table" id="stocks-trades">
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Symbol</th>
                        <th>Side</th>
                        <th>Entry</th>
                        <th>Exit</th>
                        <th>P&L</th>
                    </tr>
                </thead>
                <tbody></tbody>
            </table>
        </div>
        
        <button class="refresh-btn" onclick="refreshData()">🔄 Refresh</button>
    </div>
    
    <script>
        function refreshData() {
            fetch('/api/stats')
                .then(response => response.json())
                .then(data => {
                    // Update overall stats
                    document.getElementById('total-pnl').textContent = '$' + data.total_pnl.toFixed(2);
                    document.getElementById('total-pnl').className = 'stat-value ' + (data.total_pnl >= 0 ? 'positive' : 'negative');
                    
                    document.getElementById('win-rate').textContent = data.win_rate.toFixed(1) + '%';
                    document.getElementById('total-trades').textContent = data.total_trades;
                    document.getElementById('active-positions').textContent = data.active_positions;
                    
                    // Update crypto bot
                    if (data.crypto_bot) {
                        updateBotSection('crypto', data.crypto_bot);
                    }
                    
                    // Update stocks bot
                    if (data.stocks_bot) {
                        updateBotSection('stocks', data.stocks_bot);
                    }
                });
        }
        
        function updateBotSection(botType, botData) {
            // Update status
            const statusElement = document.getElementById(botType + '-status');
            if (botData.is_active) {
                statusElement.textContent = 'Active';
                statusElement.className = 'bot-status status-active';
            } else {
                statusElement.textContent = 'Inactive';
                statusElement.className = 'bot-status status-inactive';
            }
            
            // Update trades table
            const tbody = document.querySelector('#' + botType + '-trades tbody');
            tbody.innerHTML = '';
            
            botData.recent_trades.forEach(trade => {
                const row = tbody.insertRow();
                const pnlClass = trade.pnl >= 0 ? 'trade-profit' : 'trade-loss';
                
                row.innerHTML = `
                    <td>${new Date(trade.exit_time).toLocaleTimeString()}</td>
                    <td>${trade.symbol || 'BTC/USDT'}</td>
                    <td>${trade.side.toUpperCase()}</td>
                    <td>$${trade.entry_price.toFixed(2)}</td>
                    <td>$${trade.exit_price.toFixed(2)}</td>
                    <td class="${pnlClass}">$${trade.pnl.toFixed(2)} (${trade.pnl_pct.toFixed(2)}%)</td>
                    ${trade.reason ? '<td>' + trade.reason + '</td>' : ''}
                `;
            });
        }
        
        // Auto-refresh every 5 seconds
        setInterval(refreshData, 5000);
        
        // Initial load
        refreshData();
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return HTML_TEMPLATE

@app.route('/api/stats')
def get_stats():
    """Zwróć statystyki wszystkich botów"""
    
    # TODO: Tutaj wczytaj rzeczywiste dane z logów botów
    # Na razie zwracamy przykładowe dane
    
    stats = {
        'total_pnl': 0,
        'win_rate': 0,
        'total_trades': 0,
        'active_positions': 0,
        'crypto_bot': {
            'is_active': False,
            'recent_trades': []
        },
        'stocks_bot': {
            'is_active': False,
            'recent_trades': []
        }
    }
    
    # Próba wczytania logów (jeśli istnieją)
    try:
        # Tutaj dodaj logikę wczytywania z plików logów
        pass
    except:
        pass
    
    return jsonify(stats)

if __name__ == '__main__':
    print("\n🚀 Dashboard uruchomiony!")
    print("📊 Otwórz w przeglądarce: http://localhost:5000")
    print("⚠️  Naciśnij Ctrl+C aby zatrzymać\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
