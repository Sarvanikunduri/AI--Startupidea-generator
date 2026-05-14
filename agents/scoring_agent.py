from data.trend_data import TREND_DATABASE

def scoring_agent(ideas, budget):
    scored = []

    for idea in ideas:
        score = 0
        for keyword in TREND_DATABASE:
            if keyword.lower() in idea.lower():
                score += TREND_DATABASE[keyword]
        # Budget scoring
        if budget < 50000:
            score += 3
        elif budget < 200000:
            score += 5
        else:
            score += 7
        scored.append((idea, score))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored
