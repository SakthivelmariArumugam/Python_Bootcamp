square=lambda x:x*x 
print(square(5))
maximum=lambda a,b:max(a,b)
print(maximum(50,60))
check=lambda x:"even" if x%2==0 else "odd"
print(check(8))
numbers=[1,2,3,4,50]
result=list(map(lambda x:x*x,numbers))
print(result)
filters=list(filter(lambda x:x%2==0,numbers))
print(filters)
studens=[("Sakthi",22),("Saran",23),("Nova",22),("Vicky",22)]
result=sorted(studens,key=lambda x:x[1])
print(result)