def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    count = 0
    for items in log:
        if items[0] == 1 and items[1] == 1:
            count += 1
    return count/len(log)
