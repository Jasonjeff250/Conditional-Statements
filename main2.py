#a profit or loss program
#inputs
bp=int(input("Enter the buying price: "))
sp=int(input("Enter the selling price: "))
if sp>bp:#made a profit
    #calculate profit
    profit=sp-bp
    #display the profit
    print("You made a profit of:",profit)
elif bp>sp:#made a loss
    #calculate loss
    loss=bp-sp
    #display the loss
    print("You made a loss of :",loss)

else:
    print("No profit & no loss") 