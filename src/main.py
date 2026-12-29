import csv
from statistics import mode
from typing import overload
import matplotlib.pyplot as plt
def plot_graph(time_values, strain_values, strain_limit):
    """Plots strain against time with overload limits."""
    plt.plot(time_values, strain_values, marker="o", label="Strain")
    plt.xlabel("Time (s)")
    plt.ylabel("Strain (με)")
    plt.title("Strain vs. Time")
    plt.axhline(y=strain_limit, color="red", linestyle="--", label="Upper limit")
    plt.axhline(y=-strain_limit, color="red", linestyle="--", label="Lower limit")
    plt.grid(True)
    plt.legend()
    plt.show()
def validate_inputs(gauge_factor, supply_voltage, strain_limit):
    """Check whether all three input parameters are positive."""    
    if gauge_factor > 0 and supply_voltage > 0 and strain_limit > 0:
        return True
    else:
        return False
def get_valid_number(prompt):
    """Request numerical input until a valid float is entered."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input. Please enter a number.")

def forward_voltage_calculation(gauge_factor, supply_voltage, applied_microstrain):
    """Converts microstrain into bridge voltage in mV."""
    return (gauge_factor * supply_voltage * applied_microstrain * 10**-3) / 4

def backward_voltage_calculation(gauge_factor, supply_voltage, bridge_voltage):
    """Converts bridge voltage into microstrain."""
    return (4000 *  bridge_voltage ) / (gauge_factor * supply_voltage)  
def check_overload(microstrain, strain_limit):
    """Check whether the absolute strain exceeds the limit."""
    if abs(microstrain) > strain_limit:
        print("Warning: Applied microstrain exceeds the strain limit!")
        return True
    else:
        print("Applied microstrain is within the strain limit.")
        return False
# def read_parameters(filename):
#     with open(filename, 'r', newline="") as file:
#         csv_reader = csv.DictReader(file)
#         row = next(csv_reader)

#         gauge_factor = float(row["gauge_factor"])
#         supply_voltage = float(row["supply_voltage"])
#         strain_limit = float(row["strain_limit"])

#         return gauge_factor, supply_voltage, strain_limit 








def reader(filename, gauge_factor, supply_voltage, strain_limit):
    """Reads and processes data from a CSV file."""
    
    time_values = []
    strain_values = []
    total_overload = 0
    try:
        with open(filename, 'r', newline="") as file,\
            open('data/results.csv', 'w', newline="") as output_file:
            header = ['time_s', 'bridge_voltage_mv', 'calculated_microstrain', 'overload']
            writer = csv.DictWriter(output_file, fieldnames=header)
            writer.writeheader()
        
            csv_reader = csv.DictReader(file)
           

            required_columns = ['time_s', 'bridge_voltage_mv']

            if not csv_reader.fieldnames:
                print("Error: CSV file is empty.")
                return

            for column in required_columns:
                if column not in csv_reader.fieldnames:
                    print(f"Error: Missing column {column}")
                    return

                
            for row in csv_reader:
                try:
                    time = float(row['time_s'])
                    bridge_voltage = float(row['bridge_voltage_mv'])
                except (ValueError, TypeError):
                    print(f"Invalid value in row: {row}")
                    continue

            

                print(f"Time: {time}, Bridge Voltage: {bridge_voltage}")
                calculated_microstrain = backward_voltage_calculation(gauge_factor, supply_voltage, bridge_voltage)
                print(f"Calculated Microstrain: {calculated_microstrain}")
                overload_check = check_overload(calculated_microstrain, strain_limit)
                if overload_check:
                    total_overload += 1
                time_values.append(time)
                strain_values.append(calculated_microstrain)
                writer.writerow({'time_s': time, 'bridge_voltage_mv': bridge_voltage, 'calculated_microstrain': calculated_microstrain, 'overload': overload_check})
             
    
    except FileNotFoundError:
        print("Error: Data file not found.")
        return None

    if not strain_values or not time_values:
        print("Error: No valid readings found.")
        return

    plot_graph(time_values, strain_values, strain_limit)

    min_strain = min(strain_values)
    max_strain = max(strain_values)
    average_strain = sum(strain_values) / len(strain_values)
    total_readings = len(strain_values)
    print(f"Minimum strain: {min_strain}")
    print(f"Maximum strain: {max_strain}")
    print(f"Average strain: {average_strain}")
    print(f"Total readings: {total_readings}")
    print(f"Total overload events: {total_overload}")
    




def main():
    """Main function to execute the program."""
    def read_parameters(filename):
        """Read and converts parameters from a CSV file."""
        try:
            with open(filename, 'r', newline="") as file:
                csv_reader = csv.DictReader(file)
                row = next(csv_reader)

                gauge_factor = float(row["gauge_factor"])
                supply_voltage = float(row["supply_voltage"])
                strain_limit = float(row["strain_limit"])

                return gauge_factor, supply_voltage, strain_limit

        except FileNotFoundError:
            print("Error: Parameters file not found.")
            return None

        except ValueError:
            print("Error: Invalid value in parameters file.")
            return None

        except KeyError:
            print("Error: Missing parameter in parameters file.")
            return None

        except StopIteration:
            print("Error: Parameters file is empty.")
            return None

        except TypeError:
            print("Error: Invalid type in parameters file.")
            return None
        
    parameters = read_parameters('data/constants.csv')
    
    if parameters is None:
        print("Error: Unable to read parameters. Please check the constants.csv file.")
        exit()
    
    
    gauge_factor, supply_voltage, strain_limit = parameters

    if validate_inputs(gauge_factor, supply_voltage, strain_limit) == True:
        print("Inputs are valid.")
    else:
        print("Invalid inputs. Please enter positive values for gauge factor, supply voltage, and strain limit.")
        exit() 

    validate_inputs(gauge_factor, supply_voltage, strain_limit)
 

    while True:
        mode = input("Enter the mode (forward/backward): ").lower().strip()

        if mode in ["forward", "backward"]:
            break
        else:
            print("Invalid mode. Please enter forward or backward.")

    if mode == "forward": 
        applied_microstrain= get_valid_number("Enter the applied microstrain: ")
        forward_voltage = forward_voltage_calculation(gauge_factor, supply_voltage, applied_microstrain)
        print(f"Forward voltage: {forward_voltage}")
        check_overload(applied_microstrain, strain_limit)
    elif mode == "backward":
        bridge_voltage = get_valid_number("Enter the bridge voltage: ")

        calculated_microstrain = backward_voltage_calculation(gauge_factor, supply_voltage, bridge_voltage)
        print(f"Calculated microstrain: {calculated_microstrain}")
        check_overload(calculated_microstrain, strain_limit)
    reader('data/readings.csv', gauge_factor, supply_voltage, strain_limit)


if __name__ == "__main__":
    main()