def t(x):
    s=0
    for i in range(len(x.m)):
        s+=x.m[i][i]
    return s
def sort_trace(l):
    return sorted(l,key=t)