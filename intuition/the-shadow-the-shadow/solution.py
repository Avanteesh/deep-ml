import numpy as np

def shadow(arrow, direction):
    arrow_norm = np.linalg.norm(arrow)
    direction_norm = np.linalg.norm(direction)
    angle = np.dot(arrow, direction)/(arrow_norm*direction_norm)
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    if angle == 0:
        return 0
    return arrow_norm*angle
    
