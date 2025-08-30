import tkinter as tk
from tkinter import ttk, messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("350x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.current_input = tk.StringVar()
        self.current_input.set("0")
        self.expression = ""
        self.result_calculated = False
        
        # Create GUI
        self.create_display()
        self.create_buttons()
        
    def create_display(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg="#f0f0f0", height=80)
        display_frame.pack(pady=20, padx=20, fill="x")
        
        # Entry widget for display
        display = tk.Entry(display_frame, font=('Arial', 24), 
                          textvariable=self.current_input, 
                          bd=0, justify="right", state="readonly",
                          readonlybackground="white")
        display.pack(fill="both", ipady=10)
        
    def create_buttons(self):
        # Button frame
        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Button layout
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]
        
        # Create buttons
        for i, row in enumerate(buttons):
            button_frame.rowconfigure(i, weight=1)
            for j, symbol in enumerate(row):
                button_frame.columnconfigure(j, weight=1)
                btn = tk.Button(button_frame, text=symbol, font=('Arial', 18),
                               command=lambda s=symbol: self.on_button_click(s))
                btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                
                # Color coding
                if symbol in ['C', '⌫']:
                    btn.configure(bg="#ff9999", activebackground="#ff6666")
                elif symbol in ['=', '+', '-', '*', '/', '%']:
                    btn.configure(bg="#9999ff", activebackground="#6666ff")
                else:
                    btn.configure(bg="#ffffff", activebackground="#e6e6e6")
    
    def on_button_click(self, symbol):
        if self.result_calculated and symbol not in ['+', '-', '*', '/', '=']:
            self.expression = ""
            self.result_calculated = False
            
        if symbol == 'C':
            self.current_input.set("0")
            self.expression = ""
        elif symbol == '⌫':
            current = self.current_input.get()
            if current != "0":
                new_current = current[:-1]
                self.current_input.set(new_current if new_current != "" else "0")
                self.expression = self.expression[:-1]
        elif symbol == '±':
            current = self.current_input.get()
            if current.startswith('-'):
                self.current_input.set(current[1:])
                self.expression = self.expression[1:]
            else:
                self.current_input.set('-' + current)
                self.expression = '-' + self.expression
        elif symbol == '=':
            try:
                result = eval(self.expression)
                self.current_input.set(str(result))
                self.expression = str(result)
                self.result_calculated = True
            except:
                messagebox.showerror("Error", "Invalid calculation")
                self.current_input.set("0")
                self.expression = ""
        elif symbol == '%':
            try:
                current = float(self.current_input.get())
                result = current / 100
                self.current_input.set(str(result))
                self.expression = str(result)
                self.result_calculated = True
            except:
                messagebox.showerror("Error", "Invalid percentage calculation")
        else:
            current = self.current_input.get()
            if current == "0" and symbol not in ['.', '+', '-', '*', '/']:
                self.current_input.set(symbol)
                self.expression = symbol
            else:
                if symbol in ['+', '-', '*', '/']:
                    self.expression += symbol
                    self.current_input.set(symbol)
                else:
                    if self.current_input.get() in ['+', '-', '*', '/']:
                        self.current_input.set(symbol)
                    else:
                        self.current_input.set(current + symbol)
                    self.expression += symbol

def show_github_info():
    info_window = tk.Toplevel()
    info_window.title("GitHub Information")
    info_window.geometry("600x500")
    info_window.configure(bg="#f0f0f0")
    
    # Create notebook (tabs)
    notebook = ttk.Notebook(info_window)
    notebook.pack(fill='both', expand=True, padx=10, pady=10)
    
    # GitHub Basics Tab
    basics_frame = ttk.Frame(notebook)
    notebook.add(basics_frame, text="GitHub Basics")
    
    basics_text = """
GitHub is a platform for hosting and collaborating on code.

Key concepts:
- Repository (repo): A project folder containing all your files
- Commit: A saved change to your code
- Push: Uploading your changes to GitHub
- Pull: Downloading changes from GitHub
- README: A file that describes your project (uses Markdown)

To upload this calculator:
1. Create a GitHub account at github.com
2. Create a new repository
3. Upload your Python files
4. Add a README.md file
"""
    basics_label = tk.Label(basics_frame, text=basics_text, justify="left", font=("Arial", 12))
    basics_label.pack(padx=10, pady=10, anchor="w")
    
    # README Guide Tab
    readme_frame = ttk.Frame(notebook)
    notebook.add(readme_frame, text="README Guide")
    
    readme_text = """
A good README should include:

# Project Title
Calculator App

## Description
A simple calculator built with Python and Tkinter

## Features
- Basic arithmetic operations
- Percentage calculations
- Clean GUI

## Installation
1. Make sure you have Python installed
2. Clone this repository
3. Run 'python calculator.py'

## Usage
Click the buttons to perform calculations

## Screenshot
[Add an image of your app here]

## License
This project is open source.
"""
    readme_label = tk.Label(readme_frame, text=readme_text, justify="left", font=("Arial", 12))
    readme_label.pack(padx=10, pady=10, anchor="w")
    
    # Python on GitHub Tab
    python_frame = ttk.Frame(notebook)
    notebook.add(python_frame, text="Python on GitHub")
    
    python_text = """
GitHub has excellent Python support:

- Syntax highlighting for Python code
- Package management with requirements.txt
- Jupyter notebook rendering
- Code scanning for security issues

Popular Python projects on GitHub:
- Django (web framework)
- Pandas (data analysis)
- TensorFlow (machine learning)
- Flask (micro web framework)

You can upload any Python project, from small scripts to large applications!
"""
    python_label = tk.Label(python_frame, text=python_text, justify="left", font=("Arial", 12))
    python_label.pack(padx=10, pady=10, anchor="w")

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    
    # Add GitHub info button
    info_btn = tk.Button(root, text="GitHub Info", command=show_github_info, 
                        bg="#24292e", fg="white", font=("Arial", 12))
    info_btn.pack(pady=10)
    
    root.mainloop()