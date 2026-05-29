

from shape import Shape

class Rectangle(Shape):
    
    def __init__(self,width,lenght):
        super().__init__("rectangle")
        self.lenght = lenght
        self.width = width

    def get_area(self):
        return self.lenght * self.width

    def get_permiter(self):
        return (self.lenght*2) + (self.width*2)
    
    def update_data(self, width, height):
        self.width = width
        self.height = height
    
    def to_dict(self):
        return self.__dict__.copy()
