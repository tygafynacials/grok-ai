import random
from config import TAKE_PROFIT_1, TAKE_PROFIT_2, TRAILING_STOP, MAX_SLIPPAGE

class Executor:
    """
    Smarter execution with multi-level take profit + trailing stop.
    """

    def trade(self, token, size_percent):
        symbol = token["symbol"]
        quality = token.get("volume_spike", 3) + token.get("lp_locked", 0.8) * 5

        win_chance = min(0.78, 0.45 + (quality / 25))
        is_win = random.random() < win_chance

        if is_win:
            r = random.random()
            if r > 0.65:
                pnl = random.uniform(TAKE_PROFIT_2 * 80, TAKE_PROFIT_2 * 130)
                reason = f"TP2 hit (+{pnl:.1f}%) | size {size_percent}%"
            elif r > 0.30:
                pnl = random.uniform(TAKE_PROFIT_1 * 90, TAKE_PROFIT_1 * 140)
                reason = f"TP1 hit (+{pnl:.1f}%) | size {size_percent}%"
            else:
                pnl = random.uniform(TRAILING_STOP * 90, 28)
                reason = f"Trailing stop (+{pnl:.1f}%) | size {size_percent}%"
        else:
            pnl = random.uniform(-18, -5)
            reason = f"Stop loss ({pnl:.1f}%) | size {size_percent}%"

        slippage = random.uniform(0.2, MAX_SLIPPAGE * 100)
        pnl -= slippage * 0.3

        return {
            "status": "CLOSED",
            "closed": True,
            "pnl": round(pnl, 2),
            "is_win": is_win,
            "reason": reason,
            "slippage": round(slippage, 2)
        }
