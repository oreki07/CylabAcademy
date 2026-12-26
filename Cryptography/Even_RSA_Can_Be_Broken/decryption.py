print("DECRYPTION SCRIPT STARTED!")

from Crypto.Util.number import long_to_bytes, inverse

p = 11431442919893665894011998947870138983159757988600192920806931644595235271575136597277454723362345406866081321122155707586900201916734982890451476624364337

q = 2
e = 65537

# RSA modulus
N = p * q

# Euler's totient
phi = (p - 1) * (q - 1)

# Private key
d = inverse(e, phi)

encrypted_message = 14298468572018632449910201099750203769205462089048965235692125050630743115059828049243348659629315474300364882121683256189477671336211912657418633698322457

print("N:", N)
print("Ciphertext smaller than N:", encrypted_message < N)

# Decryption
decrypted_message = pow(encrypted_message, d, N)

# Convert to bytes
plaintext = long_to_bytes(decrypted_message)

print("Decrypted integer:", decrypted_message)
print("Decrypted bytes:", plaintext)

try:
    print("FLAG:", plaintext.decode("utf-8"))
except UnicodeDecodeError:
    print("Decryption produced non-UTF-8 bytes.")
