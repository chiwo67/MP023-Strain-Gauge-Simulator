def validate_inputs(gauge_factor, supply_voltage, strain_limit):
    if gauge_factor > 0 and supply_voltage > 0 and strain_limit > 0:
        return True
    else:
        return False



def forward_voltage_calculation(gauge_factor, supply_voltage, applied_microstrain):
    check_overload(applied_microstrain, strain_limit)
    return (gauge_factor * supply_voltage * applied_microstrain * 10**-3) / 4

def backward_voltage_calculation(gauge_factor, supply_voltage, bridge_voltage):
    check_overload(applied_microstrain, strain_limit)
    return (4000 *  bridge_voltage ) / (gauge_factor * supply_voltage)  

gauge_factor = float(input("Enter the gauge factor: "))
supply_voltage = float(input("Enter the supply voltage: "))
strain_limit = float(input("Enter the strain limit: "))



if validate_inputs(gauge_factor, supply_voltage, strain_limit) == True:
    print("Inputs are valid.")
else:
    print("Invalid inputs. Please enter positive values for gauge factor, supply voltage, and strain limit.")
    exit() 
validate_inputs(gauge_factor, supply_voltage, strain_limit)
mode = input("Enter the mode (forward/backward): ").lower().strip() 



if mode == "forward": 
     applied_microstrain= float(input("Enter the applied microstrain: "))
     forward_voltage = forward_voltage_calculation(gauge_factor, supply_voltage, applied_microstrain)
     print(f"Forward voltage: {forward_voltage}")
elif mode == "backward":
     bridge_voltage = float(input("Enter the bridge voltage: "))
     backward_voltage = backward_voltage_calculation(gauge_factor, supply_voltage, bridge_voltage)
     print(f"Backward voltage: {backward_voltage}")

def check_overload(microstrain, strain_limit):
    if abs(microstrain) > strain_limit:
        print("Warning: Applied microstrain exceeds the strain limit!")
    else:
        print("Applied microstrain is within the strain limit.")


check_overload(applied_microstrain, strain_limit)
