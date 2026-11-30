class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.cnt = 1
        self.producets = products
        self.price = dict(zip(products, prices))
        self.discount = discount


    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        for i in range(len(product)) :
            bill += (self.price[product[i]] * amount[i])
        if self.cnt % self.n == 0 :
            bill *= ((100 - self.discount)/100)
        self.cnt += 1
        return bill



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)