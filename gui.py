import tkinter as t
from expense import add_expense
from analytics import all_expenses
from analytics import plot_exp
from database import create_table

create_table()


root=t.Tk()
root.title("Expense tracker")
root.geometry("400x400")

t.Label(root,text="Amount").pack()
amt_entry=t.Entry(root)
amt_entry.pack()

t.Label(root,text="Category").pack()
cat_entry=t.Entry(root)
cat_entry.pack()

t.Label(root,text="date").pack()
date_entry=t.Entry(root)
date_entry.pack()

t.Label(root,text="Note").pack()
note_entry=t.Entry(root)
note_entry.pack()
subm_label=t.Label(root,text="",fg="green")
subm_label.pack()
amt_entry.focus()
amt_entry.bind("<Return>",lambda e: cat_entry.focus())
cat_entry.bind("<Return>",lambda e :date_entry.focus())
date_entry.bind("<Return>",lambda e :note_entry.focus())
note_entry.bind("<Return>",lambda e :submit())

def submit():
    amt=float(amt_entry.get())
    cat=cat_entry.get()
    date=date_entry.get()
    note=note_entry.get()

    add_expense(amt,cat,date,note)
    
    subm_label.config(text="Expense Added!")
    amt_entry.delete(0,t.END)
    cat_entry.delete(0,t.END)
    date_entry.delete(0,t.END)
    note_entry.delete(0,t.END)
t.Button(root,text="Add Expense",command=submit).pack()

def view_exp():
    data=all_expenses()
    for row in data:
        print(row)
t.Button(root,text="View Expenses",command=view_exp).pack()
t.Button(root,text="Show Graph",command=plot_exp).pack()

root.mainloop()