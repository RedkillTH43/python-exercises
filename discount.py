initial_price = float(input("Input initial price: "))
discount = float(input("Input discount rate in decimal: ")) * initial_price
final_price = initial_price - discount
print("Final price:", final_price)