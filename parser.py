from io import TextIOWrapper
from models import *

def	parse_doc() -> Map:
	nb_drones: int
	has_metadata: bool
	line_data: list[str]
	doc_lines: list[str]
	reader: TextIOWrapper
	map_data: Map

	map_data = Map()
	has_metadata = False
	reader = open("./map.txt", "r")
	doc_str = reader.read()
	doc_lines = doc_str.split("\n")
	for i in doc_lines:
		line_data = i.split(" ")
		match line_data[0]:
			case "nb_drones:":
				if len(line_data > 2):
					raise Exception("Extra parameters on nb_drones (Required format: nb_drones: <number of drones>)")
				nb_drones = line_data[1]
			case "hub:":
				hub
			case "connection:":
				conn
			case "start_hub:":
				start
			case "end_hub:":
				end
			case _:
				extra

