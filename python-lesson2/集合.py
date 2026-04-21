s1= {1,2,3,4,5}
print(s1)
a= s1.pop()
print(a)
print(s1)
s1.add(6)
print(s1)
s1.remove(6)
print(s1)
s1.clear()
print(s1)
s2= {"A","B","C"}
s3= {"B","C","D"}
print(s2.difference(s3))
print(s2.symmetric_difference(s3))
print(s2.union(s3))
print(s2.intersection(s3))
c= set()
print(type(c))