
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# MySQL Database Connection
def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Sahil@123",
        database="smarthome"
    )

# 1. UPDATE - Accept sensor data
@app.route('/update', methods=['POST'])
def update_data():

    data = request.get_json()

    light = data['light_status']
    fan = data['fan_status']
    temp = data['temperature']

    con = get_connection()
    cur = con.cursor()

    query = """
    INSERT INTO home_status
    (light_status, fan_status, temperature)
    VALUES (%s, %s, %s)
    """

    cur.execute(query, (light, fan, temp))
    con.commit()

    cur.close()
    con.close()

    return jsonify({"message": "Sensor data updated successfully"})


# 2. STATUS - Display current home status
@app.route('/status', methods=['GET'])
def get_status():

    con = get_connection()
    cur = con.cursor(dictionary=True)

    cur.execute("""
        SELECT light_status, fan_status, temperature, date_time
        FROM home_status
        ORDER BY id DESC
        LIMIT 1
    """)

    result = cur.fetchone()

    cur.close()
    con.close()

    if result is None:
        return jsonify({"message": "No sensor data available"}), 404

    return jsonify({
        "Light Status": result['light_status'],
        "Fan Status": result['fan_status'],
        "Current Temperature": result['temperature'],
        "Date and Time": str(result['date_time'])
    })


if __name__ == '__main__':
    app.run(debug=True)
