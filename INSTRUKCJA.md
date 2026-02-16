# 🤖 TRADING BOTS - Instrukcja Uruchomienia

## 📋 Wymagania
- Python 3.8 lub nowszy
- Połączenie z internetem
- Konta testowe na platformach tradingowych

---

## 🚀 SZYBKI START

### 1️⃣ Instalacja

```bash
# Sklonuj lub pobierz projekt
cd trading-bots

# Zainstaluj biblioteki
pip install -r requirements.txt
```

### 2️⃣ Konfiguracja Kont Testowych

#### A) Binance Testnet (Kryptowaluty) ✅ DARMOWE

1. Wejdź na: https://testnet.binancefuture.com
2. Zaloguj się przez GitHub
3. Kliknij "Generate HMAC_SHA256 Key"
4. Skopiuj API Key i Secret Key
5. Wklej do `config/crypto_config.json`

**Uwaga:** Testnet daje ci wirtualne $100,000 USDT!

#### B) Alpaca Paper Trading (Akcje US) ✅ DARMOWE

1. Zarejestruj się: https://alpaca.markets
2. Po weryfikacji email, przejdź do dashboardu
3. Wybierz "Paper Trading" (górny prawo)
4. Wejdź w "Your API Keys"
5. Wygeneruj nowy klucz API
6. Skopiuj Key ID i Secret Key
7. Wklej do `config/stocks_config.json`

**Uwaga:** Alpaca daje ci wirtualne $100,000 do testów!

---

## 🎮 Uruchamianie Botów

### Bot 1: Crypto Scalping (BTC/USDT)

```bash
cd crypto
python scalping_bot.py
```

**Co robi:**
- Handluje Bitcoin na 1-minutowych świecach
- Używa RSI + MACD + Volume
- Long i Short z dźwignią 10x
- Automatyczny Stop Loss i Take Profit
- Ryzykuje 2% na trade

**Najlepszy czas:** 24/7 (krypto nie śpi!)

---

### Bot 2: Stocks Day Trading (Akcje US)

```bash
cd stocks
python daytrading_bot.py
```

**Co robi:**
- Skanuje 8 popularnych akcji (AAPL, TSLA, NVDA...)
- Szuka gap'ów >2% (gap up/down)
- Otwiera max 3 pozycje jednocześnie
- Long po pullbackach, Short na bouncach
- Zamyka wszystko przed końcem sesji

**Najlepszy czas:** 15:30-22:00 CET (NYSE: 9:30-16:00 ET)

---

## 📊 Monitorowanie

### Podczas działania zobaczysz:

```
🤖 Bot zainicjalizowany dla BTC/USDT
💰 Budżet startowy: 500 USDT
📊 Dźwignia: 10x

🔍 Skanowanie rynku...
⏳ Oczekiwanie na sygnał | Cena: $45,230.50 | RSI: 45.2

🟢 LONG - BTC/USDT
   💵 Cena wejścia: $45,250.00
   📦 Wielkość: 0.110 BTC
   🛑 Stop Loss: $45,100.00
   🎯 Take Profit: $45,500.00

✅ Pozycja zamknięta - Take Profit
   P&L: $27.50 (+5.50%)
   Czas trwania: 180s

📊 STATYSTYKI BOTA
================================================
Całkowite transakcje: 5
Wygrane: 3 (60.0%)
Przegrane: 2
Łączny P&L: $42.30
Obecny balans: $542.30
================================================
```

---

## ⚙️ Dostosowanie Parametrów

### Crypto Bot (`config/crypto_config.json`)

```json
{
  "symbol": "BTC/USDT",        // ETH/USDT, SOL/USDT
  "timeframe": "1m",            // 1m, 5m, 15m
  "risk_per_trade": 0.02,       // 2% = agresywnie, 1% = bezpieczniej
  "leverage": 10                // 5x-20x (więcej = większe ryzyko!)
}
```

### Stocks Bot (`config/stocks_config.json`)

```json
{
  "watchlist": ["AAPL", "TSLA", ...],  // Dodaj swoje akcje
  "risk_per_trade": 0.03,              // 3% na trade
  "min_gap_percent": 2.0               // Minimalny gap do tradowania
}
```

---

## 🎯 Strategie

### 1. Crypto Scalping
- **Cel:** Małe, szybkie zyski (0.5-2%)
- **Timeframe:** 1-5 minut
- **Holding time:** Sekundy do minut
- **Win rate:** 55-65%
- **Najlepsze dla:** Wysokiej volatilności

### 2. Day Trading Akcji
- **Cel:** Wykorzystanie gap'ów
- **Timeframe:** Cały dzień
- **Holding time:** Minuty do godzin
- **Win rate:** 50-60%
- **Najlepsze dla:** Pierwsza godzina handlu

---

## ⚠️ WAŻNE ZASADY

### ✅ DO:
- Zacznij z małymi kwotami ($100-500)
- Testuj minimum 2-4 tygodnie na papierze
- Zapisuj wszystkie transakcje
- Analizuj co działa, co nie
- Trzymaj się risk managementu (2-3% per trade)

### ❌ NIE:
- Nie zwiększaj dźwigni powyżej 10x
- Nie traduj bez stop loss
- Nie ryzykuj więcej niż 5% kapitału na raz
- Nie przechodzij na real money bez testów
- Nie dodawaj do przegrywających pozycji

---

## 🐛 Rozwiązywanie Problemów

### "Connection refused" / "API Error"
- Sprawdź klucze API w config/
- Upewnij się że używasz TESTNET keys
- Sprawdź połączenie z internetem

### "Invalid timeframe"
- Binance testnet wspiera: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 1d
- Nie wszystkie pary mają wszystkie timeframe'y

### Bot nie otwiera pozycji
- To normalne! Sygnały są rzadkie (jakość > ilość)
- Zwiększ liczbę par w watchlist
- Sprawdź warunki rynkowe (niska volatilność = mniej sygnałów)

### "Insufficient balance"
- Zmniejsz wielkość pozycji w kodzie
- Zmniejsz leverage
- Zwiększ starting balance w configu

---

## 📈 Następne Kroki

### Po 2 tygodniach testów:
1. Przeanalizuj wszystkie transakcje
2. Oblicz Sharpe ratio
3. Sprawdź maximum drawdown
4. Jeśli > 60% win rate i dodatni P&L → przejdź do następnego etapu

### Zaawansowane:
- Dodaj backtesting na danych historycznych
- Zaimplementuj machine learning
- Połącz z Telegram dla alertów
- Dodaj automatyczne portfolio rebalancing

---

## 📞 Wsparcie

**Problemy?**
- Sprawdź logi w folderze `logs/`
- Przeczytaj dokumentację API: docs.binance.com, alpaca.markets/docs
- Google: "ccxt [twój błąd]" lub "alpaca api [twój błąd]"

---

## ⚖️ Disclaimer

**TRADING WIĄŻE SIĘ Z RYZYKIEM UTRATY KAPITAŁU**

- Te boty są do celów edukacyjnych
- Przeszłe wyniki nie gwarantują przyszłych
- Zawsze testuj na papierowym koncie NAJPIERW
- Nie inwestuj pieniędzy, których nie możesz stracić
- Rozważ konsultację z doradcą finansowym

**Powodzenia! 🚀💰**
