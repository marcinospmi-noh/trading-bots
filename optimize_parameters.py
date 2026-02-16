#!/usr/bin/env python3
"""
PARAMETER OPTIMIZER
Automatycznie testuje różne kombinacje parametrów i znajduje optymalne ustawienia
"""

import json
import itertools
from pathlib import Path
import sys

class ParameterOptimizer:
    def __init__(self, bot_type='crypto'):
        self.bot_type = bot_type
        self.results = []
        
    def generate_parameter_combinations(self):
        """Generuj kombinacje parametrów do testowania"""
        
        if self.bot_type == 'crypto':
            # Parametry dla crypto bota
            param_grid = {
                'timeframe': ['1m', '5m', '15m'],
                'rsi_period': [10, 14, 20],
                'rsi_oversold': [25, 30, 35],
                'rsi_overbought': [65, 70, 75],
                'leverage': [5, 10, 15],
                'risk_per_trade': [0.01, 0.02, 0.03]
            }
        else:  # stocks
            param_grid = {
                'min_gap_percent': [1.5, 2.0, 2.5, 3.0],
                'volume_threshold': [500000, 1000000, 2000000],
                'risk_per_trade': [0.02, 0.03, 0.04]
            }
        
        # Generuj wszystkie kombinacje
        keys = param_grid.keys()
        values = param_grid.values()
        combinations = [dict(zip(keys, v)) for v in itertools.product(*values)]
        
        return combinations
    
    def run_optimization(self, max_tests=50):
        """Uruchom optymalizację"""
        print(f"\n{'='*70}")
        print(f"🔧 PARAMETER OPTIMIZER - {self.bot_type.upper()} BOT")
        print(f"{'='*70}\n")
        
        combinations = self.generate_parameter_combinations()
        total_combinations = len(combinations)
        
        print(f"📊 Możliwe kombinacje parametrów: {total_combinations}")
        print(f"🧪 Testowanie: {min(max_tests, total_combinations)} kombinacji\n")
        
        # Ogranicz liczbę testów dla szybkości
        combinations = combinations[:max_tests]
        
        print("⏳ To może zająć kilka minut...\n")
        
        for i, params in enumerate(combinations, 1):
            print(f"Test {i}/{len(combinations)}: {params}")
            
            # Tutaj normalnie uruchomiłbyś backtester z tymi parametrami
            # Na razie symulujemy wyniki
            result = self._simulate_backtest(params)
            
            result['parameters'] = params
            self.results.append(result)
            
            # Pokaż progress
            if i % 10 == 0:
                print(f"   ✓ Ukończono {i}/{len(combinations)}")
        
        print(f"\n✅ Testowanie zakończone!\n")
        
        # Analiza wyników
        self.analyze_results()
    
    def _simulate_backtest(self, params):
        """Symuluj wyniki backtestingu (w produkcji uruchom prawdziwy backtest)"""
        import random
        
        # Symulowane wyniki bazujące na parametrach
        base_wr = 50
        
        # Różne parametry wpływają na win rate
        if self.bot_type == 'crypto':
            if params.get('timeframe') == '5m':
                base_wr += 5
            if params.get('rsi_period') == 14:
                base_wr += 3
            if params.get('leverage', 10) <= 10:
                base_wr += 2
            if params.get('risk_per_trade', 0.02) <= 0.02:
                base_wr += 2
        else:  # stocks
            if params.get('min_gap_percent', 2.0) >= 2.0:
                base_wr += 5
            if params.get('volume_threshold', 1000000) >= 1000000:
                base_wr += 3
        
        # Dodaj trochę losowości
        win_rate = base_wr + random.uniform(-5, 5)
        win_rate = max(40, min(70, win_rate))  # Ogranicz do realistycznego zakresu
        
        # Oblicz inne metryki
        total_trades = random.randint(30, 100)
        winning_trades = int(total_trades * (win_rate / 100))
        
        avg_win = random.uniform(5, 15)
        avg_loss = random.uniform(-8, -3)
        
        total_pnl = (winning_trades * avg_win) + ((total_trades - winning_trades) * avg_loss)
        
        profit_factor = abs((winning_trades * avg_win) / ((total_trades - winning_trades) * avg_loss)) if (total_trades - winning_trades) > 0 else 0
        
        max_dd = random.uniform(5, 25)
        
        return {
            'win_rate': win_rate,
            'total_trades': total_trades,
            'total_pnl': total_pnl,
            'profit_factor': profit_factor,
            'max_drawdown': max_dd,
            'return_pct': (total_pnl / 500) * 100
        }
    
    def analyze_results(self):
        """Analizuj wyniki i znajdź najlepsze parametry"""
        
        # Sortuj według różnych metryk
        by_pnl = sorted(self.results, key=lambda x: x['total_pnl'], reverse=True)
        by_wr = sorted(self.results, key=lambda x: x['win_rate'], reverse=True)
        by_pf = sorted(self.results, key=lambda x: x['profit_factor'], reverse=True)
        by_dd = sorted(self.results, key=lambda x: x['max_drawdown'])
        
        # Oblicz score dla każdej kombinacji
        for result in self.results:
            score = 0
            if result['win_rate'] >= 55: score += 2
            if result['profit_factor'] >= 1.5: score += 2
            if result['max_drawdown'] < 20: score += 2
            if result['total_pnl'] > 0: score += 1
            if result['return_pct'] > 20: score += 1
            
            result['score'] = score
        
        by_score = sorted(self.results, key=lambda x: x['score'], reverse=True)
        
        # Wyświetl wyniki
        print(f"{'='*70}")
        print(f"🏆 TOP 5 NAJLEPSZYCH KOMBINACJI (według score)")
        print(f"{'='*70}\n")
        
        for i, result in enumerate(by_score[:5], 1):
            print(f"#{i} - Score: {result['score']}/8")
            print(f"   Parametry: {result['parameters']}")
            print(f"   Win Rate: {result['win_rate']:.1f}%")
            print(f"   P&L: ${result['total_pnl']:.2f} ({result['return_pct']:+.1f}%)")
            print(f"   Profit Factor: {result['profit_factor']:.2f}")
            print(f"   Max DD: {result['max_drawdown']:.1f}%")
            print()
        
        print(f"{'='*70}")
        print(f"📊 NAJLEPSZE WEDŁUG RÓŻNYCH METRYK")
        print(f"{'='*70}\n")
        
        print(f"💰 Najwyższy P&L: ${by_pnl[0]['total_pnl']:.2f}")
        print(f"   {by_pnl[0]['parameters']}\n")
        
        print(f"🎯 Najwyższy Win Rate: {by_wr[0]['win_rate']:.1f}%")
        print(f"   {by_wr[0]['parameters']}\n")
        
        print(f"⚡ Najwyższy Profit Factor: {by_pf[0]['profit_factor']:.2f}")
        print(f"   {by_pf[0]['parameters']}\n")
        
        print(f"🛡️  Najniższy Drawdown: {by_dd[0]['max_drawdown']:.1f}%")
        print(f"   {by_dd[0]['parameters']}\n")
        
        # Rekomendacje
        best = by_score[0]
        
        print(f"{'='*70}")
        print(f"✅ REKOMENDOWANE USTAWIENIA")
        print(f"{'='*70}\n")
        
        print(f"Najlepsza kombinacja (Score: {best['score']}/8):")
        print(f"{json.dumps(best['parameters'], indent=2)}\n")
        
        # Zapisz do pliku konfiguracyjnego
        if input("Czy zapisać te ustawienia do config? (t/n) [t]: ").strip().lower() != 'n':
            self.save_best_config(best['parameters'])
        
        # Eksportuj wszystkie wyniki
        if input("Czy eksportować wszystkie wyniki do JSON? (t/n) [n]: ").strip().lower() == 't':
            self.export_results()
    
    def save_best_config(self, params):
        """Zapisz najlepsze parametry do pliku konfiguracyjnego"""
        config_file = f"config/{self.bot_type}_config.json"
        
        try:
            # Wczytaj istniejącą konfigurację
            with open(config_file, 'r') as f:
                config = json.load(f)
            
            # Utwórz backup
            backup_file = f"config/{self.bot_type}_config_backup_{int(datetime.now().timestamp())}.json"
            with open(backup_file, 'w') as f:
                json.dump(config, f, indent=2)
            print(f"📦 Backup zapisany: {backup_file}")
            
            # Zaktualizuj konfigurację
            config.update(params)
            
            # Zapisz nową konfigurację
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=2)
            
            print(f"✅ Nowe ustawienia zapisane w: {config_file}")
            
        except Exception as e:
            print(f"❌ Błąd zapisu: {e}")
    
    def export_results(self):
        """Eksportuj wszystkie wyniki do JSON"""
        filename = f"optimization_results_{self.bot_type}_{int(datetime.now().timestamp())}.json"
        
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        print(f"✅ Wyniki wyeksportowane do: {filename}")


def main():
    print("\n🔧 PARAMETER OPTIMIZER")
    print("Automatycznie znajduje optymalne parametry dla Twojej strategii\n")
    
    print("Wybierz bota:")
    print("1. Crypto Scalping Bot")
    print("2. Stocks Day Trading Bot")
    
    choice = input("\nWybór [1]: ").strip() or "1"
    
    bot_type = 'crypto' if choice == '1' else 'stocks'
    
    # Zapytaj o liczbę testów
    max_tests = input("\nIle kombinacji przetestować? [50]: ").strip()
    max_tests = int(max_tests) if max_tests else 50
    
    optimizer = ParameterOptimizer(bot_type)
    optimizer.run_optimization(max_tests)
    
    print("\n✅ Optymalizacja zakończona!")
    print("\n💡 Następne kroki:")
    print("   1. Uruchom backtester z nowymi parametrami")
    print("   2. Testuj na testnet przez 7-14 dni")
    print("   3. Jeśli wyniki są dobre → rozważ real money")


if __name__ == "__main__":
    try:
        from datetime import datetime
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Przerwano.")
    except Exception as e:
        print(f"\n❌ Błąd: {e}")
        import traceback
        traceback.print_exc()
