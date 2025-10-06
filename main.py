import requests
from flask import Flask, jsonify

app = Flask(__name__)
app.config["JSONIFY_PRETTYPRINT_REGULAR"] = True

@app.route("/healthz")
def healthz():
    return jsonify({"status":"alive"}),200 

@app.route("/readyz")
def readyz():
    return jsonify({"status":"ready"}),200

@app.route("/pokemon/<name>")
def get_pokemon(name):
    response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{name}',timeout=5)
    if response.status_code == 200:
        data = response.json()
        return jsonify({
            "name": data["name"],
            "weight": data["weight"],
            "height": data["height"],
            "abilities": data["abilities"]
        })
    return jsonify({"error": "Pokemon não encontrado"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


