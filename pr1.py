set1={100, 20, 45, 80, 70, 50}
set2={30, 55, 70, 60, 32, 100}
set3 = set1.union(set2)
lst = [i for i in set3 if i >= 60]
# s = {lst.append(i) for i in set3 if i >= 60}
print(sum(lst)/len(lst))