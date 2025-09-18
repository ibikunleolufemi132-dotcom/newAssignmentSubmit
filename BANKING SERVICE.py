def bankingservice():
 while True:
  accountNumber = 1234567890
  accountBalance = 30000
  try:
   accountType = input("Enter the type of account you use: ")
   print(end=" ")
 ##################################################################
   inputed = input("ENTER USERNAME: ")
 ##################################################################
   print("################### WELCOME TO PYTHON BANK ###########")
   print("(a)DEPOSIT MONEY \n(b)WITHDRAW CASH \n(c)CHECK ACCOUNT DETAILS\n(d)CREATE A PYTHON ACCOUNT")
   print(end=" ")
   input1 = input("ENTER (a, b or c) to continue: ").lower()
  ####################################################################
   if input1 == "a":
        print("$$$$$$$$$$$$$4 DEPOSIT MONEY $$$$$$$$$$$$$$$$$$$$$$")
        input1a = int(input("Enter accountNumber: "))
        if input1a == accountNumber:
            input1ai = float(input("Enter amount: "))
            depositedAccbal = input1ai + accountBalance
            print(end=" ")
            print(f"SUCCESS! THE SUM OF ${input1ai:2f} HAS BEEN \nDEPOSITED INTO {inputed}'S {accountType}; \nTHE CURRENT AMOUNT IS: ${depositedAccbal :2f}")
            print("$$$$$$$$$THANK YOU AND COME AGAIN$$$$$$$$")
            print(end=" ")
        else:
            print("INVALID ACCOUNT NUMBER")
  #####################################################################
   elif input1 == "b":
        print("##################################")
        print("$$$$$$$$$ WITHDRAW CASH $$$$$$$$$$$$")
        print("##################################")       

  
        Account = int(input("Enter your account number: "))
        account = accountNumber
        accountBalance = accountBalance
        print(input("PLEASE SLIDE IN YOUR WITHDRAWAL CARD"))
        withdrawal = float(input("How much would you like to withdraw?: "))
        totalBalance = float(accountBalance - withdrawal)
        statement = "Your account balance is:"


        if Account < account and Account > account:
           print("Invalid account number") 

        elif withdrawal <= accountBalance and Account == account:
         print(f"Succesful withdrawal \n {statement} \n ${totalBalance}")

        elif withdrawal >= accountBalance:
         print(f"Insufficient fund....")    

        else:
         print("Unsuccesfull withdrawal \n Invalid account")

        print("################################################")
        print("     THANK YOU AND COME BACK     \n ############################################")
 ############################################################################
   elif input1 == "c":
       inputone = input("Enter your name: ")
       int(input("Enter account number: "))
       print(f"Hello Mr.{inputone} \nYour account balance is: ${accountBalance} \nYou are currently using a {accountType}  \n########## THANK YOU AND COME AGAIN ##################")
  ##############################################################################
   else:
    print("INVALID INPUT!!!!")
   
  except:
   print("INVALID INPUT")
  break