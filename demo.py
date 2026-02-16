#!/usr/bin/env python3
"""
DEMO MODE - Symulacja bota bez połączenia z API
Zobacz jak bot działa bez potrzeby konfiguracji
"""

import random
import time
from datetime import datetime
import sys

class TradingBotDemo:
    def __init__(self, balance=500):
        self.balance = balance
        self.initial_balance = balance
        self.position = None
        self.trades = []
        
    def generate_price_movement(self, current_price, volatility=0.002):
        """Symuluj ruch ceny"""
        change = random.gauss(0, volatility)
        return current_price * (1 + change)
    
    def check_signal(self):
        """Symuluj generowanie sygnałów"""
        # 5% szansa na sygnał w każdej iteracji
        if random.random() < 0.05:
            return random.choice(['long', 'short'])
        return None
    
    def open_position(self, side, price):
        """Otwórz pozycję"""
        risk_amount = self.balance * 0.02
        leverage = 10
        
        atr = price * 0.02
        
        if side == 'long':
            stop_loss = price - (atr * 1.5)
            take_profit = price + (atr * 2.5)
        else:
            stop_loss = price + (atr * 1.5)
            take_profit = price - (atr * 2.5)
        
        position_size = (risk_amount / (atr * 1.5)) * leverage / price
        
        self.position = {
            'side': side,
            'entry_price': price,
            'size': position_size,
            'stop_loss': stop_loss,
            'take_profit': take_profit,
            'entry_time': datetime.now(),
            'leverage': leverage
        }
        
        print(f"\n{'🟢 LONG' if side == 'long' else '🔴 SHORT'} POSITION OPENED")
        print(f"   💵 Entry: ${price:.2f}")
        print(f"   📦 Size: {position_size:.3f} BTC")
        print(f"   🛑 Stop Loss: ${stop_loss:.2f}")
        print(f"   🎯 Take Profit: ${take_profit:.2f}")
    
    def check_exit(self, current_price):
        """Sprawdź czy zamknąć pozycję"""
        if not self.position:
            return
        
        entry = self.position['entry_price']
        side = self.position['side']
        
        should_close = False
        reason = ""
        
        if side == 'long':
            if current_price <= self.position['stop_loss']:
                should_close = True
                reason = "Stop Loss"
            elif current_price >= self.position['take_profit']:
                should_close = True
                reason = "Take Profit"
        else:
            if current_price >= self.position['stop_loss']:
                should_close = True
                reason = "Stop Loss"
            elif current_price <= self.position['take_profit']:
                should_close = True
                reason = "Take Profit"
        
        if should_close:
            self.close_position(current_price, reason)
    
    def close_position(self, price, reason):
        """Zamknij pozycję"""
        entry = self.position['entry_price']
        side = self.position['side']
        size = self.position['size']
        leverage = self.position['leverage']
        
        if side == 'long':
            pnl = (price - entry) * size * leverage
            pnl_pct = ((price - entry) / entry) * 100 * leverage
        else:
            pnl = (entry - price) * size * leverage
            pnl_pct = ((entry - price) / entry) * 100 * leverage
        
        self.balance += pnl
        
        duration = (datetime.now() - self.position['entry_time']).total_seconds()
        
        self.trades.append({
            'pnl': pnl,
            'pnl_pct': pnl_pct,
            'reason': reason
        })
        
        print(f"\n{'✅' if pnl > 0 else '❌'} POSITION CLOSED - {reason}")
        print(f"   Entry: ${entry:.2f} → Exit: ${price:.2f}")
        print(f"   P&L: ${pnl:.2f} ({pnl_pct:+.2f}%)")
        print(f"   Duration: {duration:.0f}s")
        print(f"   New Balance: ${self.balance:.2f}")
        
        self.position = None
    
    def print_stats(self):
        """Wyświetl statystyki"""
        if not self.trades:
            return
        
        total = len(self.trades)
        wins = len([t for t in self.trades if t['pnl'] > 0])
        total_pnl = sum([t['pnl'] for t in self.trades])
        
        print(f"\n{'='*60}")
        print(f"📊 SESSION STATISTICS")
        print(f"{'='*60}")
        print(f"Total Trades:     {total}")
        print(f"Wins:             {wins} ({wins/total*100:.1f}%)")
        print(f"Losses:           {total - wins}")
        print(f"Total P&L:        ${total_pnl:.2f}")
        print(f"Starting Balance: ${self.initial_balance:.2f}")
        print(f"Final Balance:    ${self.balance:.2f}")
        print(f"Return:           {(self.balance/self.initial_balance-1)*100:+.2f}%")
        print(f"{'='*60}\n")
    
    def run_demo(self, duration_seconds=120):
        """Uruchom demo"""
        print("\n" + "="*60)
        print("🎮 TRADING BOT DEMO MODE")
        print("="*60)
        print("\n📌 To jest symulacja - żadne prawdziwe API nie jest używane")
        print(f"⏱️  Demo będzie działać przez {duration_seconds} sekund")
        print(f"💰 Startowy balans: ${self.balance:.2f}\n")
        print("Obserwuj jak bot działa...\n")
        
        price = 45000  # Startowa cena BTC
        start_time = time.time()
        iteration = 0
        
        try:
            while (time.time() - start_time) < duration_seconds:
                iteration += 1
                
                # Symuluj ruch ceny
                price = self.generate_price_movement(price)
                
                # Sprawdź pozycję
                if self.position:
                    self.check_exit(price)
                
                # Szukaj sygnałów
                if not self.position:
                    signal = self.check_signal()
                    if signal:
                        self.open_position(signal, price)
                
                # Status co 10 iteracji
                if iteration % 10 == 0:
                    status = "📍 In Position" if self.position else "⏳ Waiting for Signal"
                    print(f"{status} | Price: ${price:.2f} | Balance: ${self.balance:.2f}")
                
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\n⚠️  Demo zatrzymane przez użytkownika")
        
        # Zamknij pozycję jeśli otwarta
        if self.position:
            self.close_position(price, "End of Demo")
        
        # Pokaż statystyki
        self.print_stats()
        
        print("🎓 To był tryb demo! Gotowy na prawdziwy testnet?")
        print("📚 Przeczytaj QUICKSTART.md aby zacząć!\n")

def main():
    print("\n👋 Witaj w Demo Mode!")
    print("\nTo pokazuje jak bot działa, bez potrzeby konfiguracji API.\n")
    
    try:
        duration = int(input("Ile sekund chcesz obserwować bota? [120]: ") or "120")
    except:
        duration = 120
    
    demo = TradingBotDemo(balance=500)
    demo.run_demo(duration_seconds=duration)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Do zobaczenia!")
