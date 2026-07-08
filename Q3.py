
def Minimum(Data):
    min=Data[0]
    for i in Data:


        if i < min:
            min=i
    return min
    

def main():
    Marks=[]
    print("Enter size of list:")
    size=int(input())

    print("Enter elements:")
    for i in range(size):
        Marks.append(int(input()))
   
    ret=Minimum(Marks)
    print("Minimum number  is:",ret)

if __name__=="__main__":
    main()

