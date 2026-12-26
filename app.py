from flask import Flask, render_template, request, jsonify 
import random 

app = Flask(__name__)

game_state = {
    "coins": 0,
    "current_order": "Latte"

}

RECIPES = {
    "Espresso": ["beans", "water"],
    "Latte": ["beans", "milk"],
    "Americano": ["beans", "water", "water"]
}

@app.route("/")
def home():
    return render_template("index.html", coins=game_state["coins"], order=game_state["current_order"])

@app.route("/serve", methods=["POST"])
def serve_drink():
    data = request.json
    player_ingredients = sorted(data.get("ingredients", []))
    correct_ingredients = sorted(RECIPES[game_state["current_order"]])

    if player_ingredients == correct_ingredients:
        game_state["coins"] += 10
        message = "Great job! +10 coins."
    else: 
        message = f"Wrong recipe! A {game_state['current_order']} needs: {', ' .join(correct_ingredients)}."

    game_state["current_order"] = random.choice(list(RECIPES.keys()))

    return jsonify({
        "message": message,
        "coins": game_state["coins"],
        "next_order": game_state["current_order"]

    })

if __name__ == "__main__":
    app.run(debug=True)