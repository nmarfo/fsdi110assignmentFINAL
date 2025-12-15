from flask import Flask, jsonify , request
from http import HTTPStatus
app = Flask(__name__)


#ASSIGNMENT 3
coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10},
    {"_id": 2, "code": "SPOOKY25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50}
]

# GET /api/coupons → returns all coupons
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return jsonify({
        "success": True,
        "message": "Coupons retrieved successfully",
        "data": coupons
    }), HTTPStatus.OK

# GET /api/coupons/count → returns number of coupons
@app.route("/api/coupons/count", methods=["GET"])
def get_coupon_count():
    return jsonify({
        "success": True,
        "message": "Coupon count retrieved successfully",
        "count": len(coupons)
    }), HTTPStatus.OK

# POST /api/coupons → add a new coupon
@app.route("/api/coupons", methods=["POST"])
def add_coupon():
    data = request.get_json()
    if not data or "code" not in data or "discount" not in data:
        return jsonify({
            "success": False,
            "message": "Invalid request. 'code' and 'discount' are required."
        }), HTTPStatus.BAD_REQUEST

    new_id = max(c["_id"] for c in coupons) + 1 if coupons else 1
    new_coupon = {
        "_id": new_id,
        "code": data["code"],
        "discount": data["discount"]
    }
    coupons.append(new_coupon)

    return jsonify({
        "success": True,
        "message": "Coupon added successfully",
        "data": new_coupon
    }), HTTPStatus.CREATED

# GET /api/coupons/<int:id> → get coupon by ID
@app.route("/api/coupons/<int:id>", methods=["GET"])
def get_coupon_by_id(id):
    for coupon in coupons:
        if coupon["_id"] == id:
            return jsonify({
                "success": True,
                "message": "Coupon retrieved successfully",
                "data": coupon
            }), HTTPStatus.OK
    return jsonify({
        "success": False,
        "message": f"Coupon with id {id} not found"
    }), HTTPStatus.NOT_FOUND

# PUT /api/coupons/<int:id> → update coupon by ID
@app.route("/api/coupons/<int:id>", methods=["PUT"])
def update_coupon(id):
    data = request.get_json()
    for coupon in coupons:
        if coupon["_id"] == id:
            coupon["code"] = data.get("code", coupon["code"])
            coupon["discount"] = data.get("discount", coupon["discount"])
            return jsonify({
                "success": True,
                "message": "Coupon updated successfully",
                "data": coupon
            }), HTTPStatus.OK
    return jsonify({
        "success": False,
        "message": f"Coupon with id {id} not found"
    }), HTTPStatus.NOT_FOUND

# DELETE /api/coupons/<int:id> → delete coupon by ID
@app.route("/api/coupons/<int:id>", methods=["DELETE"])
def delete_coupon(id):
    for index, coupon in enumerate(coupons):
        if coupon["_id"] == id:
            deleted = coupons.pop(index)
            return jsonify({
                "success": True,
                "message": "Coupon deleted successfully",
                "data": deleted
            }), HTTPStatus.OK
    return jsonify({
        "success": False,
        "message": f"Coupon with id {id} not found"
    }), HTTPStatus.NOT_FOUND

# GET /api/coupons/search → filter coupons with discount < 30
@app.route("/api/coupons/search", methods=["GET"])
def search_coupons():
    filtered = [c for c in coupons if c["discount"] < 30]
    return jsonify({
        "success": True,
        "message": "Coupons with discount < 30 retrieved successfully",
        "data": filtered
    }), HTTPStatus.OK

if __name__ == "__main__":
    app.run(debug=True)


