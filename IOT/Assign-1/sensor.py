from database import connect_database
def insert_sensor_data(id, moisture):
    db = connect_database()
    cursor = db.cursor()
    query = "INSERT INTO sensor (id, moisture_level) VALUES (%s, %s)"
    values = (id, moisture)
    cursor.execute(query, values)
    db.commit()
    print("Sensor data inserted successfully!")
    cursor.close()
    db.close()
def display_low_moisture(threshold):
    db = connect_database()
    cursor = db.cursor()
    query = "SELECT * FROM sensor WHERE moisture_level < %s"
    cursor.execute(query, (threshold,))
    records = cursor.fetchall()
    print("\nSoil Moisture Below Threshold:")
    for row in records:
        print(row)
    cursor.close()
    db.close()