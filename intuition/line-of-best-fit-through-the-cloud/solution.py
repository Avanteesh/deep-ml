import numpy as np

def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    # xs_std = np.std(xs)
    # ys_std = np.std(ys)
    # r = np.corrcoef(xs, ys)[0,1]
    # M = r * (ys_std/xs_std)
    return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)
