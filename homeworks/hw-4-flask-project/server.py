from flask import Flask, jsonify
from dotenv import dotenv_values

app = Flask(__name__)


def get_port() -> int:
    config = dotenv_values(".env")
    if "PORT" in config:
        return int(config["PORT"])
    return 5000


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author() -> object:
    author_data = {
        "name": "Stas",
        "course": 3,
        "age": 21,
    }
    return jsonify(author_data)


if __name__ == "__main__":
    app.run(debug=True, port=get_port())
