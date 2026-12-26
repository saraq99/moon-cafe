from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

game_state = {
    "coins": 0,
    "current_order": "Starlight Latte",
    "unlocked_decor": []
}

RECIPES = {
    "Moon Espresso": ["beans", "water"],
    "Starlight Latte": ["beans", "milk"],
    "Midnight Americano": ["beans", "water", "water"],
    "Galactic Matcha": ["matcha", "milk"],
    "Honey Moon Tea": ["tea", "water", "honey"]
}

DECOR_SHOP = {
    "lamp": {"name": "🌙 Crescent Lamp", "cost": 20},
    "plant": {"name": "🌿 Starry Fern", "cost": 30},
    "cat": {"name": "🐈‍⬛ Cafe Black Cat", "cost": 50}
}

@app.route("/")
def home():
    return render_template(
        "index.html",
        coins=game_state["coins"],
        order=game_state["current_order"],
        shop=DECOR_SHOP,
        unlocked=game_state["unlocked_decor"]
    )

@app.route("/serve", methods=["POST"])
def serve_drink():
    data = request.json
    player_ingredients = sorted(data.get("ingredients", []))
    time_left = data.get("time_left", 0)
    correct_ingredients = sorted(RECIPES[game_state["current_order"]])

    if player_ingredients == correct_ingredients:
        bonus = 5 if time_left >= 8 else 0
        earned = 10 + bonus
        game_state["coins"] += earned
        message = f"Delicious! +{earned} coins" + (" (Speed Bonus!)" if bonus else "")
    else:
        message = f"Wrong mix! {game_state['current_order']} needs: {', '.join(correct_ingredients)}."

    game_state["current_order"] = random.choice(list(RECIPES.keys()))

    return jsonify({
        "message": message,
        "coins": game_state["coins"],
        "next_order": game_state["current_order"]
    })

@app.route("/buy_decor", methods=["POST"])
def buy_decor():
    item_id = request.json.get("item_id")
    item = DECOR_SHOP.get(item_id)

    if not item or item_id in game_state["unlocked_decor"]:
        return jsonify({"success": False, "message": "Already owned!"})

    if game_state["coins"] >= item["cost"]:
        game_state["coins"] -= item["cost"]
        game_state["unlocked_decor"].append(item_id)
        return jsonify({
            "success": True,
            "coins": game_state["coins"],
            "unlocked": game_state["unlocked_decor"],
            "message": f"Unlocked {item['name']}!"
        })
    return jsonify({"success": False, "message": "Not enough coins yet!"})

if __name__ == "__main__":
    app.run(debug=True)
