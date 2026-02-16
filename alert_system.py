#!/usr/bin/env python3
"""
ALERT SYSTEM
Wysyła powiadomienia o ważnych zdarzeniach (duże zyski/straty, nowe pozycje, etc.)
"""

import json
import os
from datetime import datetime

class AlertSystem:
    def __init__(self, config_path='config/alerts_config.json'):
        """Inicjalizacja systemu alertów"""
        self.config = self._load_config(config_path)
        self.enabled = self.config.get('enabled', False)
        
    def _load_config(self, config_path):
        """Wczytaj konfigurację alertów"""
        default_config = {
            'enabled': False,
            'telegram': {
                'enabled': False,
                'bot_token': '',
                'chat_id': ''
            },
            'email': {
                'enabled': False,
                'smtp_server': 'smtp.gmail.com',
                'smtp_port': 587,
                'sender_email': '',
                'sender_password': '',
                'recipient_email': ''
            },
            'thresholds': {
                'large_profit': 50,    # Alert gdy zysk > $50
                'large_loss': -30,     # Alert gdy strata < -$30
                'daily_loss_limit': -100,  # Alert gdy dzienny loss > $100
                'win_streak': 5,       # Alert przy 5 wygranych z rzędu
                'loss_streak': 3       # Alert przy 3 przegranych z rzędu
            }
        }
        
        try:
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    user_config = json.load(f)
                    default_config.update(user_config)
        except Exception as e:
            print(f"⚠️  Błąd wczytywania config alertów: {e}")
        
        return default_config
    
    def send_telegram(self, message):
        """Wyślij wiadomość na Telegram"""
        if not self.config['telegram']['enabled']:
            return False
        
        try:
            import requests
            
            bot_token = self.config['telegram']['bot_token']
            chat_id = self.config['telegram']['chat_id']
            
            url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
            data = {
                'chat_id': chat_id,
                'text': message,
                'parse_mode': 'HTML'
            }
            
            response = requests.post(url, data=data, timeout=10)
            
            if response.status_code == 200:
                print("✅ Alert Telegram wysłany")
                return True
            else:
                print(f"❌ Błąd Telegram: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Błąd wysyłania Telegram: {e}")
            return False
    
    def send_email(self, subject, message):
        """Wyślij email"""
        if not self.config['email']['enabled']:
            return False
        
        try:
            import smtplib
            from email.mime.text import MIMEText
            from email.mime.multipart import MIMEMultipart
            
            sender = self.config['email']['sender_email']
            password = self.config['email']['sender_password']
            recipient = self.config['email']['recipient_email']
            
            msg = MIMEMultipart()
            msg['From'] = sender
            msg['To'] = recipient
            msg['Subject'] = subject
            
            msg.attach(MIMEText(message, 'plain'))
            
            server = smtplib.SMTP(
                self.config['email']['smtp_server'],
                self.config['email']['smtp_port']
            )
            server.starttls()
            server.login(sender, password)
            
            text = msg.as_string()
            server.sendmail(sender, recipient, text)
            server.quit()
            
            print("✅ Alert Email wysłany")
            return True
            
        except Exception as e:
            print(f"❌ Błąd wysyłania Email: {e}")
            return False
    
    def alert_new_position(self, side, symbol, price, size):
        """Alert o nowej pozycji"""
        if not self.enabled:
            return
        
        emoji = "🟢" if side == 'long' else "🔴"
        
        message = f"""
{emoji} <b>NOWA POZYCJA</b>

Symbol: {symbol}
Side: {side.upper()}
Cena: ${price:.2f}
Wielkość: {size}
Czas: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        self.send_telegram(message)
        self.send_email(
            f"Trading Bot: Nowa pozycja {side.upper()} {symbol}",
            message.replace('<b>', '').replace('</b>', '')
        )
    
    def alert_position_closed(self, symbol, pnl, pnl_pct, reason):
        """Alert o zamknięciu pozycji"""
        if not self.enabled:
            return
        
        # Sprawdź czy przekroczono progi
        thresholds = self.config['thresholds']
        
        is_large_profit = pnl >= thresholds['large_profit']
        is_large_loss = pnl <= thresholds['large_loss']
        
        if not (is_large_profit or is_large_loss):
            return  # Nie wysyłaj alertu dla małych P&L
        
        emoji = "✅" if pnl > 0 else "❌"
        
        message = f"""
{emoji} <b>POZYCJA ZAMKNIĘTA</b>

