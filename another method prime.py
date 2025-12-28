def primenumber(n):
    if n<=1:
        return "not  prime number"
    sqrt=int(n**0.5)
    for i in range(1,sqrt+1):
        if n%i==0:
            return "not  prime number"
    return " not a prime number"
n=int(input())
print(primenumber(n))
    
    
    
    
    
    
    