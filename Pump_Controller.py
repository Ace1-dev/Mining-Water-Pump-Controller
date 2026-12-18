mine_name = "Ubuntu Platinum Mine"
pump_name = "Water Pump Controller Simulation"

# Initial values
valid_input = True

try:
    water_level = float(input("Enter water level (%): "))
except ValueError:
    print("Invalid water level.")
    valid_input = False

pump_state = input("Enter previous pump state (ON/OFF): ").strip().upper()

if valid_input and 0 <= water_level <= 100:
    print("Water level accepted.")
else:
    if valid_input:
        print("Invalid water level.")
    valid_input = False

if pump_state in ("ON", "OFF"):
    print("Pump state accepted.")
else:
    print("Invalid pump state.")
    valid_input = False

#Execute Control System Logic
if valid_input:
    print("mine:", mine_name)
    print("pump:", pump_name)
    print("====Water Pump Control System====")
    print("water level:", water_level, "%")
    print("Previous Pump State:", pump_state)

    # Control logic
    if water_level < 25:
        pump_state = "ON"
    elif water_level >= 85:
        pump_state = "OFF"

    # Display current pump state
    print("Current Pump State:", pump_state)
else:
    print("Control decision not executed due to invalid input.")
