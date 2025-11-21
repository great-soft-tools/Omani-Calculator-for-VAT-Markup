import tkinter as tk

# Global variables for tax selection
vat_selected = True
markup_selected = True

def toggle_vat():
    global vat_selected
    vat_selected = not vat_selected
    if vat_selected:
        vat_btn.config(bg='#27ae60', text='✓ 5% VAT')
    else:
        vat_btn.config(bg='#95a5a6', text='✗ 5% VAT')
    calculate_all()

def toggle_markup():
    global markup_selected
    markup_selected = not markup_selected
    if markup_selected:
        markup_btn.config(bg='#2980b9', text='✓ 6.5% Markup')
    else:
        markup_btn.config(bg='#95a5a6', text='✗ 6.5% Markup')
    calculate_all()

def calculate_all():
    try:
        grand_total = 0
        vat_total = 0
        cost_vat_total = 0
        markup_total = 0
        final_total = 0
        
        for i in range(10):
            qty = qty_entries[i].get()
            cost = cost_entries[i].get()
            
            if qty and cost:
                try:
                    qty_val = float(qty)
                    cost_val = float(cost)
                    amount = qty_val * cost_val
                    
                    # Calculate VAT if selected
                    vat_amount = amount * 0.05 if vat_selected else 0
                    
                    # Calculate Cost + VAT
                    cost_vat_amount = amount + vat_amount
                    
                    # Calculate Markup if selected
                    markup_amount = amount * 0.065 if markup_selected else 0
                    
                    # Calculate Final Total
                    final_amount = amount + vat_amount + markup_amount
                    
                    # Update results
                    vat_labels[i].config(text=f"R.O {vat_amount:.4f}")
                    cost_vat_labels[i].config(text=f"R.O {cost_vat_amount:.4f}")
                    markup_labels[i].config(text=f"R.O {markup_amount:.4f}")
                    final_labels[i].config(text=f"R.O {final_amount:.4f}")
                    
                    grand_total += amount
                    vat_total += vat_amount
                    cost_vat_total += cost_vat_amount
                    markup_total += markup_amount
                    final_total += final_amount
                    
                except ValueError:
                    vat_labels[i].config(text="Invalid")
                    cost_vat_labels[i].config(text="Invalid")
                    markup_labels[i].config(text="Invalid")
                    final_labels[i].config(text="Invalid")
            else:
                vat_labels[i].config(text="R.O 0.0000")
                cost_vat_labels[i].config(text="R.O 0.0000")
                markup_labels[i].config(text="R.O 0.0000")
                final_labels[i].config(text="R.O 0.0000")
        
        # Update grand totals
        amount_total_label.config(text=f"R.O {grand_total:.4f}")
        grand_vat_label.config(text=f"R.O {vat_total:.4f}")
        grand_cost_vat_label.config(text=f"R.O {cost_vat_total:.4f}")
        grand_markup_label.config(text=f"R.O {markup_total:.4f}")
        grand_final_label.config(text=f"R.O {final_total:.4f}")
    except Exception as e:
        print(f"Error: {e}")

def clear_all():
    for i in range(10):
        qty_entries[i].delete(0, tk.END)
        cost_entries[i].delete(0, tk.END)
        vat_labels[i].config(text="R.O 0.0000")
        cost_vat_labels[i].config(text="R.O 0.0000")
        markup_labels[i].config(text="R.O 0.0000")
        final_labels[i].config(text="R.O 0.0000")
    
    amount_total_label.config(text="R.O 0.0000")
    grand_vat_label.config(text="R.O 0.0000")
    grand_cost_vat_label.config(text="R.O 0.0000")
    grand_markup_label.config(text="R.O 0.0000")
    grand_final_label.config(text="R.O 0.0000")

def keep_on_top():
    app.attributes('-topmost', True)
    app.lift()
    app.after(1000, keep_on_top)

# Create main window
app = tk.Tk()
app.title("Omani Calculator VAT and Markup")
app.geometry("1000x650")
app.configure(bg='#2c3e50')

# Title Frame
title_frame = tk.Frame(app, bg='#34495e', relief='raised', bd=2)
title_frame.pack(pady=10, padx=20, fill='x')

