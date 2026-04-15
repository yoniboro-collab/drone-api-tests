from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory state of our "Virtual Drone"
drone_state = {"battery": 100, "alerts": []}

@app.route('/sim/battery', methods=['POST'])
def set_battery():
    drone_state['battery'] = request.json['level']
    if drone_state['battery'] < 10:
        drone_state['alerts'].append({"code": "LOW_BATTERY_FATAL"})
    return jsonify({"status": "updated"}), 200

@app.route('/api/v1/alerts', methods=['GET'])
def get_alerts():
    return jsonify(drone_state['alerts']), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)