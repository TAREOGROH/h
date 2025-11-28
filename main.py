import tkinter as tk
from tkinter import messagebox

def check_password_strength():
    # Get the password from the entry widget
    password = password_entry.get()
    length = len(password)
    
    # Logic based on the instructions
    if length <= 5:
        strength_label.config(text="Strength: Weak", fg="Red")
    elif 6 <= length <= 8:
        # Using a darker gold/orange for yellow so it is readable on white
        strength_label.config(text="Strength: Medium", fg="#FFD700") 
    elif 8 < length <= 12:
        strength_label.config(text="Strength: Strong", fg="LightGreen")
    elif length > 12:
        strength_label.config(text="Strength: Very Strong", fg="DarkGreen")

# 1. Create the main window
root = tk.Tk()

# 2. Window parameters as requested
root.geometry("400x400")
root.title("Length Converter App")

# Adding some styling and widgets
instruction_label = tk.Label(root, text="Enter your password to check strength:", font=("Arial", 12))
instruction_label.pack(pady=20)

# Entry widget for password
password_entry = tk.Entry(root, font=("Arial", 14), width=20)
password_entry.pack(pady=10)

# Button to trigger the check
check_button = tk.Button(root, text="Check Strength", command=check_password_strength, font=("Arial", 10), bg="lightgray")
check_button.pack(pady=10)

# 3. Display the strength result
# We start with empty text. The font is bold to make the color pop.
strength_label = tk.Label(root, text="", font=("Arial", 16, "bold"))
strength_label.pack(pady=30)

# Run the application
root.mainloop()