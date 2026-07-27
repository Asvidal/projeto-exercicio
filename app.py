from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False

@app.route("/")
def home():
    return jsonify({"mensagem": "Segundo projeto, enviado do VScode 🚀"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)