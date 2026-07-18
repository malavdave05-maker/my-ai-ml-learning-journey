# Simulated industrial sensor data (temperature readings from a machine)
raw_readings = [22.4, 23.1, 98.7, 21.9, 24.0, 105.2, 22.8, 23.5]

# Flag anomalies:
anomalies =[]

for t in raw_readings:
    if t > 50:
        anomalies.append(t)

# Identifier of anomalies:
identifier = {}

for i, t in enumerate(raw_readings):
    if t > 50:
        identifier[i] = 'Anomaly'
    else:
        identifier[i] = 'Normal'

# Cleaned readings (filtering out anomalies):
clean_readings = []

for t in raw_readings:
    if t<=50:
        rounded_value = round(t,1)
        clean_readings.append(rounded_value)

print("Anomalies:", anomalies)
print("Identifier of readings:", identifier)
print("Cleaned readings:", clean_readings)