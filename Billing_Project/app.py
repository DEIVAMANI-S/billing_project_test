import tkinter as tk

from database import (
    create_db,
    add_product,
    get_products
)

from bill_generator import generate_bill

create_db()


def add():

    name = name_entry.get()
    price = float(price_entry.get())

    add_product(name, price)

    refresh()


def refresh():

    listbox.delete(0, tk.END)

    products = get_products()

    for product in products:
        listbox.insert(
            tk.END,
            f"{product[1]} - Rs {product[2]}"
        )


def create_bill():

    products = get_products()

    total = sum(
        p[2]
        for p in products
    )

    generate_bill(
        products,
        total
    )

    status_label.config(
        text="Bill Generated!"
    )


root = tk.Tk()

root.title("Simple POS Billing")

tk.Label(root, text="Product").pack()

name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Price").pack()

price_entry = tk.Entry(root)
price_entry.pack()

tk.Button(
    root,
    text="Add Product",
    command=add
).pack()

listbox = tk.Listbox(root, width=40)
listbox.pack()

tk.Button(
    root,
    text="Generate Bill",
    command=create_bill
).pack()

status_label = tk.Label(root, text="")
status_label.pack()

refresh()

root.mainloop()