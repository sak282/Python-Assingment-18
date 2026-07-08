def Chkprime(num):
    count=0
    for i in range(1,num+1):
        if num%i==0:
            count=count+1
    if count==2:
        return True
    else:
        return False
    

def ListPrime(arr):
    sum=0
    for i in arr:
        if Chkprime(i):
            sum=sum+i
    return sum