import random

tower_signal = random.randint(50, 100)
drone_signal = random.randint(50, 100)
satellite_signal = random.randint(50, 100)

tower_status = random.choice(["Available", "Not Available"])
drone_status = random.choice(["Available", "Not Available"])
satellite_status = random.choice(["Available", "Not Available"])

print("===== GlobalConnect AI Module =====")
print()

print("Tower Status:", tower_status)
print("Tower Signal:", tower_signal, "%")
print()

print("Drone Status:", drone_status)
print("Drone Signal:", drone_signal, "%")
print()

print("Satellite Status:", satellite_status)
print("Satellite Signal:", satellite_signal, "%")
print()


if satellite_status == "Available":
    network = "Satellite"

elif tower_status == "Available":
    network = "Tower"

elif drone_status == "Available":
    network = "Drone"

else:
    network = "No Network Available"

print("AI Selected Network:", network)