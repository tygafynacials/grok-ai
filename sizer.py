from config import RISK_PERCENT, MAX_RISK_PERCENT, MIN_RISK_PERCENT

class Sizer:
    """
    Dynamic position sizing.
    Increases size when winrate is high.
    Reduces size when in drawdown.
    """

    def __init__(self):
        self.recent_results = []

    def add_result(self, is_win: bool):
        self.recent_results.append(is_win)
        if len(self.recent_results) > 10:
            self.recent_results.pop(0)

    def calculate(self, balance: float, current_drawdown: float = 0.0) -> float:
        base = RISK_PERCENT

        if len(self.recent_results) >= 5:
            recent_wins = sum(1 for r in self.recent_results[-5:] if r)
            if recent_wins >= 4:
                base = min(MAX_RISK_PERCENT, base + 0.06)
            elif recent_wins <= 1:
                base = max(MIN_RISK_PERCENT, base - 0.06)

        if current_drawdown > 0.12:
            base = max(MIN_RISK_PERCENT, base * 0.7)
        elif current_drawdown > 0.08:
            base = max(MIN_RISK_PERCENT, base * 0.85)

        return round(base * 100, 1)
