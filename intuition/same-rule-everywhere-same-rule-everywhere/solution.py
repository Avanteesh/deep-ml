def blur(row):
    # row: pixel brightnesses, left to right
    # return one value per pixel that has both neighbours
    # (len(row) - 2 of them)
    new_lis = []
    for k in range(1,len(row)-1):
        window = row[k-1:k+2]
        new_lis.append(sum(window)/3)
    return new_lis

