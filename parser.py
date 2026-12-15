from io import TextIOWrapper
from models import *

def parse_hub(data: list[str]) -> Zone:
    new_hub: Zone

    i: int = 4
    if ("-" in data[1]):
        raise Exception("There can't be '-' characters in the hub's name")
    if len(data < 4):
        raise Exception("Missing parameters in hub")
    new_hub = Zone(name=data[1], x=int(data[2]), y=int(data[3]))
    if (data[4] and not data[4].startswith("[")):
        raise Exception("Metadata must be enclosed by brackets '[...]'")
    if (data[4] and not data[len(data)-1].endswith("]")):
        raise Exception("Metadata must be enclosed by brackets '[...]'")
    while (data[i]):
        data[i].strip("[")
        data[i].strip("]")
        data[i].split("=")
        if len(data[i]) != 2:
            raise Exception("Unknown format for zone metadata") 
        match data[i][0]:
            case "color":
                new_hub.color = Color.translate_to_ansi(data[i][1])
            case "max_drones":
                new_hub.max_drones = int(data[i][1])
            case "zone":
                if data[i][1] not in ZoneType:
                    raise Exception("Unknown zone type")
                if data[i][1] == "priority":
                    new_hub.priority = 2
                elif data[i][1] == "blocked":
                    new_hub.priority = 0
                new_hub.zone_type = ZoneType(data[i][1])
            case _:
                raise Exception(f"{data[i][0]} is not an availabe parameter")
        i += 1
    print(new_hub)
    return new_hub


def parse_conn(data: list[str]) -> Connection:
    if len(data) < 2:
        raise Exception("Missing parameters on new connection") 
    new_path: list[str] = data[1].split("-")
    if len(new_path) != 2:
        raise Exception("Unknown format for connection path")
    new_conn: Connection = Connection(path=(new_path[0], new_path[1]))
    if (data[3]):
        if (not data[3].startswith("[") or not data[3].endswith("]")):
            raise Exception("Metadata must be enclosed by brackets '[...]'")
        else:
            data[3].strip('')



def	parse_doc(doc: str) -> Map:
    map_data: Map = Map()
    reader: TextIOWrapper = open(doc, "r")
    doc_str = reader.read()
    reader.close()
    doc_lines: list[str] = doc_str.split("\n")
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
                nb_drones: int = int(line_data[1])
            case "hub:":
                map_data.zone_list.append(parse_hub(line_data))
            case "connection:":
                parse_conn(line_data)
            case "start_hub:":
                map_data.start_hub = parse_hub(line_data)
            case "end_hub:":
                map_data.goal_hub = parse_hub(line_data)
            case _:
                raise Exception(f"Unknown instruction on line {doc_lines.index(i)}: {i}")
    if (not nb_drones or not map_data.start_hub or not map_data.goal_hub
        or len(map_data.zone_list) <= 0 or len(map_data.conn_list) <= 0):
        raise Exception("Missing parameters in introduced map file")

