from fastapi import FastAPI , HTTPException
from pydantic import BaseModel 
import uvicorn
from shape_manager import ShapeManager
import json


app = FastAPI()
shape_mng = ShapeManager()


@app.get("/shapes")
def get_all_shapes():
    js_dict = shape_mng.get_all_shapes()
    return js_dict

@app.post("/shapes", status_code = 201)
def create_new_shape(params_dict:dict):
    try:
       if params_dict.get("shape_name") == "circle":
                shape_mng.create_shape(params_dict["shape_name"],params_dict["radius"])
              
       elif params_dict.get("shape_name") == "rectangle":
                shape_mng.create_shape(params_dict["shape_name"],params_dict["lenght"],params_dict["width"])
                
       elif params_dict.get("shape_name") == "square":
                shape_mng.create_shape(params_dict["shape_name"],params_dict["side"])
            
    except Exception as e:
        raise HTTPException(status_code= 400, detail = f"Error {e}")
    
@app.get("/shapes/count")
def get_shapes_count():
      return {"shape_count":len(shape_mng.shapes)}


@app.get("/shapes/total_area")
def get_total_area():
    total_area = 0
    for shape in shape_mng.shapes:
            total_area += shape.get_area()
    return {"total-area":total_area}


@app.get("/shapes/{shape_id}",)
def get_shape_byid(shape_id:int):
    shapes_dict = shape_mng.convert_shapes_to_dict()
    for shape in shapes_dict:
          if shape["id"] == shape_id:
                return shape

@app.get("/shapes/type/{shape_type}")
def get_shapes_by_type(shape_type:str):
    filterd_shapes = []
    for shape in shape_mng.shapes:
          if shape.shape_type == shape_type:
                shape_dict = shape.__dict__.copy()
                filterd_shapes.append(shape_dict)

    return filterd_shapes
                  
@app.delete("/shapes/{shape_id}")
def delete_shape(shape_id:int):
      for shape in shape_mng.shapes:
            if shape.id == shape_id:
                    shape_mng.shapes.remove(shape)
                    shape_mng.save_to_json()
                    break
                    

      
@app.put("/shapes/{shape_id}")
def update_shape(shape_id:int,new_data:dict):
        for shape in shape_mng.shapes:
            if shape.id == shape_id:
                if shape.shape_type == "circle":
                    shape.radius = new_data.get("radius",shape.radius)
                elif shape.shape_type == "square":
                        shape.side = new_data.get("side",shape.side)
                elif shape.shape_type == "rectangle":
                        shape.lenght = new_data.get("lenght",shape.lenght)
                        shape.width = new_data.get("width",shape.width)
        shape_mng.save_to_json()
            
      
                
if __name__ == "__main__":
    uvicorn.run(app)
        