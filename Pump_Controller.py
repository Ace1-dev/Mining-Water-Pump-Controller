mine_name="Ubuntu Platinum Mine"
pump_name="Water Pump Controller Simulation"

#Initial Values
water_level = float(input("Enter water level (%): "))
pump_state= "OFF"

print("mine:", mine_name)
print("pump:", pump_name)
print("====Water Pump Control System====")
print("water level:", water_level, "%")
print("Previous Pump State:", pump_state)

#Control Logic
if water_level <25:
    pump_state= "ON"

elif water_level >=85:
    pump_state= "OFF"

else:
    pump_state=pump_state

#Display Current Pump State
print("Current Pump State:", pump_state)
