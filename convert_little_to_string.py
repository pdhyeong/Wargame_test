import sys

if len(sys.argv) > 1:
    bytes_data = sys.argv[1]
else:
    text = input("Please Enter String Value")
    exit(0)

converted_text = bytes.fromhex(bytes_data).decode('utf-8')
original_text = converted_text[::-1]

print(f"Little Endian: {bytes_data}")
print(f"Original String: {original_text}")