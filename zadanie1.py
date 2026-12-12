class Matrix:
    def __init__(self,m):
        self.m=m
    def __add__(self,o):
        resultat=[]
        for i in range(len(self.m)):
            r=[]
            for j in range(len(self.m[0])):
                r.append(self.m[i][j]+ o.m[i][j])
            resultat.append(r)
        return Matrix(resultat)
    def __mul__(self,o):
        resultat=[]
        for i in range(len(self.m)):
            r=[]
            for j in range(len(o.m[0])):
                s=0
                for k in range(len(o.m)):
                    s+=self.m[i][k]* o.m[k][j]
                r.append(s)
            resultat.append(r)
        return Matrix(resultat)
   