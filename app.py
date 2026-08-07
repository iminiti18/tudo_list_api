from flask import Flask, jsonify, request

app = Flask(__name__)

# Vaqtinchalik "baza" - xotirada saqlanadi (server o'chsa, tozalanadi)
vazifalar = [
    {"id": 1, "matn": "Docker o'rganish", "bajarildi": False},
    {"id": 2, "matn": "Git bilan ishlash", "bajarildi": True},
]


@app.route('/')
def bosh_sahifa():
    return jsonify({
        "xabar": "Todo List API ishlab turibdi!",
        "mavjud_manzillar": ["/vazifalar", "/salomat"]
    })


@app.route('/salomat')
def salomat_tekshiruv():
    return jsonify({"holat": "OK"})


@app.route('/vazifalar')
def vazifalar_royxati():
    return jsonify(vazifalar)


@app.route('/vazifalar/<int:vazifa_id>')
def bitta_vazifa(vazifa_id):
    for vazifa in vazifalar:
        if vazifa["id"] == vazifa_id:
            return jsonify(vazifa)
    return jsonify({"xato": "Bunday vazifa topilmadi"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
