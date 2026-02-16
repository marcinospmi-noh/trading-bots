#!/usr/bin/env python3
"""
RISK CALCULATOR
Kalkulator ryzyka, wielkości pozycji i potencjalnych zysków/strat
"""

class RiskCalculator:
    def __init__(self, balance=500):
        self.balance = balance
        
    def calculate_position_size(self, entry_price, stop_loss, risk_percent=2, leverage=1):
        """
        Oblicz optymalną wielkość pozycji
        
        Args:
            entry_price: Cena wejścia
            stop_loss: Poziom stop loss
            risk_percent: Procent kapitału do zaryzykowania (default 2%)
            leverage: Dźwignia (default 1)
        """
        risk_amount = self.balance * (risk_percent / 100)
        stop_distance = abs(entry_price - stop_loss)
        stop_distance_pct = stop_distance / entry_price
        
        # Wielkość pozycji bez leverage
        position_size_base = risk_amount / stop_distance
        
        # Z leverage
        position_size = position_size_base * leverage / entry_price
        
        # Wartość pozycji w USD
        position_value = position_size * entry_price
        
        # Margin required (z leverage)
        margin_required = position_value / leverage
        
        return {
            'position_size': position_size,
            'position_value': position_value,
            'margin_required': margin_required,
            'risk_amount': risk_amount,
            'stop_distance_pct': stop_distance_pct * 100
        }
    
    def calculate_pnl(self, entry_price, exit_price, position_size, leverage=1, side='long'):
        """
        Oblicz P&L dla transakcji
        
        Args:
            entry_price: Cena wejścia
            exit_price: Cena wyjścia
            position_size: Wielkość pozycji
            leverage: Dźwignia
            side: 'long' lub 'short'
        """
        if side == 'long':
            price_change = exit_price - entry_price
        else:  # short
            price_change = entry_price - exit_price
        
        pnl = price_change * position_size * leverage
        pnl_pct = (price_change / entry_price) * 100 * leverage
        
        return {
            'pnl': pnl,
            'pnl_pct': pnl_pct,
            'new_balance': self.balance + pnl
        }
    
    def calculate_risk_reward(self, entry_price, stop_loss, take_profit):
        """Oblicz stosunek risk/reward"""
        risk = abs(entry_price - stop_loss)
        reward = abs(take_profit - entry_price)
        
        rr_ratio = reward / risk if risk > 0 else 0
        
        return {
            'risk': risk,
            'reward': reward,
            'ratio': rr_ratio
        }
    
    def calculate_breakeven_wr(self, avg_win, avg_loss):
        """
        Oblicz minimalny win rate potrzebny do breakeven
        
        Formula: WR = |avg_loss| / (avg_win + |avg_loss|)
        """
        if avg_win + abs(avg_loss) == 0:
            return 0
        
        breakeven_wr = abs(avg_loss) / (avg_win + abs(avg_loss)) * 100
        
        return breakeven_wr
    
    def calculate_kelly_criterion(self, win_rate, avg_win, avg_loss):
        """
        Oblicz optymalną wielkość pozycji według Kelly Criterion
        
        Kelly% = W - [(1-W)/R]
        gdzie W = win rate, R = avg_win/avg_loss
        """
        W = win_rate / 100
        R = abs(avg_win / avg_loss) if avg_loss != 0 else 0
        
        kelly_pct = W - ((1 - W) / R) if R > 0 else 0
        
        # Zaleca się użycie połowy Kelly (Half Kelly) dla bezpieczeństwa
        half_kelly = kelly_pct / 2
        
        return {
            'full_kelly': kelly_pct * 100,
            'half_kelly': half_kelly * 100,
            'recommended': min(half_kelly * 100, 5)  # Max 5%
        }
    
    def simulate_scenarios(self, entry_price, stop_loss, take_profit, position_size, leverage=1):
        """Symuluj różne scenariusze"""
        
        scenarios = {
            'take_profit': self.calculate_pnl(entry_price, take_profit, position_size, leverage),
            'stop_loss': self.calculate_pnl(entry_price, stop_loss, position_size, leverage),
            'breakeven': self.calculate_pnl(entry_price, entry_price, position_size, leverage),
        }
        
        # Dodatkowe scenariusze (połowa drogi do TP/SL)
        half_tp = entry_price + (take_profit - entry_price) / 2
        half_sl = entry_price + (stop_loss - entry_price) / 2
        
        scenarios['half_take_profit'] = self.calculate_pnl(entry_price, half_tp, position_size, leverage)
        scenarios['half_stop_loss'] = self.calculate_pnl(entry_price, half_sl, position_size, leverage)
        
        return scenarios
    
    def max_loss_calculator(self, risk_per_trade=2, max_consecutive_losses=5):
        """Oblicz maksymalną możliwą stratę"""
        
        results = []
        current_balance = self.balance
        
        for i in range(max_consecutive_losses):
            loss_amount = current_balance * (risk_per_trade / 100)
            current_balance -= loss_amount
            
            results.append({
                'loss_number': i + 1,
                'loss_amount': loss_amount,
                'remaining_balance': current_balance,
                'total_loss_pct': (self.balance - current_balance) / self.balance * 100
            })
        
        return results


def interactive_calculator():
    """Interaktywny kalkulator"""
    print("\n💰 RISK CALCULATOR\n")
    print("Pomaga obliczyć wielkość pozycji, P&L i risk/reward\n")
    
    # Pobierz dane od użytkownika
    try:
        balance = float(input("Twój kapitał ($) [500]: ") or "500")
        
        print("\n📊 PARAMETRY TRANSAKCJI:\n")
        entry = float(input("Cena wejścia: "))
        stop = float(input("Stop Loss: "))
        take = float(input("Take Profit: "))
        
        side = input("Long czy Short? [long]: ").strip().lower() or "long"
        
        risk_pct = float(input("\nRyzyko per trade (%) [2]: ") or "2")
        leverage = float(input("Dźwignia [1]: ") or "1")
        
    except ValueError:
        print("❌ Błędne dane!")
        return
    
    # Obliczenia
    calc = RiskCalculator(balance)
    
    print(f"\n{'='*70}")
    print(f"📊 ANALIZA TRANSAKCJI")
    print(f"{'='*70}\n")
    
    # Wielkość pozycji
    pos_size = calc.calculate_position_size(entry, stop, risk_pct, leverage)
    
    print(f"💼 WIELKOŚĆ POZYCJI:")
    print(f"   Position Size:    {pos_size['position_size']:.4f} BTC")
    print(f"   Position Value:   ${pos_size['position_value']:.2f}")
    print(f"   Margin Required:  ${pos_size['margin_required']:.2f}")
    print(f"   Risk Amount:      ${pos_size['risk_amount']:.2f} ({risk_pct}%)")
    print(f"   Stop Distance:    {pos_size['stop_distance_pct']:.2f}%")
    
    # Risk/Reward
    rr = calc.calculate_risk_reward(entry, stop, take)
    
    print(f"\n⚖️  RISK/REWARD:")
    print(f"   Risk:             ${rr['risk']:.2f}")
    print(f"   Reward:           ${rr['reward']:.2f}")
    print(f"   R:R Ratio:        1:{rr['ratio']:.2f}")
    
    if rr['ratio'] < 1.5:
        print(f"   ⚠️  Uwaga: R:R < 1.5 (zalecane min 1.5)")
    else:
        print(f"   ✅ Dobry stosunek R:R!")
    
    # Scenariusze
    print(f"\n🎯 MOŻLIWE SCENARIUSZE:")
    
    scenarios = calc.simulate_scenarios(
        entry, stop, take,
        pos_size['position_size'],
        leverage
    )
    
    print(f"   Take Profit:      ${scenarios['take_profit']['pnl']:+.2f} ({scenarios['take_profit']['pnl_pct']:+.2f}%) → ${scenarios['take_profit']['new_balance']:.2f}")
    print(f"   Half TP:          ${scenarios['half_take_profit']['pnl']:+.2f} ({scenarios['half_take_profit']['pnl_pct']:+.2f}%) → ${scenarios['half_take_profit']['new_balance']:.2f}")
    print(f"   Breakeven:        ${scenarios['breakeven']['pnl']:+.2f}")
    print(f"   Half SL:          ${scenarios['half_stop_loss']['pnl']:+.2f} ({scenarios['half_stop_loss']['pnl_pct']:+.2f}%) → ${scenarios['half_stop_loss']['new_balance']:.2f}")
    print(f"   Stop Loss:        ${scenarios['stop_loss']['pnl']:+.2f} ({scenarios['stop_loss']['pnl_pct']:+.2f}%) → ${scenarios['stop_loss']['new_balance']:.2f}")
    
    # Win Rate wymagany
    avg_win_example = abs(scenarios['take_profit']['pnl'])
    avg_loss_example = abs(scenarios['stop_loss']['pnl'])
    
    breakeven_wr = calc.calculate_breakeven_wr(avg_win_example, -avg_loss_example)
    
    print(f"\n📊 WYMAGANY WIN RATE:")
    print(f"   Breakeven WR:     {breakeven_wr:.1f}%")
    print(f"   Zalecany WR:      {breakeven_wr + 10:.1f}% (dla stabilnych zysków)")
    
    # Kelly Criterion (przykład)
    print(f"\n🎲 KELLY CRITERION (przy 55% WR):")
    kelly = calc.calculate_kelly_criterion(55, avg_win_example, -avg_loss_example)
    print(f"   Full Kelly:       {kelly['full_kelly']:.2f}%")
    print(f"   Half Kelly:       {kelly['half_kelly']:.2f}%")
    print(f"   Zalecane:         {kelly['recommended']:.2f}%")
    print(f"   Obecne ryzyko:    {risk_pct:.2f}%")
    
    if risk_pct > kelly['recommended']:
        print(f"   ⚠️  Ryzykujesz więcej niż Kelly suggests!")
    
    # Scenariusz strat
    print(f"\n💀 SCENARIUSZ SERII PRZEGRANYCH ({risk_pct}% per trade):")
    max_losses = calc.max_loss_calculator(risk_pct, 5)
    
    for loss in max_losses:
        print(f"   Strata #{loss['loss_number']}: -${loss['loss_amount']:.2f} → ${loss['remaining_balance']:.2f} (-{loss['total_loss_pct']:.1f}%)")
    
    print(f"\n{'='*70}\n")
    
    # Rekomendacje
    print("💡 REKOMENDACJE:")
    
    if rr['ratio'] >= 2:
        print("   ✅ Świetny R:R ratio!")
    elif rr['ratio'] >= 1.5:
        print("   ✅ Dobry R:R ratio")
    else:
        print("   ⚠️  Rozważ zwiększenie take profit lub zmniejszenie stop loss")
    
    if risk_pct <= 2:
        print("   ✅ Konserwatywne ryzyko")
    elif risk_pct <= 3:
        print("   ⚠️  Umiarkowane ryzyko")
    else:
        print("   ⚠️  Wysokie ryzyko - rozważ zmniejszenie do 2-3%")
    
    if leverage > 10:
        print("   ⚠️  Wysoka dźwignia - zwiększa ryzyko!")


