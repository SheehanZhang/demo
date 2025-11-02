from archicad import ACConnection
import sys

try:
    # connect to archicad
    conn = ACConnection.connect()
    assert conn

    acc = conn.commands
    act = conn.types
    acu = conn.utilities

    # parameter for wall element
    wall_parameters = {
        'position': {
            'begX': 10.0,  
            'begY': 10.0,  
            'endX': 15.0,  
            'endY': 10.0   
        }
    }

    # call namespace and name to execute addon
    response = acc.ExecuteAddOnCommand(
        act.AddOnCommandId('AddOnCommandTest', 'CreateWallCommand'),
        wall_parameters
    )
    
    
    guid = response['guid']
    element_id = act.ElementId(guid)
    element_to_get = [element_id] # need a list

    
    wall_guid = guid
    
    wall_name = "Unknown" 
    try:
        element_id_prop = acu.GetBuiltInPropertyId('General_ElementID')
        id_value_result = acc.GetPropertyValuesOfElements(element_to_get, [element_id_prop])
        
        if id_value_result and hasattr(id_value_result[0], 'propertyValues'):
            prop_value_wrapper = id_value_result[0].propertyValues[0]
            if hasattr(prop_value_wrapper, 'propertyValue') and prop_value_wrapper.propertyValue.status == 'normal':
                wall_name = prop_value_wrapper.propertyValue.value
            else:
                wall_name = f"[{prop_value_wrapper.propertyValue.status}]"
        else:
            wall_name = "[error]"
    except Exception as e:
        wall_name = f"[error: {e}]"

    wall_type = "Unknown"
    wall_height = "Unknown"

    try:
        # all property ID
        all_prop_ids_result = acc.GetAllPropertyIdsOfElements(element_to_get)
        property_ids_of_wall = all_prop_ids_result[0].propertyIdsOfElement.propertyIds

        # for loop ID
        for prop_id in property_ids_of_wall:
            
            
            detail_result = acc.GetDetailsOfProperties([prop_id])
            
            if detail_result and hasattr(detail_result[0], 'propertyDefinition'):
                prop_def = detail_result[0].propertyDefinition
                prop_name = prop_def.name
                prop_type = prop_def.type

                # need height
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
    
    except Exception as e:
        print(f"error: {e}", file=sys.stderr)


    # --- 打印所有请求的信息 ---
    print(f"\n--- newly created wall info ---")
    print(f"  GUID: {wall_guid}")
    print(f"  Name (ID): {wall_name}")
    print(f"  Type: {wall_type}")
    print(f"  Height: {wall_height}")


except Exception as e:
    print(f"\nerror: {e}", file=sys.stderr)
    if "Failed to connect" in str(e):
        print("please make sure Archicad and the addon is running", file=sys.stderr)

