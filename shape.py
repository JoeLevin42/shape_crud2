"""
Main shape class
"""


class Shape:
        
        counter = 1 
        def __init__(self,shape_type):
                self.id = Shape.counter # uniq id for every shape
                self.shape_type = shape_type
                Shape.counter +=1 # This is increment every instacniation

        def get_area(self):
                pass
        
        def get_perimeter(self):
                pass
        
        def to_dict(self):
                pass
