from zadanie1 import Matrix
class Vector(Matrix):
    def __init__(self,v):
        super().__init__([v])
