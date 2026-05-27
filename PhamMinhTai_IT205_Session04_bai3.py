print("NHAP SO LUONG HOA DON TRONG CA: ", end="")
num_bills = int(input())

max_bill = 0
min_bill = None

for i in range(1, num_bills + 1):
    bill_value = int(input(f"Nhap gia tri hoa don thu {i}: "))
    
    if bill_value > max_bill:
        max_bill = bill_value
    
    if min_bill is None or bill_value < min_bill:
        min_bill = bill_value

print("--- KET QUA KIEM TOAN CA RIKKEI STORE ---")
print(f"Hoa don co gia tri cao nhat: {max_bill} VND")
print(f"Hoa don co gia tri thap nhat: {min_bill} VND")