### MP023 - Strain-Gauge Bridge Measurement Simulator

Author: RYAN CHIWO OLUOCH
Registration Number:FEE3/151896/2026
Course:ELECTRICAL ENGINEERING

1. PROJECT DESCRIPTION
  This is a Simulator that shows how relatonship between sstain and output voltage.It may experienc microstrain which is converted to bridge output voltage and the vice versa. 
  It detects overloads that may have occured .It also calculates statistsics and plotiing strain against time
2. SOFTWARE REQUIREMENTS
 - Python 3.15.3 (tested version)
 - Matplotlib 3.11.2
 - CSV module (included with Python)

 Install Matplotlib using:

 python -m pip install matplotlib
3. PROJECT FILES
    src/main.py	
    data/constants.csv	
    data/readings.csv	
    data/results.csv	
    strain.png	Exported graph
    README.txt
4. HOW TO RUN THE PROGRAM
    1. Install Python and Matplotlib.
    2. Extract the project folder.
    3. Open a terminal in the project folder.
    4. Run the following command:

    python src/main.py

    5. Select forward or backward mode.
    6. Enter the requested numerical value.
    7. Close the graph window to view the summary statistics.
5. INPUTS AND OUTPUTS
    - Gauge factor — dimensionless.Use positve values
    - Supply voltage — volts.Use positve values
    - Strain limit — microstrain.Use positve values
    - Bridge voltage — millivolts.
    - Time — seconds.

     The results file records time, voltage, calculated microstrain and an
    overload flag. The flag is true when absolute strain exceeds the limit.
    The summary gives minimum, maximum, mean, reading count and overload count.
    6. EXAMPLE USAGE
    Forward mode:
        Input: 500 microstrain
        Output: 1.25 mV

    Backward mode:
        Input: 2.50 mV
        Output: 1000 microstrain
7. LIMITATIONS
It uses small values which make it incaapable of large valus of strain.
It is assumed to work in perfect conditions where environmental factors such as temperature are ignored
It overwrites previous results stored in the csv file