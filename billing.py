import tkinter as tk
from tkinter import messagebox


class BillingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Billing System")
        self.root.geometry("500x450")

        self.items = []

        # Labels
        tk.Label(root, text="Item Name").pack()
        self.item_name = tk.Entry(root)
        self.item_name.pack()

        tk.Label(root, text="Quantity").pack()
        self.quantity = tk.Entry(root)
        self.quantity.pack()

        tk.Label(root, text="Price").pack()
        self.price = tk.Entry(root)
        self.price.pack()

        # Buttons
        tk.Button(
            root,
            text="Add Item",
            command=self.add_item
        ).pack(pady=5)

        tk.Button(
            root,
            text="Generate Bill",
            command=self.generate_bill
        ).pack(pady=5)

        self.bill_text = tk.Text(root, height=12, width=50)
        self.bill_text.pack()


    def add_item(self):
        name = self.item_name.get()
        qty = self.quantity.get()
        price = self.price.get()

        if name == "" or qty == "" or price == "":
            messagebox.showerror("Error", "Fill all fields")
            return

        try:
            qty = int(qty)
            price = float(price)

            total = qty * price

            self.items.append(
                (name, qty, price, total)
            )

            messagebox.showinfo(
                "Added",
                f"{name} added"
            )

            self.item_name.delete(0, tk.END)
            self.quantity.delete(0, tk.END)
            self.price.delete(0, tk.END)

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid numbers"
            )


    def generate_bill(self):

        self.bill_text.delete(
            "1.0",
            tk.END
        )

        grand_total = 0

        self.bill_text.insert(
            tk.END,
            "------ BILL ------\n"
        )

        for item in self.items:
            name, qty, price, total = item

            self.bill_text.insert(
                tk.END,
                f"{name}  {qty} x {price} = {total}\n"
            )

            grand_total += total


        self.bill_text.insert(
            tk.END,
            "\n-------------------\n"
        )

        self.bill_text.insert(
            tk.END,
            f"Total : Rs {grand_total}"
        )


root = tk.Tk()
app = BillingApp(root)
root.mainloop()