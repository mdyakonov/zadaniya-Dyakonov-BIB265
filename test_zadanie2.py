from zadanie1 import Matrix
from zadanie2 import sort_trace,t
def test_1():
    a=Matrix([[1,2],[3,4]])
    assert t(a)==5
def test_2():
    a=Matrix([[1,2,3],[4,5,6],[7,8,9]])
    assert t(a)==15
def test_3():
    a=Matrix([[5,0],[0,5]])
    b=Matrix([[1,0],[0,1]])
    c=Matrix([[3,0],[0,3]])
    assert sort_trace([a,b,c])==[b,c,a]
def test_4():
    a=Matrix([[1,0],[0,1]])
    b=Matrix([[-5,0],[0,-5]])
    assert sort_trace([a,b])==[b,a]
def test_5():
    assert sort_trace([])==[]