from zadanie1 import Matrix
def test_add():
    a=Matrix([[1,2],[3,4]])
    b=Matrix([[5,6],[7,8]])
    assert(a+b).m==[[6,8],[10,12]]
def test_add_3x3():
    a=Matrix([[1,0,0],[0,1,0],[0,0,1]])
    b=Matrix([[1,1,1],[1,1,1],[1,1,1]])
    assert(a+b).m==[[2,1,1],[1,2,1],[1,1,2]]
def test_mul():
    a=Matrix([[1,2],[3,4]])
    b=Matrix([[5,6],[7,8]])
    assert(a*b).m==[[19,22],[43,50]]
def test_mul_raznye_razmery():
    a=Matrix([[1,2,3]])
    b=Matrix([[1],[2],[3]])
    assert(a*b).m==[[14]]
def test_mul_na_edinichnuyu():
    a=Matrix([[1,2],[3,4]])
    e=Matrix([[1,0],[0,1]])
    assert(a*e).m==[[1,2],[3,4]]