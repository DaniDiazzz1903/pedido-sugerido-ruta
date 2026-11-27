def p(l, d):
    t = 0
    for i in l:
        if i[2] > 0:
            t = t + i[1] * i[2]
    if d != None:
        t = t - t * d / 100
    return round(t, 2)
