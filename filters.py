import numpy as np

def is_trap(match, xg_total, prob_home):

    if np.std(match["Home_Last5"]) > 2:
        return True

    if xg_total < 2 and match["Line_OU"] >= 2.5:
        return True

    if match["Odds_H"] < 1.40 and prob_home < 0.60:
        return True

    return False

def is_bad_pick(prob, edge):
    if edge < 0.02:
        return True
    if prob < 0.55:
        return True
    if edge > 0.12 and prob < 0.60:
        return True
    return False