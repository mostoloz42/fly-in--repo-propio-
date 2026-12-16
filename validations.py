from models import *


def validate_zones(map: Map) -> None:
    i: int = 0
    while (i < len(map.zone_list)):
        j: int = i
        while (j < len(map.zone_list)):
            if (map.zone_list[i].name == map.zone_list[j].name):
                raise Exception("There's more than one zone with the same name")
            elif ((map.zone_list[i].x == map.zone_list[j].x) 
                  and (map.zone_list[i].y == map.zone_list[j].y)):
                raise Exception("There's more than one zone with the same coordinates")
            j += 1
        i += 1


def validate_map(map: Map) -> None:
    validate_zones(map)