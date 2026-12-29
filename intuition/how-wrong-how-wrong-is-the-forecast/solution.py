def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    wrong = 0
    for k in range(len(forecast)):
        wrong += abs(forecast[k] - actual[k])**2
    return wrong/len(actual)
