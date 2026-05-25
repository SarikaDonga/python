print("Welcome to the pattern  Generator and Number Analyzer!")
while True:
    print("\nSelect an Option:")
    print("Generate a Pattern")
    print("Analyze a Range of Numbers")
    print("Exit")
    no=int(input("Enter Your Choice:"))

    if no==1:
        n=int(input("Enter the number of rows for the pattern:"))
        if n<=0:
            print("Invalid Input ! Rows must be positive:")
            continue
        print("Pattern:")
        for i in range(1,6):
            n=" "
            for j in range(1,i+1):
                n=n+"* "
            print(n)  
        
    elif no==2:
        sum=0
        s=int(input("Enter Start Range:"))
        e=int(input("Enter End Range:"))
        for i in range(s,e+1):
            if i % 2==0:
                print(f'Number {i} is Even')
            else:
                print(f'Number {i} is Odd')
            sum+=i
        print(f'Sum of All numbers from {s} to {e} is:{sum}') 
    elif no==3:
        print("Existing the Program. Goodbye!")
        break

    else:
        print("Invalid Choice! Please select 1,2 or 3.")

            

