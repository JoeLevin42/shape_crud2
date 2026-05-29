

from shape import Shape


class Square(Shape):
    
    def __init__(self,side):
        super().__init__("square")
        self.side = side

    def get_area(self):
        return self.side * self.side

    def get_permiter(self):
        return  (4*self.side)
    
    def update_data(self,side):
        self.side = side
    
    def to_dict(self):
        return self.__dict__.copy()
    