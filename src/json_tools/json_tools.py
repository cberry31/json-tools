from typing import Annotated

import typer

from .json_csv import JsonCSV


def json2csv(json_path: Annotated[str, typer.Argument(help="The JSON file to turn to CSV")] = ""):
    if json_path == "":
        # TODO: Make this required and add a note if it is not there
        return

    json_csv = JsonCSV()
    csv_path = json_path.replace(".json", ".csv")
    json_csv.convert_json_to_csv(json_path, csv_path)
