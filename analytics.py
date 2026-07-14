from database import connect
import matplotlib.pyplot as plot
from collections import defaultdict

def all_expenses():
    con=connect()
    cur=con.cursor()

    cur.execute("SELECT * FROM expense")
    data=cur.fetchall()

    con.close()
    return data
def category_summary():
    con=connect()
    cur=con.cursor()

    cur.execute("SELECT category,amount FROM expense")
    data=cur.fetchall()

    con.close()
    
    summary= defaultdict(float)
    for category,amount in data:
        summary[category]+=amount
    return summary

def plot_exp():
    summary=category_summary()
    plot.bar(summary.keys(),summary.values())
    plot.title("Spending by Category")
    plot.xlabel("Category")
    plot.ylabel("Amount")
    plot.show()

def budget(limit):
    data=all_expenses()
    total=sum([row[1] for row in data])
    if total>limit:
        print("Budget exceeded!!")
        print(f"You have spent Rs.{total}")
    else:
        print(f"Remaining : Rs.{limit-total}")