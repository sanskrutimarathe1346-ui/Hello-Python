def bits_mega(bits):
    megabytes=bits/(8*10**6)
    return megabytes

def bits_giga(bits):
    gigabytes=bits/(8*10**9)
    return gigabytes

def bits_tera(bits):
    terabytes=bits/(8*10**12)
    return terabytes

bits=int(input("Enter bits="))
print("Megabytes=",bits_mega(bits))
print("Gigabytes=",bits_giga(bits))
print("Terabytes=",bits_tera(bits))



