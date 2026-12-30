import mysql.connector
mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="Sahil@123",
    database="smart_agriculture"
)
mycursor = mydb.cursor()
sensor_id = int(input("Enter Sensor ID: "))
moisture = float(input("Enter Moisture Level: "))
date_time = input("Enter Date and Time (YYYY-MM-DD HH:MM:SS): ")
sql = "INSERT INTO sensor VALUES (%s, %s, %s)"
value = (sensor_id, moisture, date_time)
mycursor.execute(sql, value)
mydb.commit()
print("Sensor Reading Inserted Successfully!")
sql = "SELECT * FROM sensor"
mycursor.execute(sql)
result = mycursor.fetchall()
print("\nSOIL MOISTURE RECORDS")
for row in result:
    print(row)
sensor_id = int(input("Enter Sensor ID to Update: "))
moisture = float(input("Enter New Moisture Level: "))
sql = "UPDATE sensor SET moisture_level = %s WHERE sensor_id = %s"
value = (moisture, sensor_id)
mycursor.execute(sql, value)
mydb.commit()
if mycursor.rowcount > 0:
    print("Sensor Reading Updated Successfully!")
else:
    print("Sensor ID Not Found!")
sensor_id = int(input("Enter Sensor ID to Delete: "))
sql = "DELETE FROM sensor WHERE sensor_id = %s"
value = (sensor_id,)
mycursor.execute(sql, value)
mydb.commit()
if mycursor.rowcount > 0:
    print("Sensor Reading Deleted Successfully!")
else:
    print("Sensor ID Not Found!")
mycursor.close()
mydb.close()
print("MySQL Connection Closed!")