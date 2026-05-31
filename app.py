from flask import Flask, request, jsonify

app = Flask(__name__)

items = [
    {"id": 1, "name": "Laptop"},
    {"id": 2, "name": "Mouse"}
]

@app.route("/")
def home():
    return "Flask CRUD Application Running Successfully!"

@app.route("/items", methods=["GET"])
def get_items():
    return jsonify(items)

@app.route("/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if item:
        return jsonify(item)
    return jsonify({"message": "Item not found"}), 404

@app.route("/items", methods=["POST"])
def create_item():
    data = request.json
    new_item = {
        "id": len(items) + 1,
        "name": data["name"]
    }
    items.append(new_item)
    return jsonify(new_item), 201

@app.route("/items/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if not item:
        return jsonify({"message": "Item not found"}), 404

    data = request.json
    item["name"] = data["name"]
    return jsonify(item)

@app.route("/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    global items
    items = [i for i in items if i["id"] != item_id]
    return jsonify({"message": "Item deleted"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
