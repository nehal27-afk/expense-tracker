from database import connect

def add_expense(amount,category,date,note):
    con=connect()
    cur=con.cursor()

    cur.execute("INSERT INTO expense VALUES(NULL,?,?,?,?)",
                (amount,category,date,note))
    
    con.commit()
    con.close()