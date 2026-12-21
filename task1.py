
a = 10
b = 12.5
c = "Sales Report"
d = [12000, 0, 8500, 15000, -200, 9800]
e = {"sales": 12000, "target": 30000}
f = {10, 20, 30}
g = (100, 200, 300)

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
print(f, type(f))
print(g, type(g))


sales = [12000, 0, 8500, 15000, -200, 9800]

total = 0
target = 30000

for x in sales:
    if x <= 0:
        print("Skipped invalid value", x)
        continue

    total += x
    print("Added", x, "total", total)

    if total > target:
        break

if total > target:
    print("Target reached. Stopped at", total)
elif total == target:
    print("Target reached exactly!")
else:
    print("Target not reached. Total:", total)