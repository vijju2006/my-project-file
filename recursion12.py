def gcd(a,b):
    if b==0:
        return a
    return gcd(b, a % b)
a=int(input("enter first number:"))
b=int(input("enter second number:"))
lcm=(a * b) // gcd(a,b)
print("LCM=",lcm)