#!/usr/bin/env python3
"""
SETUP ASSISTANT
Interaktywny kreator konfiguracji dla botów tradingowych
"""

import json
import os
from pathlib import Path

def print_header():
    print("\n" + "="*60)
    print("🤖 TRADING BOTS - Setup Assistant")
    print("="*60 + "\n")

def print_section(title):
    print(f"\n{'─'*60}")
    print(f"📋 {title}")
    print('─'*60 + "\n")

def get_input(prompt, default=None):
    if default:
        user_input = input(f"{prompt} [{default}]: ").strip()
        return user_input if user_input else default
    return input(f"{prompt}: ").strip()

def yes_no(prompt):
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in ['y', 'yes', 't', 'tak']:
            return True
        elif answer in ['n', 'no', 'nie']:
            return False
        print("⚠️  Wpisz 'y' lub 'n'")

def setup_crypto_bot():
    print_section("Konfiguracja Crypto Bot (Binance)")
    
    print("📌 Potrzebujesz kluczy API z Binance Testnet")
    print("   1. Wejdź na: https://testnet.binancefuture.com")
    print("   2. Zaloguj się przez GitHub")
    print("   3. Kliknij 'Generate HMAC_SHA256 Key'")
    print("   4. Skopiuj API Key i Secret\n")
    
    if not yes_no("Masz już klucze API?"):
        print("\n⏸️  Przerwano. Wróć gdy będziesz mieć klucze API.")
        return None
    
    config = {}
    
    print("\n✏️  Wprowadź dane:")
    config['api_key'] = get_input("API Key")
    config['api_secret'] = get_input("API Secret")
    
    print("\n⚙️  Parametry bota:")
    config['symbol'] = get_input("Para handlowa", "BTC/USDT")
    config['timeframe'] = get_input("Timeframe (1m/5m/15m)", "1m")
    
    try:
        balance = float(get_input("Budżet startowy (USDT)", "500"))
        config['initial_balance'] = balance
    except:
        config['initial_balance'] = 500
    
    try:
        risk = float(get_input("Ryzyko na trade (0.01-0.05)", "0.02"))
        config['risk_per_trade'] = max(0.01, min(0.05, risk))
    except:
        config['risk_per_trade'] = 0.02
    
    try:
        leverage = int(get_input("Dźwignia (5-20)", "10"))
        config['leverage'] = max(5, min(20, leverage))
    except:
        config['leverage'] = 10
    
    config['comment'] = "Wygenerowano przez Setup Assistant"
    
    return config

def setup_stocks_bot():
    print_section("Konfiguracja Stocks Bot (Alpaca)")
    
    print("📌 Potrzebujesz konta Paper Trading na Alpaca")
    print("   1. Zarejestruj się: https://alpaca.markets")
    print("   2. Zweryfikuj email")
    print("   3. Dashboard → 'Your API Keys'")
    print("   4. Wybierz 'Paper Trading'")
    print("   5. Generate → Skopiuj Key ID i Secret\n")
    
    if not yes_no("Masz już klucze API?"):
        print("\n⏸️  Przerwano. Wróć gdy będziesz mieć klucze API.")
        return None
    
    config = {}
    
    print("\n✏️  Wprowadź dane:")
    config['api_key'] = get_input("API Key ID")
    config['api_secret'] = get_input("Secret Key")
    
    print("\n⚙️  Parametry bota:")
    
    print("\nDomyślna watchlist: AAPL, TSLA, NVDA, AMD, MSFT, GOOGL, META, AMZN")
    if yes_no("Chcesz zmienić watchlist?"):
        symbols = get_input("Wpisz symbole oddzielone przecinkami", "AAPL,TSLA,NVDA")
        config['watchlist'] = [s.strip().upper() for s in symbols.split(',')]
    else:
        config['watchlist'] = ["AAPL", "TSLA", "NVDA", "AMD", "MSFT", "GOOGL", "META", "AMZN"]
    
    try:
        balance = float(get_input("Budżet startowy (USD)", "500"))
        config['initial_balance'] = balance
    except:
        config['initial_balance'] = 500
    
    try:
        risk = float(get_input("Ryzyko na trade (0.01-0.05)", "0.03"))
        config['risk_per_trade'] = max(0.01, min(0.05, risk))
    except:
        config['risk_per_trade'] = 0.03
    
    try:
        gap = float(get_input("Minimalny gap % do tradowania", "2.0"))
        config['min_gap_percent'] = gap
    except:
        config['min_gap_percent'] = 2.0
    
    config['volume_threshold'] = 1000000
    config['comment'] = "Wygenerowano przez Setup Assistant"
    
    return config

