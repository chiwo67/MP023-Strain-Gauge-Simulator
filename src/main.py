gauge_factor = float(input("Enter the gauge factor: "))
supply_voltage = float(input("Enter the supply voltage: "))
applied_microstrain= float(input("Enter the applied microstrain: "))
strain_limit = float(input("Enter the strain limit: "))

if gauge_factor == 0 and supply_voltage == 0 and applied_microstrain == 0 and strain_limit == 0:
    print("Please enter valid values for all parameters.")
else:
    print("Valid values entered.")