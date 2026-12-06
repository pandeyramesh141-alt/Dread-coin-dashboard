
from flask import Flask, jsonify, render_template
from datetime import datetime, timezone

app = Flask(__name__)

# Demo values only. Replace with data from a real node/RPC before launch.
NETWORK = {
    "name": "DREAD",
    "status": "CONCEPT",
    "tps_target": "10K+",
    "finality_target": "< 1s",
    "active_validators": None,
    "current_block": None,
    "is_live": False,
    "notice": "Demonstration data — no live mainnet is connected."
}

@app.get("/")
def home():
    return render_template("index.html", network=NETWORK)

@app.get("/api/network")
def network_status():
    return jsonify({
        **NETWORK,
        "checked_at": datetime.now(timezone.utc).isoformat()
    })

@app.get("/health")
def health():
    return jsonify({"ok": True, "service": "dread-web", "network": "concept"})

if __name__ == "__main__":
    # Local development only. For production, use a WSGI server such as gunicorn.
    app.run(host="127.0.0.1", port=5000, debug=True)
