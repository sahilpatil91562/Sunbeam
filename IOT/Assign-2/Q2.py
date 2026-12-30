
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
        database="smart_agriculture"
    )


# 1. CREATE - Insert sensor reading
@app.route('/moisture', methods=['POST'])
def create_reading():
    con = None
    cur = None

    try:
        data = request.get_json(silent=True)

        if not data or 'Sensor_ID' not in data or 'Moisture_Level' not in data:
            return jsonify({"error": "Sensor_ID and Moisture_Level are required"}), 400

        con = get_connection()
        cur = con.cursor()

        query = """
        INSERT INTO sensor
        (Sensor_ID, Moisture_Level, Date_Time)
        VALUES (%s, %s, NOW())
        """

        values = (data['Sensor_ID'], data['Moisture_Level'])

        cur.execute(query, values)
        con.commit()

        return jsonify({"message": "Record inserted successfully!"}), 201

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if con and con.is_connected():
            con.close()


# 2. READ - Display all records
@app.route('/moisture', methods=['GET'])
def read_readings():
    con = None
    cur = None

    try:
        con = get_connection()
        cur = con.cursor(dictionary=True)

        cur.execute("SELECT * FROM sensor")
        records = cur.fetchall()

        for row in records:
            row['Date_Time'] = str(row['Date_Time'])

        return jsonify(records)

    except Error as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cur:
            cur.close()
        if con and con.is_connected():
            con.close()


# 3. UPDATE - Update moisture level
@app.route('/moisture/<int:sensor_id>', methods=['PUT'])
def update_reading(sensor_id):
    con = None
    cur = None

    try:
        data = request.get_json(silent=True)

        if not data or 'Moisture_Level' not in data:
            return jsonify({"error": "Moisture_Level is required"}), 400

        con = get_connection()
        cur = con.cursor()

        query = """
        UPDATE sensor
        SET Moisture_Level = %s
        WHERE Sensor_ID = %s
        """

        cur.execute(query, (data['Moisture_Level'], sensor_id))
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
@app.route('/moisture/<int:sensor_id>', methods=['DELETE'])
def delete_reading(sensor_id):
    con = None
    cur = None

    try:
        con = get_connection()
        cur = con.cursor()

        cur.execute(
            "DELETE FROM sensor WHERE Sensor_ID = %s",
            (sensor_id,)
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


# 5. THRESHOLD - Display moisture below threshold
@app.route('/moisture/below', methods=['GET'])
def below_threshold():
    threshold = request.args.get('threshold', type=float)

    if threshold is None:
        return jsonify({"error": "Enter threshold value"}), 400

    con = None
    cur = None

    try:
        con = get_connection()
        cur = con.cursor(dictionary=True)

        query = """
        SELECT * FROM sensor
        WHERE Moisture_Level < %s
        """

        cur.execute(query, (threshold,))
        records = cur.fetchall()

        for row in records:
            row['Date_Time'] = str(row['Date_Time'])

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
