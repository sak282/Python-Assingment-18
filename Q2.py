
def Maximum(Data):
    max=Data[0]
    for i in Data:


        if i > max:
            max=i
    return max
    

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

    ret=Maximum(Marks)
    print("Maximum number  is:",ret)

if __name__=="__main__":
    main()

