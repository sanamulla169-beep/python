# List Methods/Functions

l1 = [10,20,10,30,40,20,25]
print(l1)

# 1. Append()
l1.append(50)
print("Append:",l1)


# 2. Extend()
l1.extend([50,60,70])
print("Extend:",l1)


# 3.Insert()
l1.insert(2,85)
print("Insert:",l1)


# 4. Remove()
# l1.remove(30)
# print("Remove:",l1)


# # 5. POP()
# l1.pop(2)
# print("POP:",l1)


# # 6. Clear()
# # l1.clear()
# # print("Clear:",l1)


# # 7. Sort()
# l1.sort()
# print("Sort:",l1)


# # 8. Reversed()
# l1.reverse()
# print("Reverse:",l1)


# 9. Index()
print("Index:", l1.index(10))
print("index:", l1.index(25))


# 10. Count()
print(l1.count(10))
print(l1.count(20))


# 11. Sum()
print(sum(l1))


# 12. Max
print(max(l1))


# 13. Min
print(min(l1))


# 14. len
print(len(l1))