class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n 
        self.discount = discount
        self.prices = {}
        for i in range(len(products)):
            self.prices[products[i]] = prices[i]
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        bill = 0
        for i in range(len(product)):
            bill += amount[i]* self.prices[product[i]]
        if self.customer_count % self.n == 0:
            # discount applied
            bill = (100 - self.discount) / 100 * bill
        
        return bill
        
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)