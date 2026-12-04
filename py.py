# total = 0
# dozer = [112, 12, 23, 13, 21, 23, 23, 13, 45, 10]
# while total <= len(dozer):
#     if dozer[total] % 2 == 0:
#         print(dozer[total])
#         total += 1
#     else:
#         total += 1


dozer = []
total = 0
intik = int(input("введите число"))
while intik != 0:
    dozer.append(intik)
    intik = int(input("введите число"))

while total < len(dozer):
    if dozer[total] % 2 == 0:
        print(dozer[total])
        total += 1
    else:
        total += 1