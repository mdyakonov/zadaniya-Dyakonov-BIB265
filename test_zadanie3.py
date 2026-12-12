from zadanie1 import Matrix
from zadanie3 import Vector
def test_6():
    a=Vector([1,2,3])
    b=Vector([4,5,6])
    assert(a+b).m==[[5,7,9]]
def test_7():
    a=Vector([1,2,3])
    b=Matrix([[1],[2],[3]])
    assert(a*b).m==[[14]]
def test_8():
    assert isinstance(Vector([1,2]),Matrix)