def save_config(config, filepath):
    try:
        with open(filepath, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"\n✅ Zapisano konfigurację: {filepath}")
        return True
    except Exception as e:
        print(f"\n❌ Błąd zapisu: {e}")
        return False

def check_dependencies():
    print_section("Sprawdzanie zależności")
    
    required = ['ccxt', 'pandas', 'numpy', 'ta']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - BRAK")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Brakujące pakiety: {', '.join(missing)}")
        print("Uruchom: pip install -r requirements.txt")
        return False
    
    print("\n✅ Wszystkie zależności zainstalowane!")
    return True

def test_connection(bot_type, config):
    print_section(f"Test połączenia - {bot_type}")
    
    if bot_type == "crypto":
        try:
            import ccxt
            exchange = ccxt.binance({
                'apiKey': config['api_key'],
                'secret': config['api_secret'],
                'enableRateLimit': True
            })
            exchange.set_sandbox_mode(True)
            
            balance = exchange.fetch_balance()
            print("✅ Połączenie z Binance Testnet: OK")
            print(f"💰 Dostępne środki: {balance['USDT']['free']:.2f} USDT")
            return True
            
        except Exception as e:
            print(f"❌ Błąd połączenia: {e}")
            return False
    
    elif bot_type == "stocks":
        try:
            import alpaca_trade_api as tradeapi
            
            api = tradeapi.REST(
                config['api_key'],
                config['api_secret'],
                base_url='https://paper-api.alpaca.markets'
            )
            
            account = api.get_account()
            print("✅ Połączenie z Alpaca Paper Trading: OK")
            print(f"💰 Wartość portfela: ${float(account.portfolio_value):.2f}")
            return True
            
        except Exception as e:
            print(f"❌ Błąd połączenia: {e}")
            return False
    
    return False

def main():
    print_header()
    
    print("👋 Witaj! Ten kreator pomoże Ci skonfigurować boty tradingowe.\n")
    
    # Sprawdź zależności
    if not check_dependencies():
        print("\n⚠️  Najpierw zainstaluj wymagane pakiety!")
        return
    
    # Wybór bota
    print("\n🤖 Który bot chcesz skonfigurować?")
    print("   1. Crypto Scalping Bot (Binance)")
    print("   2. Stocks Day Trading Bot (Alpaca)")
    print("   3. Oba")
    
    choice = get_input("Wybór (1/2/3)", "3")
    
    config_dir = Path("config")
    config_dir.mkdir(exist_ok=True)
    
    # Konfiguruj crypto bot
    if choice in ['1', '3']:
        crypto_config = setup_crypto_bot()
        
        if crypto_config:
            if save_config(crypto_config, config_dir / "crypto_config.json"):
                if yes_no("\nChcesz przetestować połączenie?"):
                    test_connection("crypto", crypto_config)
    
    # Konfiguruj stocks bot
    if choice in ['2', '3']:
        stocks_config = setup_stocks_bot()
        
        if stocks_config:
            if save_config(stocks_config, config_dir / "stocks_config.json"):
                if yes_no("\nChcesz przetestować połączenie?"):
                    test_connection("stocks", stocks_config)
    
    # Podsumowanie
    print_section("Gotowe!")
    
    print("\n✅ Konfiguracja zakończona!")
    print("\n📚 Następne kroki:")
    print("   1. Przeczytaj QUICKSTART.md lub INSTRUKCJA.md")
    print("   2. Uruchom backtester: python backtests/simple_backtester.py")
    print("   3. Uruchom bota:")
    
    if choice in ['1', '3']:
        print("      cd crypto && python scalping_bot.py")
    
    if choice in ['2', '3']:
        print("      cd stocks && python daytrading_bot.py")
    
    print("\n💡 Protip: Zacznij od backtestingu, nie od live trading!")
    print("\n🚀 Powodzenia!\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Przerwano przez użytkownika. Do zobaczenia!")
    except Exception as e:
        print(f"\n❌ Niespodziewany błąd: {e}")
        print("Sprawdź czy wszystkie pliki są na miejscu.")
