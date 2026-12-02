def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

print(celsius_to_fahrenheit(0))
print(celsius_to_fahrenheit(25))
print(celsius_to_fahrenheit(-40))

c1 = int(input("Enter first Celsius value: "))
c2 = int(input("Enter second Celsius value: "))
c3 = int(input("Enter third Celsius value: "))

print("Fahrenheit:", celsius_to_fahrenheit(c1))
print("Fahrenheit:", celsius_to_fahrenheit(c2))
print("Fahrenheit:", celsius_to_fahrenheit(c3))