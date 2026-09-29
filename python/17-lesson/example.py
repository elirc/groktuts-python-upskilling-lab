# Example using Typer (modern CLI)
# pip install typer
import typer

app = typer.Typer()

@app.command()
def add_habit(name: str):
    print(f"Adding habit: {name}")

if __name__ == "__main__":
    app()
