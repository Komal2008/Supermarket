import json
import tkinter as tk
from tkinter import messagebox, simpledialog

DB_FILE = "vegetables.json"
CART_FILE = "cart.json"

# Load vegetables
def load_vegetables():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        default = {
            "Leafy": [{"name": "Spinach", "price": 20}, {"name": "Lettuce", "price": 25}],
            "Ground": [{"name": "Potato", "price": 15}, {"name": "Carrot", "price": 18}],
            "Iron-rich": [{"name": "Beetroot", "price": 22}, {"name": "Broccoli", "price": 30}]
        }
        with open(DB_FILE, "w") as f:
            json.dump(default, f, indent=4)
        return default

# Save vegetables
def save_vegetables(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Load cart
def load_cart():
    try:
        with open(CART_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Save cart
def save_cart(cart):
    with open(CART_FILE, "w") as f:
        json.dump(cart, f, indent=4)

class SupermarketApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🛒 Supermarket App with Billing")
        self.data = load_vegetables()
        self.cart = load_cart()

        self.category_var = tk.StringVar(value="Leafy")
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="Select Category:", font=('Arial', 14)).pack()
        tk.OptionMenu(self.root, self.category_var, *self.data.keys(), command=self.update_listbox).pack()

        self.veg_listbox = tk.Listbox(self.root, width=40, height=8)
        self.veg_listbox.pack(pady=10)
        self.update_listbox()

        tk.Button(self.root, text="Add to Cart", command=self.add_to_cart).pack(pady=5)
        tk.Button(self.root, text="View Cart", command=self.view_cart).pack(pady=5)
        tk.Button(self.root, text="Generate Bill", command=self.generate_bill).pack(pady=5)
        tk.Button(self.root, text="Add New Vegetable (Admin)", command=self.add_new_vegetable).pack(pady=5)
        tk.Button(self.root, text="Exit", command=self.root.quit).pack(pady=5)

    def update_listbox(self, *args):
        self.veg_listbox.delete(0, tk.END)
        category = self.category_var.get()
        for item in self.data[category]:
            self.veg_listbox.insert(tk.END, f"{item['name']} - ₹{item['price']}")

    def add_to_cart(self):
        selected = self.veg_listbox.curselection()
        if not selected:
            messagebox.showinfo("Info", "Please select a vegetable.")
            return
        index = selected[0]
        category = self.category_var.get()
        veg_item = self.data[category][index]
        quantity = simpledialog.askinteger("Quantity", f"Enter quantity for {veg_item['name']} (in units):", minvalue=1)
        if quantity:
            total = veg_item['price'] * quantity
            self.cart.append({
                "name": veg_item['name'],
                "price": veg_item['price'],
                "quantity": quantity,
                "total": total
            })
            save_cart(self.cart)
            messagebox.showinfo("Cart", f"{veg_item['name']} x{quantity} added (₹{total})")

    def view_cart(self):
        if not self.cart:
            messagebox.showinfo("Cart", "Your cart is empty.")
        else:
            cart_text = "\n".join([f"{item['name']} x{item['quantity']} = ₹{item['total']}" for item in self.cart])
            messagebox.showinfo("🛒 Your Cart", cart_text)

    def generate_bill(self):
        if not self.cart:
            messagebox.showinfo("Bill", "Your cart is empty.")
            return
        total_amount = sum(item['total'] for item in self.cart)
        bill_lines = [f"{item['name']} x{item['quantity']} = ₹{item['total']}" for item in self.cart]
        bill_text = "\n".join(bill_lines) + f"\n\nTotal: ₹{total_amount}"
        messagebox.showinfo("🧾 Receipt", bill_text)
        self.cart = []
        save_cart(self.cart)

    def add_new_vegetable(self):
        category = self.category_var.get()
        name = simpledialog.askstring("Add Vegetable", f"Name of new vegetable in {category}:")
        if not name:
            return
        try:
            price = simpledialog.askinteger("Price", f"Enter price for {name} (in ₹):", minvalue=1)
            if price:
                for item in self.data[category]:
                    if item["name"].lower() == name.lower():
                        messagebox.showinfo("Exists", f"{name} already exists.")
                        return
                self.data[category].append({"name": name.capitalize(), "price": price})
                save_vegetables(self.data)
                self.update_listbox()
                messagebox.showinfo("Added", f"{name} added to {category} for ₹{price}.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = SupermarketApp(root)
    root.mainloop()
