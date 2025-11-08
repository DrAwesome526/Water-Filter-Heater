import re
import matplotlib.pyplot as plt

# --- File path (update if needed) ---
file_path = r"C:\Users\silai\Downloads\Temp&Batt_Data.txt"

# --- Read data ---
with open(file_path, "r") as f:
    lines = f.readlines()

# --- Extract VBAT and Temp values ---
pattern = r"VBAT=(\d+\.\d+)V.*Temp=(\d+\.\d+)F"
vbat, temp = [], []

for line in lines:
    match = re.search(pattern, line)
    if match:
        vbat.append(float(match.group(1)))
        temp.append(float(match.group(2)))

# --- Measured reference values ---
actual_v = 7.54   # measured with multimeter
actual_t = 67.0   # thermostat reading (°F)

# --- Compute averages and deviations ---
avg_v = sum(vbat) / len(vbat)
avg_t = sum(temp) / len(temp)
v_dev = avg_v - actual_v
t_dev = avg_t - actual_t

print("\n--- STM32 Sensor Accuracy Report ---")
print(f"Number of samples: {len(vbat)}")
print(f"Average VBAT (STM32): {avg_v:.3f} V")
print(f"Measured VBAT:        {actual_v:.3f} V")
print(f"Voltage deviation:    {v_dev:+.3f} V ({(v_dev/actual_v)*100:.2f} %)\n")
print(f"Average Temp (STM32): {avg_t:.3f} °F")
print(f"Measured Temp:        {actual_t:.3f} °F")
print(f"Temperature deviation:{t_dev:+.3f} °F\n")

# --- Plot VBAT ---
plt.figure(figsize=(10, 5))
plt.plot(vbat, label="STM32 VBAT (V)", color="blue")
plt.axhline(actual_v, color="red", linestyle="--", label=f"Measured VBAT = {actual_v:.2f} V")
plt.title("Battery Voltage Comparison")
plt.xlabel("Sample #")
plt.ylabel("Voltage (V)")
plt.legend()
plt.grid(True)

# --- Plot Temperature ---
plt.figure(figsize=(10, 5))
plt.plot(temp, label="STM32 Temp (°F)", color="orange")
plt.axhline(actual_t, color="green", linestyle="--", label=f"Measured Temp = {actual_t:.1f} °F")
plt.title("Temperature Comparison")
plt.xlabel("Sample #")
plt.ylabel("Temperature (°F)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
