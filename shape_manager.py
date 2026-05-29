

import json
from shape import Shape
from circle import Circle
from square import Square
from rectangle import Rectangle


class ShapeManager:

    def __init__(self):
        self.shapes = []
        self.load_from_json()
        self.shape_archive = {"circle":Circle,"square":Square,"rectangle":Rectangle}

    def create_shape(self, shape_name , *params):
        target_class = self.archive.get(shape_name)

        if target_class is None:
            raise ValueError("There isnt kind of type")
        
        #this is addint the object to the list of the shapes
        new_obj = target_class(*params)
        self.shape.append(new_obj)

        #This is saving the living object to json as dict
        self.save_to_json()
        

    def get_all_shapes(self):
        pass

    def update_shape(self, shape_id, new_data):
        pass

    def delete_shape(self, shape_id):
        pass

    def save_to_json(self):
        list_shape_dict = [obj.__dict__ for obj in self.shapes]

        with open("shapes.json","a",encoding="utf-8") as js:
            json.dump(list_shape_dict , js , indent= 4)

        
        
