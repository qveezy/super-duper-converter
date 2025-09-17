from tkinter import messagebox
import customtkinter as tk
from customtkinter import set_default_color_theme
import re
import sys, os

root = tk.CTk()
root.title("Converter")
root.geometry("425x300")


categories = {
    "Length": {
        "millimeters": 0.001,
        "centimeters": 0.01,
        "decimeters": 0.1,
        "meters": 1,
        "kilometers": 1000,
        "miles": 1609.34,
        "feet": 0.3048,
        "inches": 0.0254,
        "yards": 0.9144,
    },
    "Mass": {
        "grams": 1,
        "kilograms": 1000,
        "tons": 1_000_000,
        "pounds": 453.592,
        "ounces": 28.3495,
    },
    "Time": {
        "seconds": 1,
        "minutes": 60,
        "hours": 3600,
        "days": 86400,
    },
    "Area": {
        "square meters": 1,
        "square kilometers": 1_000_000,
        "hectares": 10_000,
        "square miles": 2_589_988.11,
        "acres": 4046.86,
        "square feet": 0.092903,
        "square yards": 0.836127,
        "square inches": 0.00064516,
    },
    "Volume": {
    "cubic mm": 0.000001,
    "cubic cm": 0.001,
    "milliliters": 0.001,
    "centiliters": 0.01,
    "deciliters": 0.1,
    "cubic decimeters": 1,
    "liters": 1,
    "cubic meters": 1000,
    "cubic inches": 0.0163871,
    "cubic feet": 28.3168,
    "cubiс yards": 764.555,
    "gallons us": 3.78541,
    "pints us": 0.473176,
    },
    "Speed": {
        "m/s": 1,
        "km/h": 0.277778,
        "mph": 0.44704,
        "knots": 0.514444,
        "Mach": 340.29,
        "km/s": 1000,
    },
    "Temperature": {
        "Celsius": "C",
        "Fahrenheit": "F",
        "Kelvin": "K",
    },
    "Currency": {
        "USD": 1,
        "EUR": 0.92,
        "GBP": 0.8,
        "JPY": 147,
        "UAH": 41,
        "CNY": 7.1,
        "CAD": 1.34,
        "AUD": 1.45,
        "CHF": 0.88,
    },
    "Data": {
        "bits": 1,
        "bytes": 8,
        "kilobytes": 8 * 1024,
        "megabytes": 8 * 1024**2,
        "gigabytes": 8 * 1024**3,
        "terabytes" : 8 * 1024**4,
        "petabytes" : 8*1024**5,
    },
}


category_var = tk.StringVar(value="Length")
from_unit_var = tk.StringVar(value="meters")
to_unit_var = tk.StringVar(value="kilometers")
def convert_temperature(value , from_u , to_u):
    if from_u == to_u:
        return False
    if from_u == "Celsius":
        value = value + 273.15
    elif from_u == "Fahrenheit":
        value = (value - 32) * 5 / 9 + 273.15
    if to_u == "Celsius":
        return value - 273.15
    elif to_u == "Fahrenheit":
        return (value - 273.15) * 9 / 5 + 32
    elif to_u == "Kelvin":
        return value

def on_entry_change(event):
    convert()



def copy_result():
    text = result.cget("text")
    match = re.search(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", text)
    if match:
        numbers = match.group(0)
        root.clipboard_clear()
        root.clipboard_append(numbers)


def update_units(*args):

    selected_cat = category_var.get()
    units = list(categories[selected_cat] . keys())

    from_menu.configure(values=units)
    to_menu.configure(values=units)

    from_unit_var.set(units[0])
    to_unit_var.set(units[1] if len(units)>1 else units[0])


def exchange_units():
    lole = from_unit_var.get()
    from_unit_var.set(to_unit_var.get())
    to_unit_var.set(lole)


def convert():
    text = entry.get()

    if not text.strip():
        result.configure(text='')
        return

    try:
        value = float(text)
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")
        return

    cat = category_var.get()
    units = categories[cat]

    from_unit = from_unit_var.get()
    to_unit = to_unit_var.get()

    if from_unit not in units or to_unit not in units:
        result.configure(text='')
        return


    if cat == 'Temperature':
        result_value = convert_temperature(value , from_unit , to_unit)
    else:
        factor_from = categories[cat][from_unit]
        factor_to = categories[cat][to_unit]
        value_in_base = value * factor_from
        result_value = value_in_base / factor_to



    if result_value == 0:
        formatted = f"{result_value:.8f}".rstrip('0').rstrip('.')
    elif abs(result_value) < 0.0000001 or abs(result_value) > 100000000000000:
        formatted = f"{result_value:.4e}"
    elif result_value < 0.01:
        formatted = f"{result_value:.8f}".rstrip('0').rstrip('.')
    elif result_value < 1:
        formatted = f"{result_value:.4f}".rstrip('0').rstrip('.')
    else:
        formatted = f"{result_value:.2f}".rstrip('0').rstrip('.')


    result.configure(text=f"{formatted}" , text_color = 'white' ,  font=("Roboto" , 18 , "bold"))






#CATEGORY SELECT
category_menu = tk.CTkOptionMenu(
    root, height=35, corner_radius=5,
    dropdown_text_color="white",
    font=("Roboto", 16),
    fg_color="#222233",
    button_color="#1e1e1e",
    values=list(categories.keys()),
    variable=category_var,
    command=update_units
)
category_menu.pack(pady=10, fill="x", padx=10)

#INPUT
entry = tk.CTkEntry(root, height=35, font=("Roboto", 18))
entry.pack(pady=10, fill="x", padx=10)
entry.bind("<KeyRelease>", on_entry_change)
category_var.trace_add("write", lambda *args: convert())
from_unit_var.trace_add("write", lambda *args: convert())
to_unit_var.trace_add("write", lambda *args: convert())

#FRAME FOR UNITS
option_frame = tk.CTkFrame(root ,fg_color="#222222")
option_frame.pack(fill="x", padx=5 , pady=(5, 5))

# FROM
from_menu = tk.CTkOptionMenu(
    option_frame, height=35, corner_radius=5,
    dropdown_text_color="white", values=[],
    variable=from_unit_var, font=("Roboto", 16),
    fg_color="#222233",
    button_color="#1e1e1e",
    button_hover_color="#333333"
)
from_menu.pack(fill="x", padx=5 , pady=(5, 5))



to_menu = tk.CTkOptionMenu(
    option_frame, height=35, corner_radius=5,
    dropdown_text_color="white", values=[],
    variable=to_unit_var, font=("Roboto", 16),
    fg_color="#222233",
    button_color="#1e1e1e",
    button_hover_color="#333333"
)
to_menu.pack(side="left", padx=5 , pady=(5, 5) ,fill="x", expand=True)

exchange_units_button = tk.CTkButton(
    option_frame, text="SWAP", height=35, width=35,
    command=exchange_units,
    fg_color="#333333", font=("Roboto",18)
)
exchange_units_button.pack(side="right", padx=(5, 5))

# RESULT FRAME
result_frame = tk.CTkFrame(root, corner_radius=5, fg_color="#222222" , border_color="#333333" , border_width=3)
result_frame.pack(padx=5, pady=15, fill="x")

result = tk.CTkLabel(result_frame, text="",
                     corner_radius=10, font=("Roboto", 18, "bold"))
result.pack(pady=5, padx=3, side="left")

copy_button = tk.CTkButton(result_frame, text="Copy",
                           command=copy_result,font=("Roboto",18,"bold"), width=80)
copy_button.place(anchor="ne", relx=1.0, rely=0.0, x=-5, y=5)

#  INIT
update_units()
root.mainloop()

