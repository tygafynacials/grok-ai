from agents.scanner import Scanner
from agents.rug_check import RugCheck
from agents.sizer import Sizer
from agents.executor import Executor
from agents.logger import Logger
from agents.equity import Equity
from config import STARTING_BALANCE, SCAN_INTERVAL, MAX_OPEN_TRADES
import time

class GrokBotBrain:
    def __init__(self):
        self.scanner = Scanner()
        self.rug_check = RugCheck()
        self.sizer = Sizer()
        self.executor = Executor()
        self.logger = Logger()
        self.equity = Equity(starting_balance=STARTING_BALANCE)
        self.open_trades = 0

        print("\n" + "="*55)
        print("  GROK BOT BRAIN  |  POWER MODE")
        print("="*55)
        print(f"  Starting Balance : ${STARTING_BALANCE}")
        print(f"  Max Open Trades  : {MAX_OPEN_TRADES}")
        print("="*55 + "\n")

    def run(self):
        while True:
            candidates = self.scanner.get_new_pairs()

            for token in candidates:
                if self.open_trades >= MAX_OPEN_TRADES:
                    self.logger.log(token["symbol"], "SYSTEM", "SKIP", "Max open trades reached")
                    continue

                # 1. Rug Check
                status, reason = self.rug_check.check(token)
                self.logger.log(token["symbol"], "RUG CHECK", status, reason)

                if status != "PASS":
                    continue

                # 2. Dynamic Sizing
                size = self.sizer.calculate(
                    self.equity.balance,
                    current_drawdown=self.equity.drawdown
                )
                self.logger.log(token["symbol"], "SIZER", "OK", f"{size}% equity | DD {self.equity.drawdown*100:.1f}%")

                # 3. Execute
                self.open_trades += 1
                result = self.executor.trade(token, size)
                self.logger.log(token["symbol"], "EXECUTOR", result["status"], result["reason"])

                # 4. Update Equity + Sizer memory
                if result.get("closed"):
                    self.equity.update(result["pnl"])
                    self.sizer.add_result(result["is_win"])
                    self.open_trades = max(0, self.open_trades - 1)

            time.sleep(SCAN_INTERVAL)


if __name__ == "__main__":
    bot = GrokBotBrain()
    bot.run()
