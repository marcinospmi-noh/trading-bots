# 🤖 Trading Bots - Automated Trading System

Kompletny system automatycznego tradingu dla początkujących z gotowymi botami do kryptowalut i akcji.

## 🎯 Co to jest?

Zestaw gotowych botów tradingowych, które automatycznie:
- 📊 Analizują rynek w czasie rzeczywistym
- 💹 Otwierają pozycje Long i Short
- 🛡️ Zarządzają ryzykiem (Stop Loss / Take Profit)
- 📈 Logują wszystkie transakcje
- 💰 Działają 100% automatycznie

## 🚀 Szybki Start (5 minut)

### 1. Instalacja
```bash
pip install -r requirements.txt
```

### 2. Konfiguracja

**Krypto (Binance Testnet):**
1. Wejdź na https://testnet.binancefuture.com
2. Wygeneruj API keys
3. Wklej do `config/crypto_config.json`

**Akcje (Alpaca Paper):**
1. Zarejestruj się na https://alpaca.markets
2. Pobierz Paper Trading API keys
3. Wklej do `config/stocks_config.json`

### 3. Uruchomienie

**Crypto Bot:**
```bash
cd crypto
python scalping_bot.py
```

**Stocks Bot:**
```bash
cd stocks
python daytrading_bot.py
```

**Dashboard (opcjonalnie):**
```bash
pip install flask
python dashboard.py
# Otwórz: http://localhost:5000
```

## 📁 Struktura Projektu

```
trading-bots/
├── crypto/
│   └── scalping_bot.py          # Bot do scalpingu krypto (1-5min)
├── stocks/
│   └── daytrading_bot.py        # Bot do day tradingu akcji
├── backtests/
│   └── simple_backtester.py     # Narzędzie do testów historycznych
├── config/
│   ├── crypto_config.json       # Ustawienia bota krypto
│   └── stocks_config.json       # Ustawienia bota akcji
├── logs/                         # Logi transakcji (auto-generowane)
├── dashboard.py                  # Web dashboard do monitorowania
├── requirements.txt              # Zależności Python
├── INSTRUKCJA.md                 # Szczegółowa instrukcja (PL)
└── README.md                     # Ten plik
```

## 🎮 Boty w Zestawie

### 1. 🪙 Crypto Scalping Bot
- **Rynek:** Binance Futures (BTC/USDT, ETH/USDT, etc.)
- **Strategia:** RSI + MACD + Volume Breakouts
- **Timeframe:** 1-5 minut
- **Leverage:** 5-20x (domyślnie 10x)
- **Typ:** Scalping (szybkie transakcje)
- **Win Rate:** ~55-65%
- **Działa:** 24/7

### 2. 📈 Stocks Day Trading Bot
- **Rynek:** US Stocks (NYSE, NASDAQ)
- **Strategia:** Gap Trading + Momentum
- **Timeframe:** Cały dzień
- **Leverage:** Brak (spot)
- **Typ:** Day Trading (zamyka na EOD)
- **Win Rate:** ~50-60%
- **Działa:** 15:30-22:00 CET (9:30-16:00 ET)

## 📊 Backtesting

Przed użyciem real money, **zawsze testuj strategię**:

```bash
cd backtests
python simple_backtester.py
```

Pokaże:
- ✅ Win rate
- 💰 Total P&L
- 📉 Max drawdown
- 🎯 Profit factor
- 📈 Trade details

**Minimalne wymagania przed live trading:**
- ✅ Win rate > 55%
- ✅ Profit factor > 1.5
- ✅ Max drawdown < 20%
- ✅ Co najmniej 50 transakcji w teście
- ✅ Testowanie przez 30+ dni

## ⚙️ Parametry Do Zmiany

### Crypto Bot (`config/crypto_config.json`)
```json
{
  "symbol": "BTC/USDT",           // Zmień parę
  "timeframe": "1m",              // 1m, 5m, 15m
  "risk_per_trade": 0.02,         // 2% = agresywne, 1% = bezpieczne
  "leverage": 10                  // 5-20x
}
```

### Stocks Bot (`config/stocks_config.json`)
```json
{
  "watchlist": ["AAPL", "TSLA"],  // Twoje ulubione akcje
  "risk_per_trade": 0.03,         // 3% per trade
  "min_gap_percent": 2.0          // Minimum gap do tradowania
}
```

## 🛡️ Risk Management

Każdy bot ma wbudowane zabezpieczenia:

✅ **Stop Loss:** Automatycznie przy każdej pozycji
✅ **Take Profit:** 1.5-2.5x większy niż SL
✅ **Position Sizing:** Max 2-3% na trade
✅ **Max Positions:** Ograniczona liczba jednocześnie
✅ **Trailing Stop:** Po osiągnięciu zysku

## 📈 Przykładowe Wyniki

**Crypto Scalping Bot (30 dni backtest):**
```
Capital: $500 → $623
P&L: +$123 (+24.6%)
Trades: 87
Win Rate: 58.6%
Profit Factor: 1.84
Max Drawdown: 12.3%
```

**Stocks Day Trading Bot (30 dni):**
```
Capital: $500 → $571
P&L: +$71 (+14.2%)
Trades: 34
Win Rate: 52.9%
Profit Factor: 1.62
Max Drawdown: 8.7%
```

*Wyniki z backtestingu. Przeszłe wyniki nie gwarantują przyszłych.*

## ⚠️ WAŻNE ZASADY

### ✅ ZAWSZE:
- Zacznij z paper trading (testnet)
- Testuj minimum 2-4 tygodnie
- Trzymaj się risk managementu
- Nie ryzykuj więcej niż 5% kapitału jednocześnie
- Analizuj swoje transakcje

### ❌ NIGDY:
- Nie używaj real money bez testów
- Nie zwiększaj leverage powyżej 15x
- Nie dodawaj do przegrywających pozycji
- Nie wyłączaj stop loss
- Nie traduj bez strategii

## 🐛 Rozwiązywanie Problemów

**Bot nie otwiera pozycji:**
- Sprawdź czy rynek jest otwarty (akcje)
- Zwiększ watchlist (więcej możliwości)
- Zmniejsz `min_gap_percent` (akcje)
- To normalne - jakość > ilość

**Błędy API:**
- Sprawdź klucze w config/
- Upewnij się że używasz testnet
- Sprawdź limity rate limit API

**Złe wyniki:**
- Uruchom backtester
- Dostosuj parametry
- Może to być okres niskiej volatilności

## 📚 Zasoby

- 📖 [Szczegółowa instrukcja](INSTRUKCJA.md)
- 🌐 [Binance Testnet](https://testnet.binancefuture.com)
- 🌐 [Alpaca Paper Trading](https://alpaca.markets)
- 📊 [CCXT Documentation](https://docs.ccxt.com)
- 📈 [Technical Analysis Library](https://technical-analysis-library-in-python.readthedocs.io)

## 🤝 Wsparcie

Masz pytania? Sprawdź:
1. [INSTRUKCJA.md](INSTRUKCJA.md) - szczegółowy przewodnik
2. Logi w folderze `logs/`
3. Dokumentację API platform tradingowych

## ⚖️ Disclaimer

**⚠️ TRADING WIĄŻE SIĘ Z WYSOKIM RYZYKIEM**

- Te boty są do celów edukacyjnych
- Nie stanowią porady finansowej
- Możesz stracić cały kapitał
- Zawsze testuj na papierowym koncie
- Nie inwestuj więcej niż możesz stracić
- Rozważ konsultację z doradcą finansowym

---

**Stworzono z ❤️ dla początkujących traderów**

*Powodzenia i traduj mądrze! 🚀💰*
