import tkinter as tk
from tkinter import messagebox

class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    def __init__(self):
        self.items = []

    def add_item(self, coffee):
        self.items.append(coffee)

    def total(self):
        return sum(item.price for item in self.items)

    def clear(self):
        self.items = []

class CoffeeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Coffee Order System")
        self.order = Order()

        self.menu = [
            Coffee("Espresso", 2.5),
            Coffee("Latte", 3.0),
            Coffee("Americano", 3.5),
            Coffee("Cappuccino", 2.0),
        ]

        self.order_display = tk.Text(root, height=10, width=40)
        self.order_display.pack(pady=10)

        for coffee in self.menu:
            btn = tk.Button(root, text=f"{coffee.name} - ${coffee.price}",
                            command=lambda c=coffee: self.add_to_order(c))
            btn.pack(pady=2)

        self.total_label = tk.Label(root, text="Total: $0.00")
        self.total_label.pack(pady=10)

        self.checkout_btn = tk.Button(root, text="Checkout", command=self.checkout)
        self.checkout_btn.pack()

    def add_to_order(self, coffee):
        self.order.add_item(coffee)
        self.update_display()

    def update_display(self):
        self.order_display.delete("1.0", tk.END)
        if not self.order.items:
            self.order_display.insert(tk.END, "No items in your order.\n")
        else:
            self.order_display.insert(tk.END, "Your Order:\n")
            for i, item in enumerate(self.order.items, 1):
                self.order_display.insert(tk.END, f"{i}. {item.name} - ${item.price}\n")
            self.total_label.config(text=f"Total: ${self.order.total():.2f}")

    def checkout(self):
        if not self.order.items:
            messagebox.showwarning("Empty Cart", "Your cart is empty.")
            return

        confirm = messagebox.askyesno("Checkout", f"Total: ${self.order.total():.2f}\nProceed to checkout?")
        if confirm:
            messagebox.showinfo("Order Confirmed", "Thank you for your order!")
            self.order.clear()
            self.update_display()
        else:
            messagebox.showinfo("Cancelled", "Checkout cancelled.")

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = CoffeeApp(root)
    root.mainloop()
