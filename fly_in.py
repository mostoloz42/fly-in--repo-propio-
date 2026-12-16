#!/usr/bin/env python3
from models import *
from parser import parse_doc
import sys

if __name__ == "__main__":
    # use_colors = sys.stdout.isatty() -> Comprobar si el output se esta escribiendo en consola o en un archivo a parte con > x.log
    map: Map = parse_doc("./map.txt")
    validate_map(map)