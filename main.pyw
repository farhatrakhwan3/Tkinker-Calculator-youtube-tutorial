import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Initialize variables
        self.current_input = ""
        self.expression = ""
        self.result_displayed = False
        
        # Configure colors
        self.bg_color = "#2e2e2e"
        self.display_bg = "#1a1a1a"
        self.button_bg = "#3c3c3c"
        self.button_fg = "#ffffff"
        self.operator_bg = "#ff9500"
        self.clear_bg = "#a6a6a6"
        self.clear_fg = "#000000"
        
        self.root.configure(bg=self.bg_color)
        
        # Create display
        self.create_display()
        
        # Create buttons
        self.create_buttons()
        
        # Bind keyboard events
        self.root.bind('<Key>', self.key_press)
        
    def create_display(self):
        # Display frame
        display_frame = tk.Frame(self.root, height=150, bg=self.display_bg)
        display_frame.pack(expand=True, fill="both", padx=10, pady=(10, 5))
        
        # Expression display (smaller, shows full expression)
        self.expression_label = tk.Label(
            display_frame, 
            text="", 
            anchor="e", 
            bg=self.display_bg, 
            fg="#888888",
            font=("Arial", 14)
        )
        self.expression_label.pack(expand=True, fill="both", padx=20, pady=(20, 0))
        
        # Main display (shows current input/result)
        self.display_label = tk.Label(
            display_frame, 
            text="0", 
            anchor="e", 
            bg=self.display_bg, 
            fg="white",
            font=("Arial", 36, "bold")
        )
        self.display_label.pack(expand=True, fill="both", padx=20, pady=(0, 20))
        
    def create_buttons(self):
        # Button frame
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(expand=True, fill="both", padx=10, pady=5)
        
        # Button layout
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]
        
        # Create buttons
        for row_idx, row in enumerate(buttons):
            button_frame.rowconfigure(row_idx, weight=1)
            for col_idx, button_text in enumerate(row):
                button_frame.columnconfigure(col_idx, weight=1)
                
                # Determine button color
                if button_text in ['C', '⌫', '±', '%']:
                    bg_color = self.clear_bg
                    fg_color = self.clear_fg
                elif button_text in ['/', '×', '-', '+', '=']:
                    bg_color = self.operator_bg
                    fg_color = self.button_fg
                else:
                    bg_color = self.button_bg
                    fg_color = self.button_fg
                
                # Create button
                button = tk.Button(
                    button_frame,
                    text=button_text,
                    font=("Arial", 20, "bold"),
                    bg=bg_color,
                    fg=fg_color,
                    activebackground="#555555" if bg_color == self.button_bg else "#ffaa33",
                    activeforeground=fg_color,
                    relief="flat",
                    borderwidth=0,
                    highlightthickness=0
                )
                
                # Bind click event
                if button_text == '=':
                    button.config(command=self.calculate_result)
                elif button_text == 'C':
                    button.config(command=self.clear_display)
                elif button_text == '⌫':
                    button.config(command=self.backspace)
                elif button_text == '±':
                    button.config(command=self.toggle_sign)
                else:
                    button.config(command=lambda text=button_text: self.button_click(text))
                
                # Grid layout
                button.grid(
                    row=row_idx, 
                    column=col_idx, 
                    padx=5, 
                    pady=5, 
                    sticky="nsew"
                )
                
                # Add hover effect
                self.add_hover_effect(button, bg_color)
    
    def add_hover_effect(self, button, original_bg):
        def on_enter(e):
            if button.cget('bg') != self.operator_bg:
                button.config(bg="#4c4c4c")
        
        def on_leave(e):
            button.config(bg=original_bg)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
    
    def button_click(self, text):
        # Replace display symbols with actual operators
        if text == '×':
            text = '*'
        
        # If result was displayed and user presses a number, clear for new calculation
        if self.result_displayed and text not in ['+', '-', '*', '/', '%']:
            self.current_input = ""
            self.expression = ""
            self.result_displayed = False
        
        # Handle percentage
        if text == '%':
            try:
                # Calculate percentage of current number
                if self.current_input:
                    value = float(self.current_input) / 100
                    self.current_input = str(value)
                    self.update_display()
            except:
                self.current_input = "Error"
                self.update_display()
            return
        
        # Handle operators
        if text in ['+', '-', '*', '/']:
            if self.current_input:
                self.expression += self.current_input + text
                self.current_input = ""
                self.update_expression_display()
        
        # Handle decimal point
        elif text == '.':
            if '.' not in self.current_input:
                if not self.current_input:
                    self.current_input = "0"
                self.current_input += text
                self.update_display()
        
        # Handle numbers
        else:
            if self.current_input == "0":
                self.current_input = text
            else:
                self.current_input += text
            self.update_display()
    
    def update_display(self):
        # Limit display length
        display_text = self.current_input if self.current_input else "0"
        if len(display_text) > 12:
            display_text = display_text[:12]
        self.display_label.config(text=display_text)
    
    def update_expression_display(self):
        # Format expression for display (replace * with ×)
        display_expression = self.expression.replace('*', '×')
        self.expression_label.config(text=display_expression)
    
    def clear_display(self):
        self.current_input = ""
        self.expression = ""
        self.display_label.config(text="0")
        self.expression_label.config(text="")
        self.result_displayed = False
    
    def backspace(self):
        if self.current_input:
            self.current_input = self.current_input[:-1]
            if not self.current_input:
                self.current_input = ""
            self.update_display()
    
    def toggle_sign(self):
        if self.current_input and self.current_input != "0":
            if self.current_input[0] == '-':
                self.current_input = self.current_input[1:]
            else:
                self.current_input = '-' + self.current_input
            self.update_display()
    
    def calculate_result(self):
        if not self.current_input and not self.expression:
            return
        
        try:
            # Build the full expression
            full_expression = self.expression + self.current_input
            
            # Evaluate the expression
            result = eval(full_expression)
            
            # Format result
            if isinstance(result, float):
                # Check if it's an integer value represented as float
                if result.is_integer():
                    result = int(result)
                    self.current_input = str(result)
                else:
                    # Limit decimal places
                    result = round(result, 10)
                    self.current_input = str(result)
            else:
                self.current_input = str(result)
            
            # Update displays
            self.update_display()
            self.expression_label.config(text=f"{full_expression.replace('*', '×')} =")
            
            # Reset for next calculation
            self.expression = ""
            self.result_displayed = True
            
        except ZeroDivisionError:
            self.current_input = "Error: Div by 0"
            self.update_display()
            self.expression = ""
            self.result_displayed = True
        except Exception as e:
            self.current_input = "Error"
            self.update_display()
            self.expression = ""
            self.result_displayed = True
    
    def key_press(self, event):
        key = event.char
        keysym = event.keysym
        
        # Handle number keys
        if key.isdigit():
            self.button_click(key)
        
        # Handle operators
        elif key in ['+', '-', '*', '/']:
            self.button_click(key)
        
        # Handle decimal point
        elif key == '.':
            self.button_click('.')
        
        # Handle equals/Enter
        elif key == '=' or keysym == 'Return':
            self.calculate_result()
        
        # Handle clear (Escape key)
        elif keysym == 'Escape':
            self.clear_display()
        
        # Handle backspace
        elif keysym == 'BackSpace':
            self.backspace()
        
        # Handle percentage
        elif key == '%':
            self.button_click('%')

# Create and run the application
if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()