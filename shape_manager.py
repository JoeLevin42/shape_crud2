
import os
import json
from shape import Shape
from circle import Circle
from square import Square
from rectangle import Rectangle
from logger_config import log_costume_file_logger

logger = log_costume_file_logger()

class ShapeManager:
    """
    This class is manging all the changes of the shapes CRUD - create read update delete
    everything goes throught here
    """
    def __init__(self):
        """
        All the attribues here is loaded first every time the program starts 
        """
        self.shapes = []
        self.shape_archive = {"circle":Circle,"square":Square,"rectangle":Rectangle}
        self.load_from_json()

    def create_shape(self, shape_name , *params):
        """Create shape

        This method is creating new shape , checking if the shape have class to for create instance of
        this calss , the calsses is saved in shape_archive the user enters the shape name and first
        there is a check if shapes exist if yes its creating the instance from this class taking the params
        that can be one or more 

        Args:
            shape_name (str): the shape name 
            *params (int or float) : the parm for the shape can be one or more

        Raises:
            ValueError : If the user enterd non exist type
        """
        target_class = self.shape_archive.get(shape_name)

        if target_class is None:
            logger.error(f"Failed to create shape. Unknown type requested: '{shape_name}'")
            raise ValueError("There isnt kind of type")
        
        #this is addint the object to the list of the shapes
        new_obj = target_class(*params)
        self.shapes.append(new_obj)

        #This is saving the living object to json as dict
        self.save_to_json()
        logger.info(f"Successfully created a new '{shape_name}' with ID {new_obj.id}")

    def get_all_shapes(self):
        """Returns the shape list 

        This method is taking all the shapes from the shape list that loads from th json file
        and reutnrs the shapes converting them to dicts and adding the methods of get area and 
        perimeter

        Returns:
            expanded_shapes_list (list of dict) : list of all the shapes dicts + the calculation of area and perimeter
       """
        expanded_shapes_list = []

        # 2. Loop through the living objects
        for shape in self.shapes:
            # 3. Get the base dictionary (id, shape_type, radius/width,)
            shape_data = shape.to_dict()

            # 4. Calculate  and add the area and perimeter
            shape_data["area"] = shape.get_area()
            shape_data["perimeter"] = shape.get_perimeter()

            # 5. Append the finished dictionary to our list
            expanded_shapes_list.append(shape_data)

        # 6. Return the full list to the user
        return expanded_shapes_list

    def update_shape(self, shape_id, *new_data):

            for shape in self.shapes:
                if shape.id == shape_id:

                    shape.update_data(*new_data)

                    self.save_to_json()
                    logger.info(f"Shape ID {shape_id} updated successfully!")
                    print(f"Shape ID {shape_id} updated successfully!")
                    return
            
            print("Shape not found.")
            logger.warning(f"Update failed: Shape ID {shape_id} not found.")

    def delete_shape(self, shape_id):
        """Deletes shape by id

        This method is searching the shape dict by the id and then removing him and saving to json

        Args:
            shape_id (int or str) : the id of the shape dict or object        
        """
        for shape in self.shapes:
            if shape.id == shape_id:
            
                self.shapes.remove(shape)
                
                self.save_to_json()
                
                print(f"Shape ID {shape_id} has been successfully deleted!")
                logger.info(f"Shape ID {shape_id} has been successfully deleted!")
                return
        logger.warning(f"Delete failed: Shape ID {shape_id} was not found.")         
        print(f"Error: Shape with ID {shape_id} was not found.")
    
    def save_to_json(self):
        """Saving to json

        This method is taking the list of the objects convering them into dict and saving them
        to json file format
        """
        list_shape_dict = [obj.to_dict() for obj in self.shapes]

        with open("shapes.json","w",encoding="utf-8") as js:
            json.dump(list_shape_dict , js , indent= 4)
        logger.debug(f"Saved {len(self.shapes)} shapes to shapes.json")
        
    def load_from_json(self):
        """Loading from json

        This method is loading the dicts from json setting the right id by the shape 
        and then loading them as dicts and then convering them to objects and adding 
        the objects to the list objects , (self.shapes)
        """
        if not os.path.exists("shapes.json"):
            logger.info("No shapes.json file found. Starting with an empty database.")
            return  

        # 2. Extract the text from the file
        with open("shapes.json", "r", encoding="utf-8") as file:
            content = file.read()
            # If the file exists but is completely empty, exit silently
            if not content: 
                return
            
            # Convert the JSON string back into a list of dictionaries
            list_shape_dict = json.loads(content)

            highest_id = 0 # We use this to track the ID numbers

            # 3. Reconstruct each object
            for item in list_shape_dict:
                
                # Pop out the base variables so they don't get passed into **kwargs
                # Note: Adjust the string key if you used "type" instead of "shape_type"
                shape_type = item.pop("shape_type", None) 
                shape_id = item.pop("id", None)

                # Look up the correct class from your brilliant archive!
                target_class = self.shape_archive.get(shape_type)
                
                if target_class is None:
                    print(f"Warning: Unknown shape type '{shape_type}' found in JSON. Skipping.")
                    continue

                # Instantiat the object using the remaining dictionary keys
                # The **item automatically unpacks the radius, width, height, etc.
                new_shape = target_class(**item)
                
                # Restore the original identity
                new_shape.id = shape_id
                
                # Append it to the living memory list
                self.shapes.append(new_shape)

                # Keep track of the highest ID we encounter 
                if shape_id > highest_id:
                    highest_id = shape_id

            if highest_id >= Shape.counter:
                Shape.counter = highest_id + 1
            logger.info(f"Successfully loaded {len(self.shapes)} shapes from memory.")