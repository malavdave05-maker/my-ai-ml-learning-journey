import numpy as np

# Simulated data: 4 machines, 5 hourly vibration readings each (mm/s)
vibration_data = np.array([
    [2.1, 2.3, 2.0, 2.4, 2.2],   # Machine 1
    [5.6, 6.1, 5.9, 6.5, 7.2],   # Machine 2 (trending up - risk!)
    [1.8, 1.9, 1.7, 1.8, 1.9],   # Machine 3
    [3.2, 3.1, 8.9, 3.0, 3.3]    # Machine 4 (one spike)
])

# axis=0 vs axis=1 confuses at first.
# Think of it as: axis=0 moves down rows (across machines), axis=1 moves across columns (across time).

# Task 1: Find average vibration per machine (axis=1)
machine_avg = np.mean(vibration_data, axis=1)

# Task 2: Find average vibration per time-step across all machines (axis=0)
timestep_avg = np.mean(vibration_data, axis=0)

# Task 3: Flag any machine whose average vibration exceeds 4.0 mm/s
risky_machines = machine_avg > 4.0

# Task 4: Find single highest spike reading in the entire dataset, and its machine index
max_reading = vibration_data.max()
max_location = np.unravel_index(vibration_data.argmax(), vibration_data.shape)

print("Average vibration per machine:", machine_avg)
print("Average per time-step:", timestep_avg)
print("Machines exceeding threshold (indices):", risky_machines)
print(f"Max reading: {max_reading} mm/s at Machine {max_location[0]+1}, Reading #{max_location[1]+1}")