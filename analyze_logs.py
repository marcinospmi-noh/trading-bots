#!/usr/bin/env python3
"""
LOG ANALYZER
Analizuje logi z botów i generuje raporty z metrykami
"""

import json
import os
from datetime import datetime, timedelta
from collections import defaultdict
import statistics

class LogAnalyzer:
    def __init__(self, log_dir='../logs'):
        self.log_dir = log_dir
        self.trades = []
        
    def load_trades_from_logs(self, bot_type='crypto'):
        """Wczytaj transakcje z logów"""
        # To jest przykładowa implementacja
        # W rzeczywistości boty powinny zapisywać JSON do plików
        print(f"📂 Szukam logów w: {self.log_dir}")
        
        # Przykładowe dane (w produkcji wczytaj z plików)
        self.trades = self._generate_sample_data()
        print(f"✅ Wczytano {len(self.trades)} transakcji")
        
    def _generate_sample_data(self):
        """Generuj przykładowe dane dla demonstracji"""
        import random
        from datetime import datetime, timedelta
        
        trades = []
        current_time = datetime.now() - timedelta(days=30)
        
        for i in range(50):
            is_win = random.random() < 0.58  # 58% win rate
            
            if is_win:
                pnl = random.uniform(5, 25)
                pnl_pct = random.uniform(1, 5)
            else:
                pnl = random.uniform(-15, -3)
                pnl_pct = random.uniform(-3, -0.5)
            
            trade = {
                'entry_time': current_time,
                'exit_time': current_time + timedelta(minutes=random.randint(5, 120)),
                'side': random.choice(['long', 'short']),
                'entry_price': 45000 + random.uniform(-1000, 1000),
                'exit_price': 45000 + random.uniform(-1000, 1000),
                'pnl': pnl,
                'pnl_pct': pnl_pct,
                'reason': 'Take Profit' if is_win else 'Stop Loss'
            }
            
            trades.append(trade)
            current_time += timedelta(hours=random.randint(1, 24))
        
        return trades
    
    def calculate_metrics(self):
        """Oblicz kluczowe metryki"""
        if not self.trades:
            return None
        
        total_trades = len(self.trades)
        winning_trades = [t for t in self.trades if t['pnl'] > 0]
        losing_trades = [t for t in self.trades if t['pnl'] <= 0]
        
        total_pnl = sum(t['pnl'] for t in self.trades)
        
        metrics = {
            'total_trades': total_trades,
            'winning_trades': len(winning_trades),
            'losing_trades': len(losing_trades),
            'win_rate': len(winning_trades) / total_trades * 100,
            'total_pnl': total_pnl,
            'avg_win': statistics.mean([t['pnl'] for t in winning_trades]) if winning_trades else 0,
            'avg_loss': statistics.mean([t['pnl'] for t in losing_trades]) if losing_trades else 0,
            'largest_win': max([t['pnl'] for t in winning_trades]) if winning_trades else 0,
            'largest_loss': min([t['pnl'] for t in losing_trades]) if losing_trades else 0,
            'profit_factor': abs(sum([t['pnl'] for t in winning_trades]) / sum([t['pnl'] for t in losing_trades])) if losing_trades and sum([t['pnl'] for t in losing_trades]) != 0 else 0,
        }
        
        # Oblicz średni czas trwania
        durations = [(t['exit_time'] - t['entry_time']).total_seconds() / 60 for t in self.trades]
        metrics['avg_duration_minutes'] = statistics.mean(durations)
        
        # Oblicz drawdown
        equity_curve = [500]  # Starting balance
        for trade in self.trades:
            equity_curve.append(equity_curve[-1] + trade['pnl'])
        
        peak = equity_curve[0]
        max_dd = 0
        for equity in equity_curve:
            if equity > peak:
                peak = equity
            dd = (peak - equity) / peak * 100
            if dd > max_dd:
                max_dd = dd
        
        metrics['max_drawdown'] = max_dd
        metrics['final_balance'] = equity_curve[-1]
        metrics['return_pct'] = (equity_curve[-1] - equity_curve[0]) / equity_curve[0] * 100
        
        return metrics
    
    def analyze_by_time(self):
        """Analiza według godzin dnia"""
        hourly_stats = defaultdict(lambda: {'trades': 0, 'wins': 0, 'total_pnl': 0})
        
        for trade in self.trades:
            hour = trade['entry_time'].hour
            hourly_stats[hour]['trades'] += 1
            if trade['pnl'] > 0:
                hourly_stats[hour]['wins'] += 1
            hourly_stats[hour]['total_pnl'] += trade['pnl']
        
        return dict(hourly_stats)
    
    def analyze_by_day(self):
        """Analiza według dni tygodnia"""
        daily_stats = defaultdict(lambda: {'trades': 0, 'wins': 0, 'total_pnl': 0})
        
        days = ['Poniedziałek', 'Wtorek', 'Środa', 'Czwartek', 'Piątek', 'Sobota', 'Niedziela']
        
        for trade in self.trades:
            day = days[trade['entry_time'].weekday()]
            daily_stats[day]['trades'] += 1
            if trade['pnl'] > 0:
                daily_stats[day]['wins'] += 1
            daily_stats[day]['total_pnl'] += trade['pnl']
        
        return dict(daily_stats)
    
    def analyze_streaks(self):
        """Analiza serii wygranych/przegranych"""
        current_streak = 0
        max_win_streak = 0
        max_loss_streak = 0
        current_is_win = None
        
        for trade in self.trades:
            is_win = trade['pnl'] > 0
            
            if current_is_win is None or current_is_win == is_win:
                current_streak += 1
            else:
                if current_is_win:
                    max_win_streak = max(max_win_streak, current_streak)
                else:
                    max_loss_streak = max(max_loss_streak, current_streak)
                current_streak = 1
            
            current_is_win = is_win
        
        # Sprawdź ostatnią serię
        if current_is_win:
            max_win_streak = max(max_win_streak, current_streak)
        else:
            max_loss_streak = max(max_loss_streak, current_streak)
        
        return {
            'max_win_streak': max_win_streak,
            'max_loss_streak': max_loss_streak
        }
    
    def generate_report(self):
        """Generuj kompletny raport"""
        print("\n" + "="*70)
        print("📊 RAPORT ANALIZY TRADINGU")
        print("="*70)
        
        metrics = self.calculate_metrics()
        
        if not metrics:
            print("\n❌ Brak danych do analizy")
            return
        
        # Podstawowe statystyki
        print(f"\n💰 PODSUMOWANIE FINANSOWE:")
        print(f"   Kapitał początkowy:  $500.00")
        print(f"   Kapitał końcowy:     ${metrics['final_balance']:.2f}")
        print(f"   Całkowity P&L:       ${metrics['total_pnl']:.2f}")
        print(f"   Zwrot:               {metrics['return_pct']:+.2f}%")
        
        # Statystyki transakcji
        print(f"\n📈 STATYSTYKI TRANSAKCJI:")
        print(f"   Całkowite:           {metrics['total_trades']}")
        print(f"   Wygrane:             {metrics['winning_trades']} ({metrics['win_rate']:.1f}%)")
        print(f"   Przegrane:           {metrics['losing_trades']} ({100-metrics['win_rate']:.1f}%)")
        print(f"   Profit Factor:       {metrics['profit_factor']:.2f}")
        
        # Średnie wartości
        print(f"\n💵 ŚREDNIE WARTOŚCI:")
        print(f"   Średnia wygrana:     ${metrics['avg_win']:.2f}")
        print(f"   Średnia przegrana:   ${metrics['avg_loss']:.2f}")
        print(f"   Risk/Reward Ratio:   {abs(metrics['avg_win']/metrics['avg_loss']):.2f}" if metrics['avg_loss'] != 0 else "   Risk/Reward Ratio:   N/A")
        print(f"   Czas w pozycji:      {metrics['avg_duration_minutes']:.1f} minut")
        
        # Ekstrema
        print(f"\n🎯 NAJLEPSZE I NAJGORSZE:")
        print(f"   Największa wygrana:  ${metrics['largest_win']:.2f}")
        print(f"   Największa strata:   ${metrics['largest_loss']:.2f}")
        print(f"   Max Drawdown:        {metrics['max_drawdown']:.2f}%")
        
        # Serie
        streaks = self.analyze_streaks()
        print(f"\n🔥 SERIE:")
        print(f"   Najdłuższa seria wygranych:  {streaks['max_win_streak']}")
        print(f"   Najdłuższa seria przegranych: {streaks['max_loss_streak']}")
        
        # Analiza czasowa
        print(f"\n⏰ NAJLEPSZE GODZINY (Top 5):")
        hourly = self.analyze_by_time()
        sorted_hours = sorted(hourly.items(), key=lambda x: x[1]['total_pnl'], reverse=True)[:5]
        for hour, stats in sorted_hours:
            wr = (stats['wins'] / stats['trades'] * 100) if stats['trades'] > 0 else 0
            print(f"   {hour:02d}:00 - Trades: {stats['trades']}, WR: {wr:.1f}%, P&L: ${stats['total_pnl']:.2f}")
        
        # Analiza według dni
        print(f"\n📅 NAJLEPSZE DNI TYGODNIA:")
        daily = self.analyze_by_day()
        sorted_days = sorted(daily.items(), key=lambda x: x[1]['total_pnl'], reverse=True)
        for day, stats in sorted_days:
            if stats['trades'] > 0:
                wr = stats['wins'] / stats['trades'] * 100
                print(f"   {day:12} - Trades: {stats['trades']}, WR: {wr:.1f}%, P&L: ${stats['total_pnl']:.2f}")
        
        # Ocena
        print(f"\n🎯 OCENA STRATEGII:")
        score = 0
        if metrics['win_rate'] >= 55: score += 1
        if metrics['profit_factor'] >= 1.5: score += 1
        if metrics['max_drawdown'] < 20: score += 1
        if metrics['total_pnl'] > 0: score += 1
        if metrics['winning_trades'] > metrics['losing_trades']: score += 1
        
        if score >= 4:
            rating = "✅ DOSKONAŁA - Gotowa do real money z małą kwotą"
        elif score >= 3:
            rating = "✅ DOBRA - Wymaga jeszcze optymalizacji"
        elif score >= 2:
            rating = "⚠️  ŚREDNIA - Potrzeba więcej testów i zmian"
        else:
            rating = "❌ SŁABA - NIE używaj tej strategii na real money!"
        
        print(f"   {rating}")
        print(f"   Punkty: {score}/5")
        
        # Rekomendacje
        print(f"\n💡 REKOMENDACJE:")
        if metrics['win_rate'] < 55:
            print("   ⚠️  Win rate < 55% - Rozważ filtrowanie słabych sygnałów")
        if metrics['profit_factor'] < 1.5:
            print("   ⚠️  Profit factor < 1.5 - Popraw stosunek TP/SL")
        if metrics['max_drawdown'] > 20:
            print("   ⚠️  Drawdown > 20% - Zmniejsz ryzyko per trade")
        if abs(metrics['avg_win']/metrics['avg_loss']) < 1.5:
            print("   ⚠️  R:R < 1.5 - Zwiększ take profit lub zmniejsz stop loss")
        
        if score >= 4:
            print("   ✅ Strategia wygląda obiecująco!")
            print("   ✅ Rozważ przejście na real money z małą kwotą ($100-200)")
        
        print(f"\n{'='*70}\n")
        
        return metrics
    
    def export_to_json(self, filename='report.json'):
        """Eksportuj raport do JSON"""
        metrics = self.calculate_metrics()
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'metrics': metrics,
            'hourly_analysis': self.analyze_by_time(),
            'daily_analysis': self.analyze_by_day(),
            'streaks': self.analyze_streaks(),
            'trades': [
                {
                    'entry_time': t['entry_time'].isoformat(),
                    'exit_time': t['exit_time'].isoformat(),
                    'side': t['side'],
                    'pnl': t['pnl'],
                    'pnl_pct': t['pnl_pct'],
                    'reason': t['reason']
                } for t in self.trades
            ]
        }
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"✅ Raport zapisany do: {filename}")


