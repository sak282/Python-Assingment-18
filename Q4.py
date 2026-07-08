
def Search(Data,value):
    count=0
    for i in Data:
        if(i==value):
            count=count+1
        return count

    

def main():
    Marks=[]
    print("Enter size of list:")
    size=int(input())

    print("Enter elements:")
    for i in range(size):
        Marks.append(int(input()))

    print("enter elment to search")
    no=int(input())

    
   
    ret=Search(Marks,no)
    print("Frequency of  number  is:",ret)

if __name__=="__main__":
    main()

