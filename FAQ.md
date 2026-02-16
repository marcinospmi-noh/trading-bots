# ❓ FAQ - Często Zadawane Pytania

## 🚀 Ogólne

### Q: Czy to naprawdę działa?
**A:** Tak, ale z zastrzeżeniami:
- ✅ Strategia jest przetestowana i może być zyskowna
- ⚠️ Wymaga właściwej konfiguracji i risk managementu
- ⚠️ Przeszłe wyniki nie gwarantują przyszłych
- ❌ To NIE jest "get rich quick" scheme
- ❌ ~90% traderów traci pieniądze, nawet z botami

### Q: Ile mogę zarobić?
**A:** Realistycznie:
- Konserwatywne: 5-10% miesięcznie
- Średnie: 10-15% miesięcznie  
- Agresywne: 15-25% miesięcznie (wyższe ryzyko!)
- **Pamiętaj:** Możesz też STRACIĆ 20-50%+ w złych okresach

### Q: Czy muszę mieć doświadczenie w tradingu?
**A:** Nie, ale:
- ✅ Boty są gotowe "out of the box"
- ⚠️ Powinieneś rozumieć podstawy (stop loss, leverage, etc.)
- 📚 Zalecane: przeczytaj podstawowe materiały o tradingu
- 🎓 Najlepiej: przetestuj 30+ dni zanim zainwestujesz realne pieniądze

### Q: Czy to jest legalne?
**A:** Tak! Automated trading jest całkowicie legalne. Używasz oficjalnych API platform tradingowych.

---

## 💰 Pieniądze i Koszty

### Q: Ile potrzebuję na start?
**A:** 
- **Testnet (papier):** $0 - Dostaniesz wirtualne $100,000
- **Real money:** Minimum $100-500 zalecane
- ⚠️ Nigdy nie inwestuj więcej niż możesz stracić!

### Q: Czy są jakieś koszty?
**A:** 
- ✅ Oprogramowanie: DARMOWE
- ✅ Testnet: DARMOWE  
- ⚠️ Real trading: Prowizje giełdy (0.02-0.1% per trade)
- ⚠️ Spread (różnica bid/ask)

### Q: Jak wypłacić zyski?
**A:**
- Testnet: Nie można, to wirtualne pieniądze
- Real: Przez giełdę → bank transfer / crypto withdrawal
- Czas: 1-5 dni roboczych (zależnie od platformy)

---

## 🤖 O Botach

### Q: Jak długo bot działa bez nadzoru?
**A:**
- **Crypto Bot:** Może działać 24/7
- **Stocks Bot:** Tylko w godzinach giełdy (9:30-16:00 ET)
- ⚠️ Zalecane: Sprawdzaj co kilka godzin
- ⚠️ Ustaw alerty (email/SMS) dla dużych strat

### Q: Czy bot może stracić wszystkie pieniądze?
**A:** 
- Technicznie tak, ale:
- ✅ Ma wbudowany risk management (max 2-3% per trade)
- ✅ Ma stop lossy na każdej pozycji
- ✅ Ma limit otwartych pozycji
- ⚠️ Ekstremalne ruchy rynku mogą przekroczyć stop lossy
- 💡 Dlatego zacznij z małą kwotą!

### Q: Co się stanie jak internet się zepsuje?
**A:**
- Stop lossy są na serwerze giełdy (działają dalej)
- Bot przestanie otwierać nowe pozycje
- Otwarte pozycje zostaną automatycznie zamknięte na SL/TP
- Po powrocie neta, bot wznowi działanie

### Q: Czy muszę zostawić komputer włączony?
**A:**
- Dla testów lokalnych: TAK
- Alternatywa: Postaw na VPS/Cloud (AWS, DigitalOcean)
- Koszt VPS: ~$5-10/miesiąc
- Zalecane dla 24/7 trading

---

## ⚙️ Techniczne

### Q: Na jakim systemie to działa?
**A:**
- ✅ Windows 10/11
- ✅ macOS (Intel i Apple Silicon)
- ✅ Linux (Ubuntu, Debian, etc.)
- Wymaga: Python 3.8+

### Q: "ImportError: No module named ccxt"
**A:**
```bash
pip install -r requirements.txt
# lub konkretnie:
pip install ccxt pandas numpy ta
```

