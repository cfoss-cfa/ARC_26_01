from ifcopenshell.util.element import get_pset

def analyse(model):
    walls = model.by_type("IfcWall")
    external_walls = []

    for wall in walls:
        if get_pset(wall, "Pset_WallCommon", "IsExternal") == True:
            external_walls.append(wall)

    return {"external_wall_count": len(external_walls)}
