print(f"1 - ADD\n2 - SUBTRACT\n3 - MULTIPLY\n4 - DIVIDE")
opt=int(input("Choose an operation: "))
res=0

if (opt in [1,2,3,4]):
    n1=int(input("Enter the first number :- "))
    n2=int(input("Enter the second number :- "))
    if(opt == 1):
        res= n1 + n2
    elif(opt== 2):
        res=n1 - n2
    elif(opt == 3):
        res=n1 * n2        
    elif(opt == 4):
        res=n1 / n2
else:
    print("INVALID OPERATION ENTERED")        
print("The result of the operation is {}".format(res))   