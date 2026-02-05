import json
import os
from csv import DictWriter


class JsonCSV:
    """A class to interact between a JSON and CSV file."""

    def convert_json_to_csv(self, json_path: str, csv_path: str):
        """Converts a json file from path to a csv file.

        Args:
            json_path (str): The path to the JSON file
            csv_path (str): The path that we are storing the CSV file
        """
        if not os.path.exists(json_path):
            raise FileNotFoundError(f"{json_path} not found")
        if os.path.splitext(json_path)[-1].lower() != ".json":
            raise ValueError(f"{json_path} not a JSON file")

        with open(json_path, "r", encoding="utf-8") as json_file:
            with open(csv_path, "w", encoding="utf-8", newline="") as csv_file:
                json_obj = json.load(json_file)
                headers = json_obj[0].keys()
                writer = DictWriter(csv_file, fieldnames=headers, extrasaction="ignore")
                writer.writeheader()
                writer.writerows(json_obj)