def main():
    print("\n📊 LOG ANALYZER - Analiza Wyników Tradingu\n")
    
    analyzer = LogAnalyzer()
    
    print("1. Crypto Bot")
    print("2. Stocks Bot")
    print("3. Oba")
    
    choice = input("\nWybierz bot do analizy [1]: ").strip() or "1"
    
    if choice in ['1', '3']:
        print("\n🪙 Analizuję Crypto Bot...")
        analyzer.load_trades_from_logs('crypto')
        metrics = analyzer.generate_report()
        
        if input("\nZapisać raport do JSON? (t/n) [t]: ").strip().lower() != 'n':
            analyzer.export_to_json('../logs/crypto_report.json')
    
    if choice in ['2', '3']:
        print("\n📈 Analizuję Stocks Bot...")
        analyzer = LogAnalyzer()
        analyzer.load_trades_from_logs('stocks')
        metrics = analyzer.generate_report()
        
        if input("\nZapisać raport do JSON? (t/n) [t]: ").strip().lower() != 'n':
            analyzer.export_to_json('../logs/stocks_report.json')
    
    print("\n✅ Analiza zakończona!")
    print("\n💡 Protip: Uruchamiaj analizę co tydzień aby śledzić progress")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Przerwano.")
    except Exception as e:
        print(f"\n❌ Błąd: {e}")
