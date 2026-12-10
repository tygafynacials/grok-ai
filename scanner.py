import random
from config import MIN_VOLUME_SPIKE

class Scanner:
    """
    Finds new pairs + volume spikes.
    More aggressive scanning with quality scoring.
    """

    def __init__(self):
        self.seen = set()

    def get_new_pairs(self):
        pool = [
            {"symbol": "BIZZY",  "volume_spike": 2.9, "lp_locked": 0.84, "top10": 0.61, "mint_revoked": False, "freeze_revoked": True},
            {"symbol": "DERPY",  "volume_spike": 4.8, "lp_locked": 0.97, "top10": 0.38, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "FLINX",  "volume_spike": 6.1, "lp_locked": 0.93, "top10": 0.29, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "WHIMZ",  "volume_spike": 3.7, "lp_locked": 0.89, "top10": 0.41, "mint_revoked": True,  "freeze_revoked": False},
            {"symbol": "DIBBS",  "volume_spike": 7.4, "lp_locked": 0.96, "top10": 0.22, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "ZAPPY",  "volume_spike": 5.2, "lp_locked": 0.91, "top10": 0.33, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "TUMMO",  "volume_spike": 4.3, "lp_locked": 0.88, "top10": 0.47, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "CHUFF",  "volume_spike": 8.1, "lp_locked": 0.95, "top10": 0.19, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "PUDDO",  "volume_spike": 3.1, "lp_locked": 0.82, "top10": 0.55, "mint_revoked": False, "freeze_revoked": True},
            {"symbol": "VEXXY",  "volume_spike": 5.9, "lp_locked": 0.94, "top10": 0.27, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "ZORBO",  "volume_spike": 6.7, "lp_locked": 0.98, "top10": 0.18, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "WOBBR",  "volume_spike": 4.0, "lp_locked": 0.90, "top10": 0.36, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "GROVO",  "volume_spike": 9.2, "lp_locked": 0.99, "top10": 0.15, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "CLODZ",  "volume_spike": 5.5, "lp_locked": 0.92, "top10": 0.31, "mint_revoked": True,  "freeze_revoked": True},
            {"symbol": "MOPSY",  "volume_spike": 7.8, "lp_locked": 0.96, "top10": 0.21, "mint_revoked": True,  "freeze_revoked": True},
        ]

        high_quality = [t for t in pool if t["volume_spike"] >= MIN_VOLUME_SPIKE and t["lp_locked"] >= 0.90]
        normal = [t for t in pool if t not in high_quality]

        selected = []
        if high_quality and random.random() > 0.3:
            selected.append(random.choice(high_quality))
        if normal and random.random() > 0.5:
            selected.append(random.choice(normal))

        selected = [t for t in selected if t["symbol"] not in self.seen]
        for t in selected:
            self.seen.add(t["symbol"])

        return selected
