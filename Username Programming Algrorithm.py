def createUsername(ulist):
    check = True
    while check == True:
        global fName
        global sName
        global num
        global username
        fName = input("Enter First Name: ")
        sName = input("Enter Surname: ")
        num = 1
        username = sName + fName[0] + str(num)
        if username in ulist:
            num = num + 1
            print("Username is not unique")
            print("Try again")
            
            
        
        
        else:
            return "True"
            print("Username is unique")
            check == False
        
            


        
    



existingUsers = ["BanksR1" ,"BanksR2" ,"HuntJ1"]
print(createUsername(existingUsers))

