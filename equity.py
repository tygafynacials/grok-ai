class Equity:
    """
    Advanced equity tracker with drawdown and winrate.
    """

    def __init__(self, starting_balance: float):
        self.balance = starting_balance
        self.starting = starting_balance
        self.peak = starting_balance
        self.trades = 0
        self.wins = 0
        self.losses = 0
        self.max_drawdown = 0.0

    @property
    def winrate(self):
        if self.trades == 0:
            return 0.0
        return self.wins / self.trades

    @property
    def drawdown(self):
        if self.peak == 0:
            return 0.0
        return (self.peak - self.balance) / self.peak

    def update(self, pnl_percent: float):
        change = self.balance * (pnl_percent / 100)
        self.balance += change
        self.trades += 1

        if pnl_percent > 0:
            self.wins += 1
        else:
            self.losses += 1

        if self.balance > self.peak:
            self.peak = self.balance

        current_dd = self.drawdown
        if current_dd > self.max_drawdown:
            self.max_drawdown = current_dd

        print(
            f"EQUITY → ${self.balance:.2f} | "
            f"Trades: {self.trades} | "
            f"W/L: {self.wins}/{self.losses} | "
            f"WR: {self.winrate*100:.0f}% | "
            f"DD: {current_dd*100:.1f}%"
        )
