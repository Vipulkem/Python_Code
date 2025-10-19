class Vector:
    def __init__(self,l):
        self.l = l

    def __len__(self):
        return len(self.l)
    

v1 = Vector([324,32,4,456,345,52634,43,5432,643,15,4326])

print(len(v1))