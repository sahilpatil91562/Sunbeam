from sensor import insert_sensor_data
from sensor import display_low_moisture
print("SMART AGRICULTURE IOT SYSTEM")
# Insert sensor readings
insert_sensor_data(5, 25.5)
insert_sensor_data(12, 45.2)
insert_sensor_data(13, 15.8)
insert_sensor_data(14, 60.6)
insert_sensor_data(15, 30.4)
# Enter threshold value
threshold = float(input("\nEnter moisture threshold: "))
# Display low moisture records
display_low_moisture(threshold)
