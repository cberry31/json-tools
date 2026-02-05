import typer

from .json_tools import json2csv

app = typer.Typer()
app.command()(json2csv)

if __name__ == "__main__":
    app()
