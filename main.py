class Order:
    def __init__(self, order_id, customer_name, order_date, total_amount):
        self.order_id = order_id
        self.customer_name = customer_name
        self.order_date = order_date
        self.total_amount = total_amount

    def calculate_tax(self, tax_rate):
        return self.total_amount * tax_rate

    def display_order(self):
        print(f"ID: {self.order_id} | Nama: {self.customer_name} | Total: {self.total_amount}")
        
class OrderProcessor:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

    def calculate_total_revenue(self):
        total = 0
        for order in self.orders:
            total += order.total_amount
        return total

    def calculate_total_tax(self, tax_rate):
        total_tax = 0
        for order in self.orders:
            total_tax += order.calculate_tax(tax_rate)
        return total_tax

    def display_orders(self):
        for order in self.orders:
            order.display_order()
    
# bikin order
order1 = Order("001", "Budi", "2024-01-01", 100000)
order2 = Order("002", "Andi", "2024-01-02", 200000)
order3 = Order("003", "Siti", "2024-01-03", 300000)

# bikin processor
processor = OrderProcessor()

# masukin data
processor.add_order(order1)
processor.add_order(order2)
processor.add_order(order3)

# tampilkan data
print("=== DAFTAR ORDER ===")
processor.display_orders()

# hitung total
total_revenue = processor.calculate_total_revenue()
total_tax = processor.calculate_total_tax(0.1)

print("\n=== HASIL ===")
print(f"Total Pendapatan: {total_revenue}")
print(f"Total Pajak (10%): {total_tax}")