title_label = tk.Label(title_frame, text="🪙 OMANI CALCULATOR - VAT & MARKUP", 
                      font=("Arial", 16, "bold"), bg='#34495e', fg='white')
title_label.pack(pady=15)

# Tax Selection Buttons Frame
tax_frame = tk.Frame(app, bg='#2c3e50')
tax_frame.pack(pady=10)

vat_btn = tk.Button(tax_frame, text="✓ 5% VAT", command=toggle_vat,
                   font=("Arial", 12, "bold"), bg='#27ae60', fg='white',
                   relief='raised', bd=3, padx=20, pady=8)
vat_btn.grid(row=0, column=0, padx=15)

markup_btn = tk.Button(tax_frame, text="✓ 6.5% Markup", command=toggle_markup,
                      font=("Arial", 12, "bold"), bg='#2980b9', fg='white',
                      relief='raised', bd=3, padx=20, pady=8)
markup_btn.grid(row=0, column=1, padx=15)

# Instructions
instructions = tk.Label(app, text="Enter Quantity and Cost for each item", 
                       font=("Arial", 10, "bold"), bg='#2c3e50', fg='#ecf0f1')
instructions.pack(pady=5)

# Main frame for table
main_frame = tk.Frame(app, bg='#2c3e50')
main_frame.pack(pady=10, padx=15, fill='both', expand=True)

# Headers - 7 columns
headers = ["Sr.No", "Qty", "Cost", "5% VAT", "Cost+VAT", "6.5% Markup", "Final Total"]
for col, header in enumerate(headers):
    header_label = tk.Label(main_frame, text=header, font=("Arial", 10, "bold"), 
                           bg='#e74c3c', fg='white', relief='raised', bd=2)
    header_label.grid(row=0, column=col, sticky='ew', padx=1, pady=1)

# Configure grid weights
for i in range(7):
    main_frame.grid_columnconfigure(i, weight=1)

# Create lists to store widgets
qty_entries = []
cost_entries = []
vat_labels = []
cost_vat_labels = []
markup_labels = []
final_labels = []

# Create 10 rows
for row in range(1, 11):
    # Serial Number
    sr_label = tk.Label(main_frame, text=str(row), font=("Arial", 9, "bold"), 
                       bg='#ecf0f1', relief='solid', bd=1)
    sr_label.grid(row=row, column=0, sticky='ew', padx=1, pady=1)
    
    # Quantity Entry
    qty_entry = tk.Entry(main_frame, font=("Arial", 9, "bold"), justify='center', 
                        bg='#ffffff', relief='solid', bd=1)
    qty_entry.grid(row=row, column=1, sticky='ew', padx=1, pady=1)
    qty_entries.append(qty_entry)
    
    # Cost Entry
    cost_entry = tk.Entry(main_frame, font=("Arial", 9, "bold"), justify='center', 
                         bg='#ffffff', relief='solid', bd=1)
    cost_entry.grid(row=row, column=2, sticky='ew', padx=1, pady=1)
    cost_entries.append(cost_entry)
    
    # VAT Amount Label
    vat_label = tk.Label(main_frame, text="R.O 0.0000", font=("Arial", 9, "bold"), 
                        bg='#d5f5e3', relief='solid', bd=1)
    vat_label.grid(row=row, column=3, sticky='ew', padx=1, pady=1)
    vat_labels.append(vat_label)
    
    # Cost + VAT Amount Label
    cost_vat_label = tk.Label(main_frame, text="R.O 0.0000", font=("Arial", 9, "bold"), 
                             bg='#e8f8f5', relief='solid', bd=1)
    cost_vat_label.grid(row=row, column=4, sticky='ew', padx=1, pady=1)
    cost_vat_labels.append(cost_vat_label)
    
    # Markup Amount Label
    markup_label = tk.Label(main_frame, text="R.O 0.0000", font=("Arial", 9, "bold"), 
                           bg='#fef9e7', relief='solid', bd=1)
    markup_label.grid(row=row, column=5, sticky='ew', padx=1, pady=1)
    markup_labels.append(markup_label)
    
    # Final Total Label
    final_label = tk.Label(main_frame, text="R.O 0.0000", font=("Arial", 9, "bold"), 
                          bg='#d6eaf8', relief='solid', bd=1)
    final_label.grid(row=row, column=6, sticky='ew', padx=1, pady=1)
    final_labels.append(final_label)

