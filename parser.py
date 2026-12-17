from io import TextIOWrapper
from models import Zone, Drone, Color, ZoneType, Connection, Map
from exceptions import ParsingError


def parse_hub(data: list[str], error_cache: list[ParsingError]) -> Zone | None:
    new_hub: Zone
    new_errors: list[ParsingError] = []
    has_color: bool = False
    has_max: bool = False
    has_type: bool = False

    i: int = 4
    if len(data) < 4:
        new_errors.append(ParsingError("Missing parameters in hub"))
    if ("-" in data[1]):
        new_errors.append(ParsingError("There can't be '-' characters in the hub's name"))

    if (len(data) >= 4):
        try:
            new_hub = Zone(name=data[1], x=int(data[2]), y=int(data[3]))
        except ValueError:
            new_errors.append(ParsingError(f"Invalid parameters for hub {data[1]}'s creation"))

    if len(data) > 4:
        if (not data[4].startswith("[") 
                or not data[len(data)-1].endswith("]")):
            new_errors.append(ParsingError("Metadata must be enclosed by brackets '[...]'"))

        while (i < len(data)):
            parameter: str = data[i].strip("[")
            parameter = parameter.strip("]")
            split_data: list[str] = parameter.split("=")
            if len(split_data) != 2:
                new_errors.append(ParsingError("Unknown format for zone metadata. Usage:[key1=value key2=value]"))
                break

            match split_data[0]:
                case "color":
                    if (has_color):
                        new_errors.append(ParsingError("Key 'color' is duplicated"))
                    else:
                        new_hub.color = Color.translate_to_ansi(split_data[1])
                        has_color = True
                case "max_drones":
                    if (has_max):
                        new_errors.append(ParsingError("Key 'max_drones' is duplicated")) #zone_parsing_error
                    else:
                        new_hub.max_drones = int(split_data[1])
                        has_max = True
                case "zone":
                    if (has_type):
                        new_errors.append(ParsingError("Key 'zone' is duplicated")) #zone_parsing_error
                    else:
                        if split_data[1] not in ZoneType:
                            new_errors.append(ParsingError("Unknown zone type")) #zone_parsing_error
                        else:
                            if split_data[1] == "priority":
                                new_hub.priority = 2
                            elif split_data[1] == "blocked":
                                new_hub.priority = 0
                            new_hub.zone_type = ZoneType(split_data[1])
                            has_type = True
                case _:
                    new_errors.append(ParsingError(f"{split_data[0]} is not an allowed key. Allowed keys:\ncolor\nmax_drones\nzone")) #zone_parsing_error
            i += 1
    if len(new_errors) > 0:
        error_cache += new_errors
        return None
    return (new_hub)


def parse_conn(data: list[str], error_cache: list[ParsingError]) -> Connection | None:
    if len(data) < 2:
        raise Exception("Missing parameters on new connection") #conn_parsing_error
    if len(data) > 3:
        raise Exception("Extra parameters on new connection") #conn_parsing_error
    new_path: list[str] = data[1].split("-")
    if len(new_path) != 2:
        raise Exception("Unknown format for connection path. Required format: first_zone-second_zone") #conn_parsing_error
    new_conn: Connection = Connection(path=(new_path[0], new_path[1]))
    if (len(data) == 3):
        if (not data[2].startswith("[") or not data[2].endswith("]")):
            raise Exception("Metadata must be enclosed by brackets '[...]'") #conn_parsing_error
        else:
            parameter: str = data[2].strip('[')
            parameter = parameter.strip(']')
            split_data = parameter.split("=")
            if len(split_data) != 2:
                raise Exception("Unknown format for connection metadata") #conn_parsing_error
            if (split_data[0] != "max_link_capacity"):
                raise Exception(f"{split_data[0]} is not an allowed connection key. Allowed keys:\nmax_link_capacity") #conn_parsing_error
            new_conn.max_link_capacity = int(split_data[1])
    return (new_conn)


def parse_doc(doc: str) -> Map:
    has_start: bool = False
    has_goal: bool = False
    error_cache: list[ParsingError] = []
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
                if (nb_drones != -1):
                    error_cache.append(ParsingError("More than one instances of nb_drones")) #parsing_error
                else:
                    if len(line_data) != 2:
                        error_cache.append(ParsingError("Extra parameters on nb_drones (Required format: nb_drones: <number of drones>)")) #parsing_error
                    if int(line_data[1]) <= 0:
                        error_cache.append(ParsingError("nb_drones can't be 0 or negative")) #parsing_error
                    nb_drones = int(line_data[1])
            case "hub:":
                map_data.zone_list.append(parse_hub(line_data, error_cache))
            case "connection:":
                map_data.conn_list.append(parse_conn(line_data, error_cache))
            case "start_hub:":
                if (has_start):
                    error_cache.append(ParsingError("More than one instances of start_hub")) #parsing_error
                else:
                    map_data.start_hub = parse_hub(line_data, error_cache)
                    map_data.zone_list.append(map_data.start_hub)
                    has_start = True
            case "end_hub:":
                if (has_goal):
                    error_cache.append(ParsingError("More than one instances of goal_hub")) #parsing_error
                else:
                    map_data.goal_hub = parse_hub(line_data, error_cache)
                    map_data.zone_list.append(map_data.goal_hub)
                    has_goal = True
            case _:
                error_cache.append(ParsingError(f"Unknown instruction on line {doc_lines.index(i)}: {i}")) #parsing_error
    if (nb_drones <= 0 or not map_data.start_hub or not map_data.goal_hub
            or len(map_data.zone_list) <= 0 or len(map_data.conn_list) <= 0):
        error_cache.append(ParsingError("Missing parameters in introduced map file")) #parsing_error (que reciba tambien que parametros faltan)
    if len(error_cache) > 0:
        for e in error_cache:
            e.log_error()
        raise ParsingError(f"{len(error_cache)} parsing errors detected, program will end now")
    for j in range(nb_drones):
        map_data.drone_list.append(Drone(j+1, map_data.start_hub))
    return map_data
