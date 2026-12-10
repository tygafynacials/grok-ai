# ======================
# CONFIG - POWER MODE
# ======================

STARTING_BALANCE = 141.30

# Risk Management
RISK_PERCENT = 0.22              # Base risk per trade (22%)
MAX_RISK_PERCENT = 0.30          # Max risk when winrate is high
MIN_RISK_PERCENT = 0.12          # Min risk when drawdown is high
MAX_OPEN_TRADES = 3

# Filters
MIN_LP_LOCKED = 0.85             # 85% LP locked required
MIN_VOLUME_SPIKE = 3.5           # 3.5x volume spike minimum
MAX_TOP10_HOLDERS = 0.45         # Max 45% held by top 10
REQUIRE_MINT_REVOKED = True
REQUIRE_FREEZE_REVOKED = True

# Execution
MAX_SLIPPAGE = 0.018             # 1.8%
TAKE_PROFIT_1 = 0.25             # +25%
TAKE_PROFIT_2 = 0.50             # +50%
TRAILING_STOP = 0.12             # 12% trailing

# Simulation
SIMULATION_MODE = True
SCAN_INTERVAL = 4                # seconds
