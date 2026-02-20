length_distance = ["mm", "cm", "m", "km"]
mass_weight = ["mg", "g", "kg", "t"]
temperature = ["k", "c", "f", "r", "de", "n"]
volume_capacity = ["ml", "cl", "l", "m3", "nl"]
digital_storage = ["bt", "b", "kb", "mb", "gb", "tb"]

# conversion rate
length_to_m = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1,
    "km": 1000
}

mass_to_kg = {
    "mg": 0.000001,
    "g": 0.001,
    "kg": 1,
    "t": 1000
}

volume_to_L = {
    "nl": 0.000000001,
    "ml": 0.001,
    "cl": 0.01,
    "l": 1,
    "m3": 1000
}

storage_to_B = {
    "bt": 0.125,
    "b": 1,
    "kb": 1024,
    "mb": 1048576,
    "gb": 1073741824,
    "tb": 1099511627776
}

unit_group = [length_distance,mass_weight,temperature,volume_capacity,digital_storage]

print("="*40)
print("low budget unit converter 1.0")
print('''
type 1 for length
type 2 for mass
type 3 for temperature
type 4 for volume
type 5 for digital storage
''')
print("="*40)

def ask_unit_group():
    while True:
        try:
            unit_group_choice = int(input("enter number here: "))
            if unit_group_choice in [1,2,3,4,5]:
                return unit_group_choice
            else: 
                print("please enter valid number.")
        except ValueError:
            print("invalid input. please try again.")

def choice_mapping(choose):
    if choose == 1:
        selection = unit_group[0]
        first_si_unit = input("please enter main unit (mm, cm, m, km): ").lower()
        second_si_unit = input("please enter unit to convert to (mm, cm, m, km): ").lower()
        return  selection, first_si_unit, second_si_unit
    elif choose == 2:
        selection = unit_group[1]
        first_si_unit = input("please enter main unit (mg, g, kg, t): ").lower()
        second_si_unit = input("please enter unit to convert to (mg, g, kg, t): ").lower()
        return  selection, first_si_unit, second_si_unit
    elif choose == 3:
        selection = unit_group[2]
        first_si_unit = input("please enter main unit (K, C, F, R, De, N): ").lower()
        second_si_unit = input("please enter unit to convert to (K, C, F, R, De, N): ").lower()
        return  selection, first_si_unit, second_si_unit
    elif choose == 4:
        selection = unit_group[3]
        first_si_unit = input("please enter main unit (mL, cL, L, m3, nL): ").lower()
        second_si_unit = input("please enter unit to convert to (mL, cL, L, m3, nL): ").lower()
        return  selection, first_si_unit, second_si_unit
    elif choose == 5:
        selection = unit_group[4]
        first_si_unit = input("please enter main unit (bt, B, KB, MB, GB, TB): ").lower()
        second_si_unit = input("please enter unit to convert to (bt, B, KB, MB, GB, TB): ").lower()
        return  selection, first_si_unit, second_si_unit

def number_to_convert(input_here):
    if input_here[1] not in input_here[0] or input_here[2] not in input_here[0]:
        print("si unit not in selection. try again")
        return None
    while True:
        try:
            enter_number = float(input("enter figure to convert: "))
            return enter_number
        except ValueError:
            print("invalid input. enter again.") 

def main_converter_engine(value, first_si, second_si):
    if first_si in length_to_m and second_si in length_to_m:
        base_value = value * length_to_m[first_si]
        result = base_value / length_to_m[second_si]
        return result

    elif first_si in mass_to_kg and second_si in mass_to_kg:
        base_value = value * mass_to_kg[first_si]
        result = base_value / mass_to_kg[second_si]
        return result

    elif first_si in volume_to_L and second_si in volume_to_L:
        base_value = value * volume_to_L[first_si]
        result = base_value / volume_to_L[second_si]
        return result

    elif first_si in storage_to_B and second_si in storage_to_B:
        base_value = value * storage_to_B[first_si]
        result = base_value / storage_to_B[second_si]
        return result

    elif first_si in ["k", "c", "f", "r", "de", "n"] and second_si in ["k", "c", "f", "r", "de", "n"]:
        # Convert everything to Kelvin first, then to target
        if first_si == "k":   kelvin = value
        elif first_si == "c": kelvin = value + 273.15
        elif first_si == "f": kelvin = (value + 459.67) * 5/9
        elif first_si == "r": kelvin = value * 5/9
        elif first_si == "de": kelvin = 373.15 - value * 2/3
        elif first_si == "n": kelvin = value * 100/33 + 273.15

        if second_si == "k":   result = kelvin
        elif second_si == "c": result = kelvin - 273.15
        elif second_si == "f": result = kelvin * 9/5 - 459.67
        elif second_si == "r": result = kelvin * 9/5
        elif second_si == "de": result = (373.15 - kelvin) * 3/2
        elif second_si == "n": result = (kelvin - 273.15) * 33/100

        return result


    else:
        print("Invalid units or you're trying to convert across different categories")


while True:
      
    what_unit_group = ask_unit_group()

    si_unit_select = choice_mapping(what_unit_group)

    save_value = number_to_convert(si_unit_select)

    final_conversion = main_converter_engine(save_value,si_unit_select[1],si_unit_select[2])

    print(f"{save_value} {si_unit_select[1]} converts to {final_conversion} {si_unit_select[2]}")

    continue_conversion = input("do you wish to continue? (y/n) ").lower()

    if continue_conversion == "y":
        continue
    else:
        break
