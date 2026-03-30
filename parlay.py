def build_smart_parlay(bets, size=3):

    # 🔥 TIER 1 (STRONG)
    tier1 = [b for b in bets if b["Edge"] >= 0.08 and b["Prob"] >= 0.62]

    # 🔥 TIER 2 (MEDIUM)
    tier2 = [b for b in bets if b["Edge"] >= 0.05 and b["Prob"] >= 0.58]

    # 🔥 TIER 3 (FILLERS)
    tier3 = [b for b in bets if b["Edge"] >= 0.02 and b["Prob"] >= 0.55]

    # combine
    pool = tier1 + tier2 + tier3

    # sort by value
    pool = sorted(pool, key=lambda x: (x["Edge"], x["Prob"]), reverse=True)

    selected = []
    used_matches = set()
    market_count = {}

    for b in pool:

        # allow max 3 picks per match
        if used_matches.get(b["Match"], 0) >= 3:
            continue

        market = b["Pick"]

        # ❌ avoid stacking risky markets
        if market in ["HOME", "AWAY"] and market_count.get("RESULT", 0) >= 1:
            continue

        # ❌ avoid too many same type
        if market_count.get(market, 0) >= 1:
            continue

        # ✅ prefer safer markets first
        score = b["Edge"] * 0.6 + b["Prob"] * 0.4

        if market in ["OVER", "BTTS"]:
            score += 0.05  # boost safer markets

        b["Score"] = score
        if b.get("Sharp", 0) == 1:
            score += 0.05

        selected.append(b)
        used_matches[b["Match"]] = used_matches.get(b["Match"], 0) + 1
        market_count[market] = market_count.get(market, 0) + 1

        if len(selected) >= size:
            break

    return selected