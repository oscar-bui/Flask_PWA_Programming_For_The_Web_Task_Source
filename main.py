from flask import Flask, render_template

app = Flask(__name__)

items = [
    "Armor-Piercing Rounds",
    "Backup Magazine",
    "Bison Steak",
    "Bundle of Fireworks",
    "Bustling Fungus",
    "Cautious Slug",
    "Crowbar",
    "Energy Drink",
    "Focus Crystal",
    "Gasoline",
    "Item Scrap, White",
    "Lens-Maker's Glasses",
    "Medkit",
    "Monster Tooth",
    "Paul's Goat Hoof",
    "Personal Shield Generator",
    "Repulsion Armor Plate",
    "Rusted Key",
    "Soldier's Syringe",
    "Sticky Bomb",
    "Stun Grenade",
    "Topaz Brooch",
    "Tougher Times",
    "Tri-Tip Dagger",
    "Warbanner"
]

@app.route("/")
def home():
    return render_template("index.html", items=items)

@app.route("/<item>")
def item_page(item):
    for name in items:
        if item == name.replace(" ", "_"):
            return render_template(item + ".html")

    return "Item not found", 404


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)