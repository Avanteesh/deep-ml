def fair_price(payouts, chances):
    # payouts: what each outcome pays, e.g. [100, 0]
    # chances: how likely each outcome is, e.g. [0.1, 0.9] (they add up to 1)
    # return what is fair to pay to play once
    if len(chances) == 1:
        return payouts[0]
    result = 0
    for pay, prob in zip(payouts, chances):
        if prob == 1:
            result += pay
        elif prob == 0:
            result += 0
        else:
            result += pay*prob
    return result
