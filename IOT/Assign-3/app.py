from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import paho.mqtt.client as mqtt

app = Flask(__name__)

# MySQL connection
def get_db():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Sahil@123",
        database="fitness_tracker"
    )


# MQTT status publishing
def publish_status(method, status):
    try:
        client = mqtt.Client()
        client.connect("localhost", 1883, 60)

        msg = method + " : " + status
        info = client.publish("health/status", msg)
        info.wait_for_publish()

        client.disconnect()

    except Exception as e:
        print("MQTT Error:", e)


# HOME PAGE - Display all users
@app.route('/')
@app.route('/all')
def all_users():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()

        cursor.close()
        db.close()

        publish_status("ALL", "SUCCESS")
        return render_template("index.html", users=users)

    except Exception as e:
        publish_status("ALL", "FAILURE")
        return str(e), 500


# ADD USER
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        try:
            data = request.form

            db = get_db()
            cursor = db.cursor()

            sql = """
            INSERT INTO users
            (name, age, city, steps, pulse, spo2, temperature)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                data['name'],
                data['age'],
                data['city'],
                data['steps'],
                data['pulse'],
                data['spo2'],
                data['temperature']
            )

            cursor.execute(sql, values)
            db.commit()

            cursor.close()
            db.close()

            publish_status("ADD", "SUCCESS")
            return redirect(url_for('all_users'))

        except Exception as e:
            publish_status("ADD", "FAILURE")
            return str(e), 400

    return render_template("add.html")


# SINGLE USER INFORMATION
@app.route('/info', methods=['GET'])
def info():
    try:
        user_id = request.args.get('id')

        if not user_id:
            return render_template("info.html", user=None)

        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE id=%s", (user_id,)
        )

        user = cursor.fetchone()

        cursor.close()
        db.close()

        if user:
            publish_status("INFO", "SUCCESS")
        else:
            publish_status("INFO", "FAILURE")

        return render_template("info.html", user=user)

    except Exception as e:
        publish_status("INFO", "FAILURE")
        return str(e), 400


# UPDATE CITY
@app.route('/update', methods=['GET', 'POST'])
def update():
    if request.method == 'POST':
        try:
            user_id = request.form['id']
            city = request.form['city']

            db = get_db()
            cursor = db.cursor()

            cursor.execute(
                "UPDATE users SET city=%s WHERE id=%s",
                (city, user_id)
            )

            db.commit()
            updated = cursor.rowcount

            cursor.close()
            db.close()

            if updated > 0:
                publish_status("UPDATE", "SUCCESS")
                return redirect(url_for('all_users'))

            publish_status("UPDATE", "FAILURE")
            return "User not found", 404

        except Exception as e:
            publish_status("UPDATE", "FAILURE")
            return str(e), 400

    return render_template("update.html")


# USER WITH MAXIMUM STEPS
@app.route('/steps')
def steps():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT * FROM users
            WHERE steps = (SELECT MAX(steps) FROM users)
        """)

        users = cursor.fetchall()

        cursor.close()
        db.close()

        publish_status("STEPS", "SUCCESS")
        return render_template("index.html", users=users,
                               heading="User(s) with Maximum Steps")

    except Exception as e:
        publish_status("STEPS", "FAILURE")
        return str(e), 500


if __name__ == '__main__':
    app.run(debug=True)