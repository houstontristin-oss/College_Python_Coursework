"""
Tristin Houston
thousto2@uvm.edu
temp_table.py

This program first defines int f_to_c(f) to store the calculation for celsius from fahrenheit.
The user is then prompted to enter an input for fahrenheit.
The program then calculates the nearest three inputs for fahrenheit and celsius
"""

def f_to_c(f):
    celsius = (f - 32) * 5/9
    return celsius

def main():
    fahrenheit = float(input("Enter temperature in degrees F: "))

    celsius_values = [f_to_c(fahrenheit - 10), f_to_c(fahrenheit), f_to_c(fahrenheit + 10)]
    fahrenheit_values = [fahrenheit -10, fahrenheit, fahrenheit +10]
    
    print(f"Fahrenheit    Celsius")
    for fahrenheit, celsius in zip(fahrenheit_values, celsius_values):
        print(f"{fahrenheit:10.1f}    {celsius:6.1f}")

if __name__ == "__main__":

main()
                       