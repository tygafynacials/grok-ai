from config import (
    MIN_LP_LOCKED,
    MIN_VOLUME_SPIKE,
    MAX_TOP10_HOLDERS,
    REQUIRE_MINT_REVOKED,
    REQUIRE_FREEZE_REVOKED
)

class RugCheck:
    """
    Multi-layer rug filter.
    Only high-quality tokens pass.
    """

    def check(self, token):
        symbol = token["symbol"]
        lp = token.get("lp_locked", 0)
        spike = token.get("volume_spike", 0)
        top10 = token.get("top10", 1.0)
        mint_revoked = token.get("mint_revoked", False)
        freeze_revoked = token.get("freeze_revoked", False)

        if lp < MIN_LP_LOCKED:
            return "BLOCK", f"LP locked only {lp*100:.0f}% (need {MIN_LP_LOCKED*100:.0f}%)"

        if spike < MIN_VOLUME_SPIKE:
            return "FILTERED", f"Volume spike {spike}x too low"

        if top10 > MAX_TOP10_HOLDERS:
            return "BLOCK", f"Top10 holds {top10*100:.0f}% (max {MAX_TOP10_HOLDERS*100:.0f}%)"

        if REQUIRE_MINT_REVOKED and not mint_revoked:
            return "BLOCK", "Mint authority still open"

        if REQUIRE_FREEZE_REVOKED and not freeze_revoked:
            return "BLOCK", "Freeze authority still open"

        bad_list = ["BIZZY", "PUDDO", "SNORB"]
        if symbol in bad_list:
            return "BLOCK", "Known high-risk pattern"

        return "PASS", f"Clean | LP {lp*100:.0f}% | Spike {spike}x | Top10 {top10*100:.0f}%"
