from flask import Flask, request, jsonify, Response
from datetime import datetime
import json, os

app = Flask(__name__)
STATE_PATH = "status.json"

currentDateTime = datetime.now()
currentDateTime = currentDateTime.time()


def write_json(payload):
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    os.replace(tmp, STATE_PATH)

@app.route("/update", methods=["POST", "GET"])
def update():
    state = (request.values.get("state") or "").strip().upper()  # "ACTIVE" or "0"
    dist  = request.values.get("dist")
    device= request.values.get("device") or "esp32"
    file = {}
    index = 0
    if state not in ("ACTIVE","0"):
        return Response("state must be ACTIVE or 0", status=400)
    if state == "ACTIVE":
        """payload = {
            "door": state,
            "dist_cm": float(dist) if dist not in (None,"") else None,
            "Minute" : currentDateTime.strftime("%M"),
            "Hour" : currentDateTime.strftime("%H")
        }
        write_json(payload)"""
        with open(STATE_PATH, "r") as read:
            file = json.loads(read.read())
            index = file[currentDateTime.strftime("%H")]
            index = index + 1
            file[currentDateTime.strftime("%H")] = index
        write_json(file)
    return "OK"

@app.route("/status.json")
def status():
    if not os.path.exists(STATE_PATH):
        write_json({"door":"0","dist_cm":None,"device":"esp32","ts_iso":datetime.utcnow().isoformat()+"Z"})
    with open(STATE_PATH, "r", encoding="utf-8") as f:
        return Response(f.read(), mimetype="application/json", headers={"Cache-Control":"no-cache"})

if __name__ == "__main__":
    # 0.0.0.0 exposes it on your LAN; change port if 5000 is busy
    app.run(host="0.0.0.0", port=5000, debug=False)