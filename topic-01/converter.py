def km_to_miles(km):
    miles = km * 0.621371
    return miles

def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def kilograms_to_pounds(kg):
    lb = kg * 2.20462
    return lb

while True:
    print("Which operation do you want to perform?")
    print("1. Kilometers to miles.")
    print("2. Celsius to fahrenheit.")
    print("3. Kilograms to pounds.")
    print("4. Exit.")
    choice = input("Choice: ")

    if choice == "1":
        try:
            km = float(input("Enter distance in kilometers: "))
            if km < 0:
                print("Distance cannot be negative!")
            else:
                print(f"Distance in miles: {km_to_miles(km):.2f}")
        except ValueError:
            print("Invalid input! Please enter a number.")
    elif choice == "2":
        try:
            celsius = float(input("Enter temperature in celsius: "))
            print(f"Temperature in fahrenheit: {celsius_to_fahrenheit(celsius):.2f}")
        except ValueError:
            print("Invalid input! Please enter a number.")
    elif choice == "3":
        try:
            kg = float(input("Enter weight in kilograms: "))
            if kg < 0:
                print("Distance cannot be negative!")
            else:
                print(f"Weight in pounds: {kilograms_to_pounds(kg):.2f}")
        except ValueError:
            print("Invalid input! Please enter a number.")
    elif choice == "4":
        break
    else:
        print("Invalid choice!")