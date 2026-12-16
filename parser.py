from io import TextIOWrapper
from models import *

def parse_hub(data: list[str]) -> Zone:
    new_hub: Zone
    has_color: bool = False
    has_max: bool = False
    has_type: bool = False

    i: int = 4
    if len(data) < 4:
        raise Exception("Missing parameters in hub")
    if ("-" in data[1]):
        raise Exception("There can't be '-' characters in the hub's name")
    new_hub = Zone(name=data[1], x=int(data[2]), y=int(data[3]))
    if len(data) > 4:
        if (not data[4].startswith("[")):
            raise Exception("Metadata must be enclosed by brackets '[...]'")
        if (not data[len(data)-1].endswith("]")):
            raise Exception("Metadata must be enclosed by brackets '[...]'")
        while (i < len(data)):
            parameter: str = data[i].strip("[")
            parameter = parameter.strip("]")
            split_data: list[str] = parameter.split("=")
            if len(split_data) != 2:
                raise Exception("Unknown format for zone metadata") 
            match split_data[0]:
                case "color":
                    if (has_color):
                        raise Exception("Key 'color' is duplicated")
                    new_hub.color = Color.translate_to_ansi(split_data[1])
                    has_color = True
                case "max_drones":
                    if (has_max):
                        raise Exception("Key 'max_drones' is duplicated")
                    new_hub.max_drones = int(split_data[1])
                    has_max = True
                case "zone":
                    if (has_type):
                        raise Exception("Key 'zone' is duplicated")
                    if split_data[1] not in ZoneType:
                        raise Exception("Unknown zone type")
                    if split_data[1] == "priority":
                        new_hub.priority = 2
                    elif split_data[1] == "blocked":
                        new_hub.priority = 0
                    new_hub.zone_type = ZoneType(split_data[1])
                    has_type = True
                case _:
                    raise Exception(f"{split_data[0]} is not an availabe parameter")
            i += 1
    return (new_hub)


def parse_conn(data: list[str]) -> Connection:
    if len(data) < 2:
        raise Exception("Missing parameters on new connection")
    if len(data) > 3:
        raise Exception("Extra parameters on new connection")
    new_path: list[str] = data[1].split("-")
    if len(new_path) != 2:
        raise Exception("Unknown format for connection path")
    new_conn: Connection = Connection(path=(new_path[0], new_path[1]))
    if (len(data) == 3):
        if (not data[2].startswith("[") or not data[2].endswith("]")):
            raise Exception("Metadata must be enclosed by brackets '[...]'")
        else:
            parameter: str = data[2].strip('[')
            parameter = parameter.strip(']')
            split_data = parameter.split("=")
            if len(split_data) != 2:
                raise Exception("Unknown format for connection metadata")
            if (split_data[0] != "max_link_capacity"):
                raise Exception(f"{split_data[0]} is not an available parameter")
            new_conn.max_link_capacity = int(split_data[1])
    return (new_conn)

def	parse_doc(doc: str) -> Map:
    map_data: Map = Map()
    reader: TextIOWrapper = open(doc, "r")
    doc_str = reader.read()
    reader.close()
    doc_lines: list[str] = doc_str.split("\n")
    nb_drones: int = -1
    for i in doc_lines:
        if i.startswith("#"):
            continue
        line_data: list[str] = i.split(" ")
        match line_data[0]:
            case "nb_drones:":
                if len(line_data) > 2:
                    raise Exception("Extra parameters on nb_drones (Required format: nb_drones: <number of drones>)")
                if int(line_data[1]) <= 0:
                    raise Exception("nb_drones can't be 0 or negative")
                nb_drones = int(line_data[1])
            case "hub:":
                map_data.zone_list.append(parse_hub(line_data))
            case "connection:":
                map_data.conn_list.append(parse_conn(line_data))
            case "start_hub:":
                map_data.start_hub = parse_hub(line_data)
                map_data.zone_list.append(map_data.start_hub)
            case "end_hub:":
                map_data.goal_hub = parse_hub(line_data)
                map_data.zone_list.append(map_data.goal_hub)

            case _:
                raise Exception(f"Unknown instruction on line {doc_lines.index(i)}: {i}")
    if (nb_drones <= 0 or not map_data.start_hub or not map_data.goal_hub
        or len(map_data.zone_list) <= 0 or len(map_data.conn_list) <= 0):
        raise Exception("Missing parameters in introduced map file")
    for j in range(nb_drones):
        map_data.drone_list.append(Drone(j+1, map_data.start_hub))
    return map_data