# Grand Total Frame
grand_frame = tk.Frame(app, bg='#2c3e50')
grand_frame.pack(pady=15, padx=20, fill='x')

# Row 1
tk.Label(grand_frame, text="Amount Total:", font=("Arial", 10, "bold"), 
        bg='#2c3e50', fg='#ecf0f1').grid(row=0, column=0, padx=5, pady=2)
amount_total_label = tk.Label(grand_frame, text="R.O 0.0000", font=("Arial", 10, "bold"), 
                             bg='#8e44ad', fg='white', relief='raised', bd=2, padx=5, pady=3)
amount_total_label.grid(row=0, column=1, padx=5, pady=2)

tk.Label(grand_frame, text="VAT Total:", font=("Arial", 10, "bold"), 
        bg='#2c3e50', fg='#ecf0f1').grid(row=0, column=2, padx=5, pady=2)
grand_vat_label = tk.Label(grand_frame, text="R.O 0.0000", font=("Arial", 10, "bold"), 
                          bg='#27ae60', fg='white', relief='raised', bd=2, padx=5, pady=3)
grand_vat_label.grid(row=0, column=3, padx=5, pady=2)

# Row 2
tk.Label(grand_frame, text="Cost+VAT Total:", font=("Arial", 10, "bold"), 
        bg='#2c3e50', fg='#ecf0f1').grid(row=1, column=0, padx=5, pady=2)
grand_cost_vat_label = tk.Label(grand_frame, text="R.O 0.0000", font=("Arial", 10, "bold"), 
                               bg='#16a085', fg='white', relief='raised', bd=2, padx=5, pady=3)
grand_cost_vat_label.grid(row=1, column=1, padx=5, pady=2)

tk.Label(grand_frame, text="Markup Total:", font=("Arial", 10, "bold"), 
        bg='#2c3e50', fg='#ecf0f1').grid(row=1, column=2, padx=5, pady=2)
grand_markup_label = tk.Label(grand_frame, text="R.O 0.0000", font=("Arial", 10, "bold"), 
                             bg='#f39c12', fg='white', relief='raised', bd=2, padx=5, pady=3)
grand_markup_label.grid(row=1, column=3, padx=5, pady=2)

# Row 3 - Final Total
tk.Label(grand_frame, text="Final Total:", font=("Arial", 12, "bold"), 
        bg='#2c3e50', fg='#ecf0f1').grid(row=2, column=0, padx=5, pady=5)
grand_final_label = tk.Label(grand_frame, text="R.O 0.0000", font=("Arial", 12, "bold"), 
                            bg='#2980b9', fg='white', relief='raised', bd=2, padx=8, pady=4)
grand_final_label.grid(row=2, column=1, padx=5, pady=5)

# Buttons Frame
button_frame = tk.Frame(app, bg='#2c3e50')
button_frame.pack(pady=15)

calculate_btn = tk.Button(button_frame, text="🔄 Calculate All", 
                         command=calculate_all, font=("Arial", 11, "bold"),
                         bg='#e67e22', fg='white', relief='raised', bd=2,
                         padx=15, pady=8)
calculate_btn.grid(row=0, column=0, padx=15)

clear_btn = tk.Button(button_frame, text="🗑️ Clear All", 
                     command=clear_all, font=("Arial", 11, "bold"),
                     bg='#e74c3c', fg='white', relief='raised', bd=2,
                     padx=15, pady=8)
clear_btn.grid(row=0, column=1, padx=15)

# Footer
footer = tk.Label(app, text="💡 Tip: Toggle VAT/Markup buttons to include/exclude from calculations", 
                 font=("Arial", 8, "bold"), bg='#2c3e50', fg='#bdc3c7')
footer.pack(pady=10)

# Start the keep-on-top feature
keep_on_top()

app.mainloop()