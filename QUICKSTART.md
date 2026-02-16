# ⚡ QUICK START GUIDE

## 📦 Co dostałeś?

✅ 2 gotowe boty tradingowe (krypto + akcje)
✅ Backtester do testowania strategii
✅ Dashboard do monitorowania
✅ Pełna dokumentacja PL

---

## 🚀 3 KROKI DO URUCHOMIENIA

### KROK 1: Instalacja (2 minuty)

```bash
# Rozpakuj folder trading-bots
cd trading-bots

# Zainstaluj biblioteki
pip install -r requirements.txt
```

### KROK 2: Zdobądź Klucze API (5 minut)

#### Option A: Krypto (Binance)
1. Idź na https://testnet.binancefuture.com
2. Kliknij "Log In" → GitHub
3. Kliknij "Generate HMAC_SHA256 Key"
4. Skopiuj API Key i Secret
5. Wklej do `config/crypto_config.json`

#### Option B: Akcje (Alpaca)
1. Idź na https://alpaca.markets
2. Sign Up → Verify Email
3. Dashboard → "Your API Keys"
4. "Generate" → Paper Trading
5. Skopiuj Key ID i Secret Key
6. Wklej do `config/stocks_config.json`

### KROK 3: Uruchom Bota! (1 sekunda)

```bash
# Krypto Bot
cd crypto
python scalping_bot.py

# LUB Stocks Bot
cd stocks
python daytrading_bot.py
```

---

## 🎯 Co się stanie?

Bot automatycznie:
1. ✅ Połączy się z giełdą (testnet - wirtualne pieniądze!)
2. ✅ Zacznie analizować rynek
3. ✅ Otworzy pozycje gdy znajdzie sygnał
4. ✅ Zamknie je na Stop Loss lub Take Profit
5. ✅ Pokaże statystyki na końcu

---

## 📊 PRZECZYTAJ TO NAJPIERW!

### ⚠️ WAŻNE:
- Zaczynasz z **WIRTUALNYMI** pieniędzmi (testnet)
- Binance daje ci $100,000 USDT testowych
- Alpaca daje ci $100,000 USD testowych
- **ZERO RYZYKA** - to nie są prawdziwe pieniądze!

### 🎓 Plan Nauki:
1. **Tydzień 1:** Obserwuj jak bot działa
2. **Tydzień 2:** Uruchom backtester, zobacz historię
3. **Tydzień 3:** Zmień parametry, testuj różne ustawienia
4. **Tydzień 4:** Przeanalizuj wyniki

### 🚫 NIE PRZECHODŹ na real money dopóki:
- ❌ Win rate < 55%
- ❌ Nie przetestowałeś 30+ dni
- ❌ Nie rozumiesz wszystkich parametrów
- ❌ Nie jesteś gotowy stracić pieniędzy

---

## 🆘 Coś nie działa?

### Problem: "Connection refused"
**Rozwiązanie:** Sprawdź klucze API w plikach config/

### Problem: "Invalid API key"
**Rozwiązanie:** Upewnij się że używasz TESTNET keys (nie production!)

### Problem: Bot nie otwiera pozycji
**Rozwiązanie:** To normalne! Czeka na dobre sygnały (może zająć 10-30 min)

### Problem: ImportError / ModuleNotFoundError
**Rozwiązanie:** `pip install -r requirements.txt`

---

## 📚 Następne kroki

Gdy już uruchomisz bota:

1. **Przeczytaj INSTRUKCJA.md** - szczegółowy przewodnik
2. **Przeczytaj README.md** - pełna dokumentacja
3. **Uruchom backtester** - zobacz wyniki historyczne
4. **Eksperymentuj** - zmień parametry, testuj!

---

## 💡 Protip

**Najlepszy sposób nauki:**
1. Uruchom bota na 1 godzinę
2. Obserwuj co robi
3. Sprawdź statystyki
4. Powtórz z innymi ustawieniami
5. Zobacz co działa najlepiej!

---

## ⚡ TL;DR

```bash
pip install -r requirements.txt
# Ustaw API keys w config/
cd crypto && python scalping_bot.py
```

**I to wszystko! 🚀**

---

**Masz pytania? Sprawdź INSTRUKCJA.md lub README.md**

**Powodzenia! 💰**
