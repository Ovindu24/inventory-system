from Repository import itemRepository
from Repository.itemRepository import find_by_code as repo_find_by_code


def add_item(stock_dto):
    existing = itemRepository.find_by_code(stock_dto.code)

    if existing:
        return {"error": f"Item with code {stock_dto.code} already exists"}

    itemRepository.insert(stock_dto)
    return {
        "message": "Item saved successfully",
        "data": stock_dto.to_dict()
    }


def update_stock(stock_dto):
    existing = itemRepository.find_by_code(stock_dto.code)

    if not existing:
        return {"error": "Stock not found"}

    itemRepository.update(stock_dto)
    return {
        "message": "Stock updated successfully",
        "data": stock_dto.to_dict()
    }


def get_all_stocks():
    items = itemRepository.get_all()
    result = [
        {
            "id": row[0],
            "code": row[1],
            "name": row[2],
            "description": row[3],
            "qty": row[4],
            "price": row[5]
        }
        for row in items
    ]
    return {
        "count": len(result),
        "data": result
    }


def delete_stock(code):
    existing = itemRepository.find_by_code(code)

    if not existing:
        return {"error": "Stock not found"}

    itemRepository.delete(code)
    return {
        "message": f"Stock with code {code} deleted successfully"
    }


def reduce_stock(item_code, buy_qty):
    item = itemRepository.find_by_code(item_code)

    if not item:
        return {"error": "Item not found"}

    current_qty = item[4]

    if buy_qty > current_qty:
        return {"error": "Not enough stock"}

    new_qty = current_qty - buy_qty
    itemRepository.update_quantity(item_code, new_qty)

    return {
        "message": "Stock updated successfully",
        "item_code": item_code,
        "remaining_qty": new_qty
    }


def find_item_by_code(item_code):
    result = repo_find_by_code(item_code)

    if not result:
        return {"error": "Item not found"}

    return {
        "code": result["item_code"],
        "name": result["name"],
        "description": result["description"],
        "qty": result["qty"],
        "price": result["price"]
    }