def main():
    print("\n💰 TRADING RISK CALCULATOR\n")
    
    print("1. Interaktywny kalkulator")
    print("2. Przykład użycia")
    
    choice = input("\nWybór [1]: ").strip() or "1"
    
    if choice == '1':
        interactive_calculator()
    
    elif choice == '2':
        print("\n📝 Przykład użycia:\n")
        print("""
from risk_calculator import RiskCalculator

# Inicjalizacja
calc = RiskCalculator(balance=500)

# Oblicz wielkość pozycji
pos = calc.calculate_position_size(
    entry_price=45000,
    stop_loss=44500,
    risk_percent=2,
    leverage=10
)

print(f"Position size: {pos['position_size']} BTC")
print(f"Margin required: ${pos['margin_required']}")

# Oblicz P&L
pnl = calc.calculate_pnl(
    entry_price=45000,
    exit_price=46000,
    position_size=pos['position_size'],
    leverage=10,
    side='long'
)

print(f"P&L: ${pnl['pnl']} ({pnl['pnl_pct']}%)")

# Oblicz Risk/Reward
rr = calc.calculate_risk_reward(
    entry_price=45000,
    stop_loss=44500,
    take_profit=46500
)

print(f"R:R Ratio: 1:{rr['ratio']}")
""")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Przerwano.")
    except Exception as e:
        print(f"\n❌ Błąd: {e}")
        import traceback
        traceback.print_exc()