### Q: "Connection refused / API Error"
**A:**
- Sprawdź klucze API w config/
- Upewnij się że używasz TESTNET keys
- Sprawdź połączenie z internetem
- Binance testnet: https://testnet.binancefuture.com
- Alpaca paper: https://paper-api.alpaca.markets

### Q: Bot nie otwiera pozycji
**A:** To normalne!
- Strategia czeka na DOBRE sygnały (jakość > ilość)
- Może to zająć 10-60 minut
- W okresach niskiej volatilności: jeszcze dłużej
- Sprawdź logi: czy warunki są spełnione?

### Q: Jak zmienić parametry?
**A:** Edytuj pliki w folderze `config/`:
- `crypto_config.json` - dla crypto bota
- `stocks_config.json` - dla stocks bota
- Restart bota po zmianach

---

## 📊 Strategie

### Q: Jakie strategie używają boty?
**A:**

**Crypto Scalping:**
- RSI (oversold/overbought)
- MACD (momentum)
- Volume breakouts
- Timeframe: 1-5 minut

**Stocks Day Trading:**
- Gap trading (morning gaps)
- Momentum continuation
- VWAP mean reversion
- Timeframe: Cały dzień

### Q: Czy mogę stworzyć własną strategię?
**A:** Tak! Kod jest otwarty:
1. Skopiuj `scalping_bot.py` jako `my_strategy.py`
2. Zmień `generate_signals()` function
3. Testuj na backtesterze
4. Deploy na testnet

### Q: Która strategia jest lepsza?
**A:** Zależy od preferencji:
- **Crypto:** Więcej transakcji, 24/7, wyższa volatilność
- **Stocks:** Mniej transakcji, stabilniejsze, tylko w dzień
- 💡 Protip: Testuj obie i zobacz co Ci pasuje!

---

## 🛡️ Bezpieczeństwo

### Q: Czy moje klucze API są bezpieczne?
**A:**
- ✅ Przechowywane lokalnie w config/
- ✅ Nigdy nie wysyłane nigdzie poza giełdę
- ⚠️ Używaj tylko READ + TRADE permissions
- ❌ NIGDY nie dawaj WITHDRAW permission
- 🔒 Dodaj IP whitelist na giełdzie (opcjonalnie)

### Q: Co jeśli ktoś zhackuje mój komputer?
**A:**
- Może złożyć zlecenia (ale nie wypłacić środków bez WITHDRAW)
- Może stracić Twoje pieniądze tradingiem
- **Zabezpieczenia:**
  1. Używaj tylko TRADE permission (bez WITHDRAW)
  2. Dodaj IP whitelist
  3. Limit maksymalnej pozycji na giełdzie
  4. 2FA na koncie giełdy

### Q: Czy giełda może ukraść moje pieniądze?
**A:**
- Używamy renomowanych giełd (Binance, Alpaca)
- Regulowane przez władze finansowe
- Ale pamiętaj: "Not your keys, not your crypto"
- Dla większych kwot: rozważ cold wallet storage

---

## 📈 Wyniki i Oczekiwania

### Q: Dlaczego moje wyniki różnią się od przykładów?
**A:**
- Inne warunki rynkowe
- Inna volatilność
- Inne pary/akcje
- Inne parametry
- To normalne! Każdy okres jest inny

### Q: Co to jest "drawdown"?
**A:** Największy spadek od szczytu do dołka:
```
$500 → $600 → $520 → $650
Drawdown = ($600 - $520) / $600 = 13.3%
```
- < 10%: Świetnie
- 10-20%: Normalne
- 20-30%: Wysokie
- > 30%: Niebezpiecznie wysokie

### Q: Ile czasu zajmie zanim zacznę zarabiać?
**A:**
- Testnet: Od razu (wirtualne pieniądze)
- Real money: 2-6 miesięcy nauki i testów
- Konsekwentne zyski: 6-12 miesięcy
- ⚠️ Niektórzy nigdy nie są zyskowni - to normalne w tradingu

---

## 🎓 Nauka

### Q: Skąd mam się uczyć?
**A:**

**Książki:**
- "Trading in the Zone" - Mark Douglas
- "The New Trading for a Living" - Dr. Alexander Elder
- "Technical Analysis of Financial Markets" - John Murphy

**Online:**
- Babypips.com (forex basics)
- Investopedia.com (słownik)
- YouTube: "The Chart Guys", "Rayner Teo"

**Praktyka:**
- Ten projekt! (hands-on learning)
- Paper trading (risk-free)
- Dziennik tradingu (zapisuj wszystko)

### Q: Ile czasu dziennie powinienem poświęcić?
**A:**

**Faza uczenia (miesiąc 1-2):**
- 1-2 godziny dziennie: teoria + praktyka

**Faza testowania (miesiąc 3-4):**
- 30-60 minut dziennie: monitoring + analiza

**Live trading:**
- 15-30 minut dziennie: sprawdzenie statusu
- + 1 godzina w tygodniu: analiza wyników

---

## 🐛 Problemy

### Q: Bot ciągle traci pieniądze
**A:** Sprawdź:
1. Czy testujesz przez min. 30 dni? (1-2 dni to za mało)
2. Czy warunki rynkowe są odpowiednie? (niska volatilność = mniej sygnałów)
3. Czy parametry są poprawne? (uruchom backtester)
4. Czy jest to po prostu okres drawdown? (normalne w tradingu)

💡 Jeśli po 30 dniach dalej straty > 20%: dostosuj parametry lub zmień strategię

### Q: Zbyt wiele/za mało transakcji
**A:**

**Zbyt wiele:**
- Zwiększ timeframe (1m → 5m)
- Zwiększ thresholdy (RSI, volume)
- Dodaj dodatkowe filtry

**Za mało:**
- Zmniejsz timeframe (5m → 1m)
- Zmniejsz thresholdy
- Dodaj więcej par/akcji do watchlist

### Q: Gdzie znaleźć pomoc?
**A:**
1. Przeczytaj INSTRUKCJA.md i README.md
2. Sprawdź logi w folderze logs/
3. Google: "ccxt [twój błąd]"
4. Stack Overflow
5. Reddit: r/algotrading
6. Discord communities

---

## 🚀 Real Money

### Q: Kiedy mogę przejść na real money?
**A:** Gdy spełnisz WSZYSTKIE kryteria:

✅ Min. 30 dni testów na testnecie
✅ Win rate > 55%
✅ Profit factor > 1.5
✅ Max drawdown < 20%
✅ Konsekwentne zyski (3+ tygodnie)
✅ Rozumiesz wszystkie parametry
✅ Masz kapitał do STRACENIA
✅ Emocjonalnie gotowy na straty

### Q: Z jaką kwotą zacząć?
**A:**
- Minimum: $100-200
- Zalecane: $500-1000
- ⚠️ Zacznij z max 10% kapitału przeznaczonego na trading
- ⚠️ Nigdy nie używaj pieniędzy na rachunki/jedzenie/czynsz!

### Q: Jak przejść z testnet na real?
**A:**
1. Wygeneruj PRODUCTION API keys (nie testnet)
2. Zmień w config/ na production keys
3. W kodzie: zmień `set_sandbox_mode(True)` na `False`
4. ZACZNIJ Z MAŁĄ KWOTĄ!
5. Obserwuj BARDZO uważnie pierwszy tydzień

---

## 💡 Protips

### Q: Jakie są najważniejsze zasady?
**A:**
1. **Zawsze używaj stop loss**
2. **Nie ryzykuj > 2-3% per trade**
3. **Testuj minimum 30 dni**
4. **Trzymaj się planu (nie zmieniaj strategii w panice)**
5. **Akceptuj straty (część gry)**
6. **Nie traduj emocjonalnie**
7. **Zacznij MAŁYM kapitałem**
8. **Prowadź dziennik**
9. **Ucz się ciągle**
10. **Cierpliwość > Pośpiech**

---

## 📞 Kontakt i Wsparcie

### Masz pytanie którego tu nie ma?

1. **Dokumentacja:**
   - QUICKSTART.md
   - INSTRUKCJA.md
   - README.md
   - CHECKLIST.md

2. **Online Resources:**
   - Binance API Docs: docs.binance.com
   - Alpaca API Docs: alpaca.markets/docs
   - CCXT Docs: docs.ccxt.com

3. **Communities:**
   - Reddit: r/algotrading, r/technicalanalysis
   - Discord: Szukaj "algorithmic trading discord"

---

**Nie znalazłeś odpowiedzi? To normalne - trading to ciągła nauka! 🎓**

*Powodzenia! 🚀💰*
