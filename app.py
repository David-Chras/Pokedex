from flask import Flask, render_template,session, redirect, url_for, request
from auth import auth_bp
from data_uzivatele import uzivatele

app = Flask(__name__)

#Registrace Blue Prints

app.register_blueprint(auth_bp)


@app.route("/")
def index():

    # Informace o jednotlivých Pokémonech
    pokemon = [
        {
            "name": "Pikachu",
            "number": 25,
            "type": "Elektrický",
            "height": "0,4 m",
            "weight": "6,0 kg",
            "description": "Pikachu je známý elektrický Pokémon. Elektřinu ukládá ve svých lícních váčcích a dokáže ji použít v boji."
        },
        {
            "name": "Charizard",
            "number": 6,
            "type": "Ohnivý / Létající",
            "height": "1,7 m",
            "weight": "90,5 kg",
            "description": "Charizard je silný Pokémon typu Oheň a Létající. Dokáže létat a jeho plameny mohou dosahovat velmi vysokých teplot."
        },
        {
            "name": "Bulbasaur",
            "number": 1,
            "type": "Tráva / Jed",
            "height": "0,7 m",
            "weight": "6,9 kg",
            "description": "Bulbasaur má na zádech speciální semínko, které s ním roste od narození. Je známý jako Pokémon typu Tráva a Jed."
        }
    ]

    return render_template("index.html", pokemon=pokemon)

@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/admin")
def admin():
    if session.get("uzivatel_email")is None:
        return redirect(url_for('auth.login'))
    return render_template('admin.html', uzivatele=uzivatele)


if __name__ == "__main__":
    app.run(debug=True)