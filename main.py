from urllib import request

from flask import Flask, render_template, jsonify
from dotenv import load_dotenv
from pokedex import POKEDEX
import os

load_dotenv()
alle_pokemons = POKEDEX

app = Flask(__name__)
app.secret_key =os.getenv("GEHEIME_CODE")

# laat pagina zien
@app.route("/")
def index():
    return render_template(
        "index.html"
    )

# api van al de pokemons
@app.route("/api/pokemons", methods=["GET"])
def pokemons ():
    return jsonify(alle_pokemons)

# api een pokemon
@app.route("/api/pokemon/<int:pokemon_id>", methods=["GET"])
def een_pokemon (pokemon_id):

    juiste_pokemon = zoek_pokemon_met_id(pokemon_id)

    if not juiste_pokemon:
        return jsonify({
            "error":f"Pokemon met id '{ pokemon_id}' werd niet gevonden!"
        }), 400
    else:
        return jsonify(juiste_pokemon), 200

def zoek_pokemon_met_id (pokemon_id):
    for pokemon in alle_pokemons:
        if pokemon["id"] == pokemon_id:
            return pokemon
    return None

# zoeken naar pokemon
@app.route("/api/pokemon/search", methods=["GET"])
def pokemon_search():
    zoek = request.args

    name = zoek.get["name"]
    type = zoek.get["type"]

    gezochte_pokemon = POKEDEX

    if not (name or type):
        return jsonify({
            "error":"Er is geen naam of type geselecteerd !"
        }),400
    if name :
        gezochte_pokemon = [
            m for m in gezochte_pokemon if m["name"] == name
        ]
    if type :
        gezochte_pokemon = [
            m for m in gezochte_pokemon if type in m ["type"]
        ]

    if not gezochte_pokemon:
        return jsonify({
            "error":"Er werd geen pokemon gevonden die overeenkomt met de criteria !"
        }),404

    return jsonify(gezochte_pokemon),200

# pokemon toevoegen
@app.route("/api/pokemon", methods=["POST"])
def pokemon_toevoegen():

    nieuwe_pokemon = request.get_json()

    if "name" not in nieuwe_pokemon:
        return jsonify({
            "error":"Er is geen pokemon om toe te voegen"
        }), 400

    for pokemon in POKEDEX:
        if pokemon["name"] == nieuwe_pokemon["name"]:
            return  jsonify({
                "error":"pokemon bestaat al"
            }),409

    nieuwe_pokemon["id"] = len(POKEDEX)+1
    POKEDEX.append(nieuwe_pokemon)
    return jsonify(nieuwe_pokemon), 201

# pokemon aanassen
@app.route("/api/pokemon/<int:pokemon_id>", methods=["PUT"])
def pokemon_aanpassen(pokemon_id):

    gewijzigde_pokemon = request.get_json()

    aanpassen_pokemon = next(
        (n for n in POKEDEX if n["id"] == pokemon_id ),
        None
    )

    if not aanpassen_pokemon :
        return jsonify({
            "error":"De pokemon is niet te vinden!"
        }), 404

    aanpassen_pokemon.update(gewijzigde_pokemon)
    return jsonify(aanpassen_pokemon),200

# wissen van pokemon
@app.route ("/api/pokemon/<int:pokemon_id>", methods=["DELETE"])
def wissen_van_pokemon(pokemon_id):

    vind_pokemon = next(
        (n for n in POKEDEX if n["id"] == pokemon_id),
        None
    )

    if not vind_pokemon:
        return jsonify({
            "error": "Pokemon not found"
        }), 404

    POKEDEX.remove(vind_pokemon)
    return jsonify({
        "message":"Pokemon werd correct verwijderd!"
    }),200