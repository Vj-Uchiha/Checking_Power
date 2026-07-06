Number = int(input("Enter the number: "))
Power = int(input("Enter the power: "))

Answer = 1

for i in range(Power):
    Answer = Answer * Number

print("Answer =", Answer)