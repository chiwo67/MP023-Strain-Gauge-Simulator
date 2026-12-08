gauge_factor = float(input("Enter the gauge factor: "))
supply_voltage = float(input("Enter the supply voltage: "))
applied_microstrain= float(input("Enter the applied microstrain: "))
strain_limit = float(input("Enter the strain limit: "))

if gauge_factor > 0 and supply_voltage > 0 and strain_limit > 0:
    print("Valid values entered.")
    bridge_output_voltage = (gauge_factor * supply_voltage * applied_microstrain *10**-3) / 4
    print(f"The bridge output voltage is: {bridge_output_voltage:.3f} mV")
    if abs(applied_microstrain) > strain_limit:
        print("Warning: The applied microstrain exceeds the strain limit!")
         else:
         print("The applied microstrain is within the strain limit.")
else:
    print("Please enter valid values for all parameters.")