Symbol: {symbol}
P&L: ${pnl:.2f} ({pnl_pct:+.2f}%)
Powód: {reason}
Czas: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        self.send_telegram(message)
        
        if is_large_loss:
            subject = f"⚠️ Trading Bot: Duża strata {symbol}"
        else:
            subject = f"🎉 Trading Bot: Duży zysk {symbol}"
        
        self.send_email(
            subject,
            message.replace('<b>', '').replace('</b>', '')
        )
    
    def alert_daily_summary(self, stats):
        """Alert z podsumowaniem dnia"""
        if not self.enabled:
            return
        
        emoji = "📊"
        if stats['total_pnl'] > 50:
            emoji = "🎉"
        elif stats['total_pnl'] < -50:
            emoji = "⚠️"
        
        message = f"""
{emoji} <b>PODSUMOWANIE DNIA</b>

Transakcje: {stats['total_trades']}
Wygrane: {stats['wins']} ({stats['win_rate']:.1f}%)
Przegrane: {stats['losses']}

Całkowity P&L: ${stats['total_pnl']:.2f}
Największy zysk: ${stats['largest_win']:.2f}
Największa strata: ${stats['largest_loss']:.2f}

Balans: ${stats['current_balance']:.2f}

Data: {datetime.now().strftime('%Y-%m-%d')}
"""
        
        self.send_telegram(message)
        self.send_email(
            "Trading Bot: Podsumowanie dnia",
            message.replace('<b>', '').replace('</b>', '')
        )
    
    def alert_win_streak(self, streak_length):
        """Alert o serii wygranych"""
        if not self.enabled:
            return
        
        if streak_length < self.config['thresholds']['win_streak']:
            return
        
        message = f"""
🔥 <b>SERIA WYGRANYCH!</b>

Wygranych z rzędu: {streak_length}

Świetna robota! Ale pamiętaj - trzymaj się strategii!

Czas: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        self.send_telegram(message)
    
    def alert_loss_streak(self, streak_length):
        """Alert o serii przegranych"""
        if not self.enabled:
            return
        
        if streak_length < self.config['thresholds']['loss_streak']:
            return
        
        message = f"""
⚠️ <b>SERIA PRZEGRANYCH</b>

Przegranych z rzędu: {streak_length}

Rozważ:
- Sprawdzenie warunków rynkowych
- Zmniejszenie wielkości pozycji
- Przerwę w tradingu

Czas: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        self.send_telegram(message)
        self.send_email(
            "⚠️ Trading Bot: Seria przegranych",
            message.replace('<b>', '').replace('</b>', '')
        )
    
    def alert_daily_loss_limit(self, daily_pnl):
        """Alert o przekroczeniu dziennego limitu strat"""
        if not self.enabled:
            return
        
        if daily_pnl > self.config['thresholds']['daily_loss_limit']:
            return
        
        message = f"""
🛑 <b>DZIENNY LIMIT STRAT PRZEKROCZONY!</b>

Dzienna strata: ${daily_pnl:.2f}
Limit: ${self.config['thresholds']['daily_loss_limit']:.2f}

<b>ZALECENIE: ZATRZYMAJ TRADING NA DZIŚ</b>

Czas: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        self.send_telegram(message)
        self.send_email(
            "🛑 Trading Bot: LIMIT STRAT PRZEKROCZONY",
            message.replace('<b>', '').replace('</b>', '')
        )
    
    def test_alerts(self):
        """Testuj system alertów"""
        print("\n🔔 Testowanie systemu alertów...\n")
        
        test_message = f"""
🧪 <b>TEST ALERTU</b>

To jest wiadomość testowa z Twojego Trading Bot Alert System.

Jeśli to widzisz, alerty działają poprawnie! ✅

Czas: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        success = False
        
        if self.config['telegram']['enabled']:
            print("📱 Testowanie Telegram...")
            if self.send_telegram(test_message):
                success = True
        
        if self.config['email']['enabled']:
            print("📧 Testowanie Email...")
            if self.send_email("Trading Bot: Test Alert", test_message.replace('<b>', '').replace('</b>', '')):
                success = True
        
        if success:
            print("\n✅ Alerty skonfigurowane poprawnie!")
        else:
            print("\n❌ Sprawdź konfigurację alertów")
        
        return success


def setup_alerts():
    """Interaktywna konfiguracja alertów"""
    print("\n🔔 KONFIGURACJA SYSTEMU ALERTÓW\n")
    
    config = {
        'enabled': True,
        'telegram': {'enabled': False},
        'email': {'enabled': False},
        'thresholds': {
            'large_profit': 50,
            'large_loss': -30,
            'daily_loss_limit': -100,
            'win_streak': 5,
            'loss_streak': 3
        }
    }
    
    # Telegram
    if input("Czy chcesz włączyć alerty Telegram? (t/n) [n]: ").strip().lower() == 't':
        print("\n📱 Konfiguracja Telegram:")
        print("   1. Otwórz @BotFather w Telegram")
        print("   2. Wyślij: /newbot")
        print("   3. Postępuj zgodnie z instrukcjami")
        print("   4. Skopiuj token")
        print("   5. Wyślij wiadomość do swojego bota")
        print("   6. Odwiedź: https://api.telegram.org/bot<TOKEN>/getUpdates")
        print("   7. Znajdź 'chat_id' w odpowiedzi\n")
        
        token = input("Bot Token: ").strip()
        chat_id = input("Chat ID: ").strip()
        
        config['telegram'] = {
            'enabled': True,
            'bot_token': token,
            'chat_id': chat_id
        }
    
    # Email
    if input("\nCzy chcesz włączyć alerty Email? (t/n) [n]: ").strip().lower() == 't':
        print("\n📧 Konfiguracja Email:")
        print("   Dla Gmail:")
        print("   1. Włącz 2FA w ustawieniach Google")
        print("   2. Wygeneruj App Password")
        print("   3. Użyj tego hasła (nie hasła do Gmail)\n")
        
        sender = input("Adres email nadawcy: ").strip()
        password = input("Hasło (App Password dla Gmail): ").strip()
        recipient = input("Adres email odbiorcy: ").strip()
        
        config['email'] = {
            'enabled': True,
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'sender_email': sender,
            'sender_password': password,
            'recipient_email': recipient
        }
    
    # Zapisz konfigurację
    os.makedirs('config', exist_ok=True)
    with open('config/alerts_config.json', 'w') as f:
        json.dump(config, f, indent=2)
    
    print("\n✅ Konfiguracja zapisana w: config/alerts_config.json")
    
    # Test
    if input("\nCzy chcesz przetestować alerty? (t/n) [t]: ").strip().lower() != 'n':
        alert_system = AlertSystem()
        alert_system.test_alerts()


def main():
    print("\n🔔 TRADING BOT ALERT SYSTEM\n")
    
    print("1. Konfiguruj alerty")
    print("2. Testuj alerty")
    print("3. Przykład użycia w kodzie")
    
    choice = input("\nWybór [1]: ").strip() or "1"
    
    if choice == '1':
        setup_alerts()
    
    elif choice == '2':
        alert_system = AlertSystem()
        alert_system.test_alerts()
    
    elif choice == '3':
        print("\n📝 Przykład użycia w kodzie bota:\n")
        print("""
from alert_system import AlertSystem

# Inicjalizacja
alerts = AlertSystem()

# Alert o nowej pozycji
alerts.alert_new_position('long', 'BTC/USDT', 45000, 0.1)

# Alert o zamknięciu pozycji
alerts.alert_position_closed('BTC/USDT', 50.25, 5.2, 'Take Profit')

# Alert o serii
alerts.alert_win_streak(5)  # 5 wygranych z rzędu
alerts.alert_loss_streak(3)  # 3 przegrane z rzędu

# Podsumowanie dnia
daily_stats = {
    'total_trades': 10,
    'wins': 6,
    'losses': 4,
    'win_rate': 60.0,
    'total_pnl': 125.50,
    'largest_win': 45.00,
    'largest_loss': -20.00,
    'current_balance': 625.50
}
alerts.alert_daily_summary(daily_stats)
""")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Przerwano.")
    except Exception as e:
        print(f"\n❌ Błąd: {e}")
