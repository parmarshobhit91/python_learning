# f = open("demofile.txt", "rt")
# print(f.readline())
# f.close()

# with open("demofile.txt", "rt") as f:
#     count = 1
#     for x in f:
#         count += 1
#         print(x)
#     print(count)

f = open("demofile.txt", "rt")
lines = f.readlines()
print(lines)
print(type(lines))
f.close()