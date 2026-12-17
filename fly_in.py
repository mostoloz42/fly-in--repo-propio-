#!/usr/bin/env python3
from models import Map
from parser import parse_doc
from validations import validate_map
from exceptions import ValidationError, ParsingError

if __name__ == "__main__":
    try:
        # use_colors = sys.stdout.isatty() -> Comprobar si el output se esta escribiendo en consola o en un archivo a parte con > x.log
        map: Map = parse_doc("./map.txt")
        validate_map(map)
    except ValidationError as e:
        print(e.msg)
    except ParsingError as e:
        print(e.msg)
    except Exception as e:
        print(e.msg)
