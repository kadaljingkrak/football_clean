def allocate_bankroll(slips, bankroll):

    weights = {
        "SAFE": 0.5,
        "MEDIUM": 0.3,
        "AGGRESSIVE": 0.2
    }

    allocation = {}

    for name, slip in slips.items():

        if not slip:
            allocation[name] = 0
            continue

        base = bankroll * weights[name]

        avg_edge = sum(b["Edge"] for b in slip) / len(slip)

        stake = base * (1 + avg_edge * 2)

        allocation[name] = min(stake, bankroll * 0.6)

    return allocation