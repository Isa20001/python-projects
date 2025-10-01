# By Isabel Barboza. 6/30/2022. Calculate the price of a pizza order.
print('Welcome to Square Pizza')
print('Start your order')

keep_going='y'
quantity=0
totalprice=0

while keep_going=='y':
    T_pricef=0
    size = input('What size pizza do you want? S,M or L: ')

    if size == 'S':
        Sprice = 9.00
    elif size == 'M':
        Sprice = 15.00
    else:
         Sprice = 20.00

    listC=['[1]Crispy thin', '[2]Soft pan', '[3]Extra cheese']
    print('Crust')
    for eachcrust in listC:
         print(eachcrust)
    crust = input('Enter the number of crust you prefer: ')
    if crust == '1':
        Cprice = 2.00
    else:
        Cprice = 2.00

    while keep_going=='y':
        listT=['[1]Pepperoni', '[2]Mushroom', '[3]Bacon', '[4]Ham']
        print('Topping')
        for eachtopping in listT:
         print(eachtopping)
        topping = input('Enter the number of topping you prefer: ')
        if topping == '1':
            T_price = 0.50
        else:
            T_price = 0.50
        T_pricef=T_pricef+T_price
        keep_going= input("Do you want another topping? Enter y or n: ")

    pricepizza = Sprice + Cprice + T_pricef
    print("The price of the pizza is $", pricepizza)

    addsamepizza=int(input('How many pizzas of this type do you want to add to your order?: '))
    if addsamepizza=='1':
        quantity = quantity + addsamepizza
        totalprice=totalprice+pricepizza*addsamepizza
    else:
        quantity = quantity + addsamepizza
        totalprice=totalprice+pricepizza*addsamepizza

    keep_going= input("Do you want to order another type of pizza? Enter y or n: ")

print('Number of pizzas ordered: ',quantity)
print('The price of the order total is $', totalprice)
print('Thank you')
