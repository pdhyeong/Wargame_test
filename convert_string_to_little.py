import sys

if len(sys.argv) > 1:
    text = sys.argv[1]
else:
    text = input("Please Enter String Value: ")
    if not text:
        exit(0)

padding_size = (8 - (len(text) % 8)) % 8
padded_text = text + ('\x00' * padding_size)

byte_data = padded_text.encode('utf-8')

chunks = [byte_data[i:i+8] for i in range(0, len(byte_data), 8)]
reversed_chunks = [chunk[::-1].hex() for chunk in chunks]

print(f"Original String: {text} (Padded to {len(padded_text)} bytes)")
print("-" * 50)

for i, res in enumerate(reversed_chunks):
    print(f"Stack [RSP+{i*8:02}]: 0x{res}")