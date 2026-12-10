# Grok Bot Brain — Power Mode

Multi-agent overnight crypto trading bot (simulation).

## Agents
| Agent | Role |
|-------|------|
| **Scanner** | Finds high-volume new pairs with quality scoring |
| **Rug Check** | 6-layer safety filter |
| **Sizer** | Dynamic risk based on winrate + drawdown |
| **Executor** | TP1 / TP2 / Trailing Stop logic |
| **Logger** | Full decision log with colors |
| **Equity** | Balance, winrate, max drawdown tracker |

## Key Upgrades
- Multi-layer rug protection (LP + volume + holders + mint + freeze)
- Dynamic position sizing (boosts on hot streak, cuts on drawdown)
- Multi-level take profit + trailing stop
- Winrate & drawdown tracking
- Max open trades limit
- Color-coded live logs

## Run
```bash
python bot.py
```

## Important
This is a **simulation only**.  
No real money. No real APIs.  
Use for learning the architecture.
