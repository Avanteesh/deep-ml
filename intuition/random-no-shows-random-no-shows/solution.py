def drop(activations, kept, keep_chance):
    res = []
    for activation, kept_i in zip(activations, kept):
        res.append((activation*kept_i)/keep_chance)
    return res
