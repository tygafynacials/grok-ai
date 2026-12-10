from datetime import datetime
import os

class Logger:
    """
    Detailed logger with color-coded status.
    """

    def __init__(self):
        self.log_file = "logs/night.log"
        os.makedirs("logs", exist_ok=True)

        with open(self.log_file, "w") as f:
            f.write(f"=== Grok Bot Brain Log Started {datetime.now()} ===\n")

    def log(self, symbol, agent, status, reason):
        timestamp = datetime.now().strftime("%H:%M:%S")
        line = f"{timestamp} | {agent:11} | {symbol:8} | {status:8} | {reason}"

        if status == "PASS" or (status == "CLOSED" and "+" in reason):
            color = "\033[92m"   # green
        elif status in ["BLOCK", "FILTERED"]:
            color = "\033[91m"   # red
        else:
            color = "\033[93m"   # yellow

        print(f"{color}{line}\033[0m")

        with open(self.log_file, "a") as f:
            f.write(line + "\n")
