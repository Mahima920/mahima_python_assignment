nums = [10, 12, 25, 40, 51, 30]  

for n in nums:
    if n > 50:
        break
    if n % 5 == 0:
        continue
    print(n)
