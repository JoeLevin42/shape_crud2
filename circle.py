

from shape import Shape


class Circle(Shape):
    def __init__(self,radius):
        super().__init__("circle")
        self.radius = radius


    def get_area(self):
        return (self.radius**2) * 3.14159

    def get_perimeter(self):
        return (self.radius)*2* 3.14159
    
    def update_data(self,radius):
        self.raduis = radius

    def to_dict(self):
        return self.__dict__.copy()

        