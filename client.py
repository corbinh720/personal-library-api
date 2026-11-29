import requests
import typer

app = typer.Typer()
BASE_URL = "http://127.0.0.1:8000/books"


@app.command()
def add(title: str, author: str, year: int):
    response = requests.post(
        f"{BASE_URL}/",
        json={"title": title, "author": author, "year": year}
    )
    typer.echo(response.json())


@app.command("list")
def list_books():
    response = requests.get(f"{BASE_URL}/")
    typer.echo(response.json())


@app.command()
def get(book_id: int):
    response = requests.get(f"{BASE_URL}/{book_id}")
    typer.echo(response.json())


@app.command()
def update(book_id: int, title: str, author: str, year: int):
    response = requests.put(
        f"{BASE_URL}/{book_id}",
        json={"title": title, "author": author, "year": year}
    )
    typer.echo(response.json())


@app.command()
def delete(book_id: int):
    response = requests.delete(f"{BASE_URL}/{book_id}")
    typer.echo(response.json())


@app.command()
def search(author: str):
    response = requests.get(f"{BASE_URL}/author/{author}")
    typer.echo(response.json())


@app.command()
def filter_year(start_year: int, end_year: int):
    response = requests.get(
        f"{BASE_URL}/year/{start_year}/{end_year}"
    )
    typer.echo(response.json())


if __name__ == "__main__":
    app()