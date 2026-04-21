import math

print("would you like to:")
print("(-1): Exit")
print("(0): Convert Temperature units")

input_valid = False
in_calc = True

while input_valid == False:
    mode = input("Please input which mode you choose: ")
    if mode.isalpha() or int(mode) < -2:
        print("Input invalid, please input again!")
    else:
        input_valid = True

mode = int(mode)

while in_calc == True:
    if mode == -1:
        exit()
    elif mode == 0:
        Temperature = float(input("Please input the value of temperature needed for converting: "))
        temp_unit = input("Please input  the unit of the temperature! (Celcius/ Fahrenheit / Kelvin")
        unit_to_change = input("Which unit would you like to change to? ")
        if unit_to_change == "Celcius" or unit_to_change == "celcius":
            if temp_unit == "Fahrenheit" or "fahrenheit":
                Temperature = Temperature * 1.8 + 32
                print(f"The Temperature in {unit_to_change} is {temp_unit} °F")
                in_calc = False
            elif temp_unit == "Kelvin" or "kelvin":
                Temperature += 273.15
            else:
                print("Input_invalid!")
        elif