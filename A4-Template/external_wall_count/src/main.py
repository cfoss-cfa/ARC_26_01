from ifcopenshell.util.element import get_pset

def analyse(model):
    walls = model.by_type("IfcWall")
    count = 0

    for wall in walls:
        if get_pset(wall, "Pset_WallCommon", "IsExternal") == True:
            count += 1

    return {"external_wall_count": count}
