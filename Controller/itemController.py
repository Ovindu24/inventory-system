from flask import Flask, request, jsonify
from Service.itemService import (
    add_item as svc_add_item,
    update_stock as svc_update_stock,
    get_all_stocks as svc_get_all_stocks,
    delete_stock as svc_delete_stock,
    reduce_stock as svc_reduce_stock,
    find_item_by_code as svc_find_by_code,
)
from DTO.StockDTO import StockDTO

app = Flask(__name__)


@app.route("/stocks/add_stock", methods=["POST"])
def add_stock():
    data = request.json

    try:
        item_dto = StockDTO(
            code=data.get("code"),
            name=data.get("name"),
            description=data.get("description"),
            qty=data.get("qty"),
            price=data.get("price")
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    result = svc_add_item(item_dto)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result), 201


@app.route("/stocks/update_stock", methods=["PUT"])
def update_stocks():
    data = request.json

    try:
        stock_dto = StockDTO(
            code=data.get("code"),
            name=data.get("name"),
            description=data.get("description"),
            qty=data.get("qty"),
            price=data.get("price")
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    result = svc_update_stock(stock_dto)

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result), 200


@app.route("/stocks/getALL", methods=["GET"])
def get_all():
    result = svc_get_all_stocks()
    return jsonify(result), 200


@app.route("/stocks/delete/<string:code>", methods=["DELETE"])
def delete_stock(code):
    result = svc_delete_stock(code)

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result), 200


@app.route("/stocks/buy", methods=["POST"])
def buy_item():
    data = request.json

    item_code = data.get("code")
    qty = data.get("qty")

    if not item_code or qty is None:
        return jsonify({"error": "code and qty are required"}), 400

    result = svc_reduce_stock(item_code, qty)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result), 200


@app.route("/stocks/<string:code>", methods=["GET"])
def get_by_code(code):
    result = svc_find_by_code(code)

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
