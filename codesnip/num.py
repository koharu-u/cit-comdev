sum = 0
even = 0
odd = 0
nl = int(input("N input of loops -> "))

if nl <= 0:
    exit()

for n_loop in range(0,nl):
    num = int(input(f"Number (loop {n_loop + 1}) ->"))
    sum = sum + num
    if(num % 2):
        even += 1
    else:
        odd += 1

print(f"Sum -> {sum}")
print(f"Even count -> {even}")
print(f"Odd count -> {odd}")

