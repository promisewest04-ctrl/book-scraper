class Product:

    def __init__(self, product_name, buying_price, selling_price, quantity):
        if not product_name or not product_name.strip():
            raise ValueError("Product name cannot be empty")
        if buying_price < 0 or selling_price < 0:
            raise ValueError("Buying price and Selling price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.name = product_name
        self.buying_price = buying_price
        self.selling_price = selling_price
        self.quantity = quantity

        self.total_sold = 0
        self.total_revenue_earned = 0
        self.profit_earned = 0

    def calculate_profit(self) -> float:
        return self.selling_price - self.buying_price


    def calculate_total_profit(self):
        return self.calculate_profit() * self.quantity


    def sell_product(self, amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            return 'Amount must bee a whole number'
        if amount < 1:
            return 'Amount to sell must be at least 1.'
        if amount > self.quantity:
            return f'Not enough stock. Only {self.quantity} available'

        sale_revenue = self.selling_price * amount
        sale_profit = self.calculate_profit() * amount

        self.quantity -= amount
        self.total_sold += amount
        self.total_revenue_earned += sale_revenue
        self.profit_earned += sale_profit

        return sale_profit


    def restock(self, amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            return 'Amount must bee a whole number'
        if amount < 1:
            return 'Restock amount must be at least 1.'

        self.quantity += amount
        return self.quantity

    def calculate_total_revenue(self):
        return self.selling_price * self.quantity

    def calculate_total_cost(self) -> float:
        return self.buying_price * self.quantity

    def get_stock_status(self, low_stock_threshold: int = 5):
        if low_stock_threshold < 0:
            raise ValueError("Threshold cannot be negative")
        if self.quantity == 0:
            return 'Out of stock'
        if self.quantity <= low_stock_threshold:
            return f'Low stock ({self.quantity}) left.'
        return f'In stock ({self.quantity}) available.'

    def display_info(self):
        return (
            f'\nProduct: {self.name}\n'
            f'Buying Price: {self.buying_price}\n'
            f'Selling Price: {self.selling_price}\n'
            f'Quantity: {self.quantity}'
        )

    def sales_report(self):
        return (
            f'\nProduct: {self.name}\n'
            f'Total Sold: {self.total_sold}\n'
            f'Total Revenue: {self.total_revenue_earned}\n'
            f'Total Profit: {self.profit_earned}'
        )


class Shop:

    def __init__(self, shop_name):
        if not shop_name or not shop_name.strip():
            raise ValueError("Shop name cannot be empty.")
        self.shop_name = shop_name
        self.products: dict[str, Product] = {}
        self.archived_profit = 0

    def add_product(self, product: Product):
        if not isinstance(product, Product):
            return "Only Product instances can be added to the shop."

        key = product.name.lower()
        if key in self.products:
            return f'{product.name} already exist in {self.shop_name}.'

        self.products[key] = product
        return f"Added '{product.name} to {self.shop_name}"

    def remove_product(self, product_name):
        if not isinstance(product_name, str) or not product_name.strip():
            return "Please provide a valid product name."

        key = product_name.strip().lower()
        removed = self.products.pop(key, None)
        if removed is None:
            return f"Product '{product_name}' was not found in {self.shop_name}."

        self.archived_profit += removed.profit_earned
        return f"Removed ;{removed.name}' from {self.shop_name}."


    def find_product(self, product_name):
        if not isinstance(product_name, str) or not product_name.strip():
            return None
        return self.products.get(product_name.strip().lower())

    def display_products(self):
        if not self.products:
            return f"No products currently available in {self.shop_name}"

        lines = [f"=== {self.shop_name} Inventory ==="]
        for index, product in enumerate(self.products.values(), start=1):
            lines.append(f'{index}. {product.display_info()}')
        return "\n".join(lines)

    def calculate_shop_profit(self):
        active_profit = sum(p.profit_earned for p in self.products.values())
        return self.archived_profit + active_profit

    def calculate_inventory_value(self):
        return sum(p.calculate_total_cost() for p in self.products.values())


shop = Shop("Gwagwalada Mini Mart")
rice =Product('rice', 50000, 60000, 10)
beans = Product('beans', 35000, 42000, 8)


print(shop.add_product(rice))
print(shop.add_product(beans))

rice.sell_product(4)
beans.sell_product(2)

print(shop.display_products())
print('Total Shop Profit:', shop.calculate_shop_profit())
print('Remaining Inventory Value:', shop.calculate_inventory_value())

found = shop.find_product('rice')
if found:
    print("Found product:", found.name, "| Stock", found.quantity)

print(shop.remove_product("Beans"))
print("Shop Profit after removing Beans:", shop.calculate_shop_profit())