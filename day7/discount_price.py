# Given a list of prices, use map() to apply a 10% discount to each price.

def discount_price():
    prices=[100,200,300,400,500,600,700,800,900,1000]
    print(f"Prices: {prices}")
    dis=lambda n: n-(n*0.10)
    discount=list(map(dis,prices))
    print(f"Discount(%10) on prices: {discount}")
discount_price()