
from flask import Flask, request, jsonify
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# MySQL Database Connection
def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Sahil@123",
        database="IoT_Database"
    )


# 1. CREATE - Insert new sensor reading
@app.route('/readings', methods=['POST'])
def create_reading():
    con = None
    cur = None

    try:
        data = request.get_json(silent=True)

        if not data or 'temperature' not in data or 'humidity' not in data:
            return jsonify({"error": "Temperature and humidity are required"}), 400

        con = get_connection()
        cur = con.cursor()

        query = """
        INSERT INTO sensor_readings (temperature, humidity)
        VALUES (%s, %s)
        """

        values = (data['temperature'], data['humidity'])

        cur.execute(query, values)
        con.commit()

        return jsonify({
            "message": "Record inserted successfully!",
            "id": cur.lastrowid
        }), 201

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if con and con.is_connected():
            con.close()


# 2. READ - Display all records
@app.route('/readings', methods=['GET'])
def read_readings():
    con = None
    cur = None

    try:
        con = get_connection()
        cur = con.cursor(dictionary=True)

        cur.execute("SELECT * FROM sensor_readings")
        records = cur.fetchall()

        for row in records:
            row['timestamp'] = str(row['timestamp'])

        return jsonify(records)

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if con and con.is_connected():
            con.close()


# 3. UPDATE - Update sensor reading
@app.route('/readings/<int:id>', methods=['PUT'])
def update_reading(id):
    con = None
    cur = None

    try:
        data = request.get_json(silent=True)

        if not data or 'temperature' not in data or 'humidity' not in data:
            return jsonify({"error": "Temperature and humidity are required"}), 400

        con = get_connection()
        cur = con.cursor()

        query = """
        UPDATE sensor_readings
        SET temperature = %s, humidity = %s
        WHERE id = %s
        """

        values = (data['temperature'], data['humidity'], id)

        cur.execute(query, values)
        con.commit()

        if cur.rowcount == 0:
            return jsonify({"message": "Record not found or unchanged"}), 404

        return jsonify({"message": "Record updated successfully!"})

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if con and con.is_connected():
            con.close()


# 4. DELETE - Delete sensor reading
@app.route('/readings/<int:id>', methods=['DELETE'])
def delete_reading(id):
    con = None
    cur = None

    try:
        con = get_connection()
        cur = con.cursor()

        cur.execute(
            "DELETE FROM sensor_readings WHERE id = %s",
            (id,)
        )

        con.commit()

        if cur.rowcount == 0:
            return jsonify({"message": "Record not found"}), 404

        return jsonify({"message": "Record deleted successfully!"})

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if con and con.is_connected():
            con.close()


# 5. THRESHOLD - Display records below threshold
@app.route('/readings/below', methods=['GET'])
def below_threshold():
    con = None
    cur = None

    field = request.args.get('field', 'temperature')
    threshold = request.args.get('threshold', type=float)

    if field not in ['temperature', 'humidity']:
        return jsonify({"error": "Invalid field"}), 400

    if threshold is None:
        return jsonify({"error": "Threshold value is required"}), 400

    try:
        con = get_connection()
        cur = con.cursor(dictionary=True)

        query = f"""
        SELECT * FROM sensor_readings
        WHERE {field} < %s
        """

        cur.execute(query, (threshold,))
        records = cur.fetchall()

        for row in records:
            row['timestamp'] = str(row['timestamp'])

        return jsonify(records)

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if con and con.is_connected():
            con.close()


# Start Flask Server
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
