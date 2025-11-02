from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import uuid

from archicad import ACConnection


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class WallPositionRequest(BaseModel):
    begX: float
    begY: float
    endX: float
    endY: float

class TextRequest(BaseModel):
    text: str


@app.post("/demo")
def demo_endpoint(request: TextRequest):
    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    return {
        "message": f"You sent:{request.text}",
        "time": current_time
    }


@app.post("/create-wall")
def create_wall(request: WallPositionRequest):
    conn = ACConnection.connect()
    if not conn:
        return {
            "isCreateSuccess": "failure",
            "error": "cannot connect to ArchiCAD."
        }

    acc = conn.commands
    act = conn.types
    acu = conn.utilities

    wall_parameters = {
        'position':{
            'begX' : request.begX,
            'begY' : request.begY,
            'endX' : request.endX,
            'endY' : request.endY
        }
    }

    created_wall_response = acc.ExecuteAddOnCommand(act.AddOnCommandId('AddOnCommandTest', 'CreateWallCommand'), wall_parameters)

    if created_wall_response and len(created_wall_response) == 1 and 'guid' in created_wall_response:
        
        
        guid = created_wall_response['guid']
        element_id = act.ElementId(guid)
        element_to_get = [element_id]

        wall_guid = guid

        wall_name = "Unknown"
        element_id_prop = acu.GetBuiltInPropertyId('General_ElementID')
        id_value_result = acc.GetPropertyValuesOfElements(element_to_get, [element_id_prop])
        
        if id_value_result and hasattr(id_value_result[0], 'propertyValues'):
            prop_value_wrapper = id_value_result[0].propertyValues[0]
            if hasattr(prop_value_wrapper, 'propertyValue') and prop_value_wrapper.propertyValue.status == 'normal':
                wall_name = prop_value_wrapper.propertyValue.value
            else:
                wall_name = f"[{prop_value_wrapper.propertyValue.status}]"
        else:
            wall_name = "[something wrong]"

        wall_type = "Unknown"
        wall_height = "Unknown"

        all_prop_ids_result = acc.GetAllPropertyIdsOfElements(element_to_get)
        property_ids_of_wall = all_prop_ids_result[0].propertyIdsOfElement.propertyIds

        for prop_id in property_ids_of_wall:
            detail_result = acc.GetDetailsOfProperties([prop_id])
            
            if detail_result and hasattr(detail_result[0], 'propertyDefinition'):
                prop_def = detail_result[0].propertyDefinition
                prop_name = prop_def.name

                if "Height" in prop_name and "Wall" in prop_name:
                    value_result = acc.GetPropertyValuesOfElements(element_to_get, [prop_id])
                    if value_result and hasattr(value_result[0], 'propertyValues'):
                        val_wrapper = value_result[0].propertyValues[0]
                        if hasattr(val_wrapper, 'propertyValue') and val_wrapper.propertyValue.status == 'normal':
                            wall_height = val_wrapper.propertyValue.value
                
                if prop_name == "Element Type" or prop_name == "Element Classification":
                    value_result = acc.GetPropertyValuesOfElements(element_to_get, [prop_id])
                    if value_result and hasattr(value_result[0], 'propertyValues'):
                        val_wrapper = value_result[0].propertyValues[0]
                        if hasattr(val_wrapper, 'propertyValue') and val_wrapper.propertyValue.status == 'normal':
                            wall_type = val_wrapper.propertyValue.value
        
        return {
            "isCreateSuccess" : "success",
            "wall": {
                "guid": wall_guid,
                "name": wall_name,
                "type": wall_type,
                "height": wall_height
            }
        }
    
    else:
        return {
            "isCreateSuccess": "failure",
            "error": "failed to create wall, or GUID from addon",
            "response": created_wall_response
        }
    