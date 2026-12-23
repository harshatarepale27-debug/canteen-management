def read_order_count():
    while True:
        try:
            count = int(input("Enter number of orders: "))
            if count >= 0:
                return count
            else:
                print("Please enter a positive number.")
                
        except ValueError:
            print("Please enter a valid number.")
            
def collect_orders(count):
    orders = []

    for i in range(count):
        while True:
            food = input(f"Enter order {i+1}: ").strip()
            if food =="" or food.isdigit():
                print("invalid food!")
            else:
                orders.append(food)
                break

    return orders

def complete_first_order(orders):

    if len(orders) > 0:
        completed_order = orders.pop(0)
        print("Completed order:", completed_order)
    else:
        print("No order to complete.")
def display_remaining_orders(orders):
    if len(orders) > 0:
        print("Remaining orders:", ", ".join(orders))
    else:
        print("No remaining orders.")

def complete_first_order(orders):
    if len(orders) > 0:
        completed_order = orders.pop(0)
        print("Completed order:", completed_order)
    else:
        print("No order to complete.")
def display_remaining_orders(orders):
    if len(orders) > 0:
        print("Remaining orders:", ", ".join(orders))
    else:
        print("No remaining orders.")
def main():
    print("College Canteen Order Queue")
    count = read_order_count()

    orders = collect_orders(count)
    print("Queue:", ", ".join(orders))

    complete_first_order(orders)

    display_remaining_orders(orders)
main()


