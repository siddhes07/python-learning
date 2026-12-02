
data = "10011101"
generator = "1001"  # x^3 + 1

# Step 1: Append 3 zeros to data
augmented_data = data + "000"

# Step 2: Perform XOR division
dividend = list(map(int, augmented_data))
divisor = list(map(int, generator))

for i in range(len(data)):
    if dividend[i] == 1:
        for j in range(len(divisor)):
            dividend[i + j] ^= divisor[j]

# Step 3: Get CRC remainder
remainder = "".join(map(str, dividend[-3:]))

# Step 4: Generate transmitted string
transmitted = data + remainder

print("CRC Remainder:", remainder)
print("Transmitted String:", transmitted)

# Step 5: Invert the third bit
received = list(transmitted)
received[2] = "1" if received[2] == "0" else "0"
received = "".join(received)

print("Error Received:", received)

# Step 6: Check error using CRC
check = list(map(int, received))

for i in range(len(data)):
    if check[i] == 1:
        for j in range(len(divisor)):
            check[i + j] ^= divisor[j]

error_remainder = "".join(map(str, check[-3:]))

print("Error Check Remainder:", error_remainder)

if error_remainder == "000":
    print("No Error Detected")
else:
    print("Error Detected")
