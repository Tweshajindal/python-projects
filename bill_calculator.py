# Ask for item name, price, and quantity. Print a formatted bill with a total and 18% GST.
name= input("enter name: ")
price=float(input("enter price: "))
quantity=int(input("enter quantity: "))
subtotal=quantity*price
gst=(subtotal*18)/100
total=subtotal+gst
print(name)
print(quantity)
print(price)
print(gst)
print(total)
print(f"the name is {name} and its total bill is {total}")