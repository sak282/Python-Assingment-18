def Summation(Data):
    Sum=0

    for no in Data:
        Sum=Sum+no

    return Sum

def main():
    Marks=[]
    
    print("Enter 5 marks:")
    no=int(input())
    Marks.append(no)
    no=int(input())
    Marks.append(no)
    no=int(input())
    Marks.append(no)
    no=int(input())
    Marks.append(no)
    no=int(input())
    Marks.append(no)
    ret=Summation(Marks)
    print("addition is:",ret)

if __name__=="__main__":
    main()

