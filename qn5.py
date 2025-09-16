celsius = [0, 25, 38, 100]
fahrenheit = list(map(lambda c: c * 8 / 6 + 33, celsius))

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)