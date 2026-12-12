
#EXPENSE TRACKING APP
expenses=[]

def addExpenses():
 food=float(input("enter food expense: "))
 clothing=float(input("enter clothing expense: "))
 grocery=float (input("enter grocery expense: "))
 bills=float (input("enter bills expense: "))
 rent=float(input("enter rent expense: "))

 expenses.append(food)
 expenses.append(clothing)
 expenses.append(grocery)
 expenses.append( bills)
 expenses.append(rent)

def displayExpenses ( expenses):
  #for el in expenses:
      if  len(expenses)>0 :
       
          null_dict={}
          null_dict["food"]=expenses[0]
          null_dict["clothing"]=expenses[1]
          null_dict["grocery"]=expenses[2]
          null_dict["bills"]=expenses[3]
          null_dict["rent"]=expenses[4]

          print (null_dict)

      else:
          print("expenses are not addes")


def calTotalExpenses( expenses):
      totalExpenses=0

      if  len(expenses)>0 :

        for el in expenses:
        #if(expenses not empty()):
        
          totalExpenses+=el
        print ("totalExpenses: ",totalExpenses)

while True:

   print("1. addExpenses")
   print("2. displayExpenses")
   print("3. calTotalExpenses")

   print("4. exitprogram")

   choice=int(input("enter a number :"))

   if choice==1:
      addExpenses()
   elif  choice==2:
      displayExpenses(expenses)
   elif  choice==3:
      calTotalExpenses(expenses)

   elif choice==4:
       print("program Terminated")
       break 


   else:
      print("choice is invalid")


   
