import MarvellousNum
print("Enter size of list:")
size=int(input())
Marks=[]

print("Enter elements:")
for i in range(size):
    no=int(input())
    Marks.append(no)
   
ret=MarvellousNum.ListPrime(Marks)
print("Addition of prime number  is:",ret)


