from config import MIN_EDGE, MIN_PROB

def build_best_bets(matches, model, filters):

    best_bets = []

    for m in matches:

        xg_h, xg_a = model.compute_xg(m)
        xg_total = xg_h + xg_a

        prob_h, prob_d, prob_a = model.win_prob(xg_h, xg_a)
        prob_over = model.over_prob(xg_total, m["Line_OU"])
        prob_btts = model.btts_prob(xg_h, xg_a)

        edge_h = model.edge(prob_h, m["Odds_H"])
        edge_a = model.edge(prob_a, m["Odds_A"])
        edge_o = model.edge(prob_over, m["Odds_Over"])
        edge_btts = model.edge(prob_btts, 1.90)  # default odds

        if filters.is_trap(m, xg_total, prob_h):
            continue

        #base markets    
        options = [
            ("HOME", prob_h, edge_h),
            ("AWAY", prob_a, edge_a),
            ("OVER", prob_over, edge_o),
]

        # ✅ BTTS
        prob_btts = model.btts_prob(xg_h, xg_a)
        edge_btts = model.edge(prob_btts, 1.85)
        options.append(("BTTS", prob_btts, edge_btts))

        # ✅ HANDICAP
        prob_handicap = model.handicap_prob(xg_h, xg_a, -1)
        edge_handicap = model.edge(prob_handicap, 2.00)
        options.append(("HOME -1", prob_handicap, edge_handicap))

        combo_prob = prob_h * prob_btts
        combo_edge = model.edge(combo_prob, 2.50)  # typical combo odds

        options.append(("HOME+BTTS", combo_prob, combo_edge))
        best = max(options, key=lambda x: x[1]*0.7 + x[2]*0.3)

        if filters.is_bad_pick(best[1], best[2]):
            continue

        best_bets.append({
            "Match": m["Match"],
            "Pick": best[0],
            "Prob": best[1],
            "Edge": best[2],

            "Odds": {
                "HOME": m["Odds_H"],
                "AWAY": m["Odds_A"],
                "OVER": m["Odds_Over"]
    }.get(best[0], 1.90)
})

    return sorted(best_bets, key=lambda x: (x["Edge"], x["Prob"]), reverse=True)