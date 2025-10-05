from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "welcome all pokemons"

@app.route('/greeting')
def greeting():
    return "hello world"

@app.route("/greetForm", methods=["GET", "POST"])
def greetForm():
 if request.method == "GET":
    return render_template('greet.html')
 else:
     name = request.form.get('friend').title()
     return f"Hello, {name}!"
 
 @app.route("/demo")
 def deme():
    pokemon_list = [
    {"name": "Bulbasaur", "type1": "Grass", "type2": "Poison"},
    {"name": "Charmander", "type1": "Fire", "type2": None},
    {"name": "Squirtle", "type1": "Water", "type2": None},
    {"name": "Pikachu", "type1": "Electric", "type2": None},
    {"name": "Jigglypuff", "type1": "Normal", "type2": "Fairy"},
    {"name": "Gengar", "type1": "Ghost", "type2": "Poison"},
    {"name": "Eevee", "type1": "Normal", "type2": None},
    {"name": "Snorlax", "type1": "Normal", "type2": None},
    {"name": "Mewtwo", "type1": "Psychic", "type2": None},
    {"name": "Dragonite", "type1": "Dragon", "type2": "Flying"}
]
    return render_template("demo.html")



if __name__=="__main__":
    app.run(debug=True)