gauge_factor = float(input("Enter the gauge factor: "))
supply_voltage = float(input("Enter the supply voltage: "))
applied_microstrain= float(input("Enter the applied microstrain: "))
strain_limit = float(input("Enter the strain limit: "))
forward_voltage = (gauge_factor * supply_voltage * applied_microstrain * 10**-3) / 4
backward_voltage =()
def validate_inputs(gauge_factor, supply_voltage, strain_limit):
    if gauge_factor > 0 and supply_voltage > 0 and strain_limit > 0:
        return True
    else:
        return False

if validate_inputs(gauge_factor, supply_voltage, strain_limit) == True:
    print("Inputs are valid.")
else:
    print("Invalid inputs. Please enter positive values for gauge factor, supply voltage, and strain limit.")