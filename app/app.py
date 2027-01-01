from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route("/")
def index():
    return jsonify({
        "service": "NuTech Digital E-Commerce API",
        "status": "running",
        "version": "1.0.0"
    }), 200

@app.route("/products")
def products():
    return jsonify({
        "products": [
            {"id": 1, "name": "Laptop Gaming", "price": 15000000},
            {"id": 2, "name": "Mechanical Keyboard", "price": 750000}
        ]
    }), 200

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
