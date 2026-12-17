from models import Map


def validate_zones(map: Map) -> None:
    i: int = 0
    while (i < len(map.zone_list) - 1):
        j: int = i + 1
        while (j < len(map.zone_list)):
            if (map.zone_list[i].name == map.zone_list[j].name):
                raise Exception("There's more than one zone with the same name") # zone_validation_error
            elif ((map.zone_list[i].x == map.zone_list[j].x)
                  and (map.zone_list[i].y == map.zone_list[j].y)):
                raise Exception("There's more than one zone with the same coordinates") # zone_validation_error
            j += 1
        i += 1


def validate_conns(map: Map) -> None:
    i: int = 0
    while (i < len(map.conn_list) - 1):
        j: int = i + 1
        while (j < len(map.conn_list)):
            if (map.conn_list[i].path == map.conn_list[j].path):
                raise Exception("There's more than one connection with the same path") # conn_validation_error
            j += 1
        i += 1

    zone_name_list: list[str] = []
    for z in map.zone_list:
        zone_name_list.append(z.name)
    for k in map.conn_list:
        if ((k.path[0] not in zone_name_list)
                or k.path[1] not in zone_name_list):
            raise Exception("Trying to create a connection to a nonexistent zone") # conn_validation_error


def validate_map(map: Map) -> None:
    validate_zones(map)
    validate_conns(map)
