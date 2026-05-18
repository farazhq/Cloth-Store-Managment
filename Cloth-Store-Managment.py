import mysql.connector as sql

# Database connection
conn = sql.connect(user='root', passwd='root', host='localhost',  database='sure',auth_plugin="mysql_native_password")
if conn.is_connected():
    cur = conn.cursor()
    print("Connected to MySQL successfully.")


# ---------- FACULTY LOGIN ----------
def FACULTY_LOGIN():
    print("\n" * 5)
    print("*" * 50)
    print("1. CREATE LOGIN ID")
    print("2. LOGIN TO EXISTING ID")	
    print("*" * 50)
    
    ch = int(input("Enter your choice: "))
    
    if ch == 1:
        cur.execute('''
        CREATE TABLE IF NOT EXISTS user_table (
            username VARCHAR(25) PRIMARY KEY,
            passwrd VARCHAR(25) NOT NULL
        )
        ''')
        
        name = input("ENTER A USER NAME: ")
        passwd = input("ENTER A PASSWORD: ")
        
        ins = "INSERT INTO user_table (username, passwrd) VALUES (%s, %s)"
        cur.execute(ins, (name, passwd))
        conn.commit()
        print("\nLOGIN ID CREATED SUCCESSFULLY!")
    
    elif ch == 2:
        name = input("ENTER YOUR USER NAME: ")
        passwd = input("ENTER YOUR PASSWORD: ")
        
        cur.execute("SELECT * FROM user_table WHERE username=%s AND passwrd=%s", (name, passwd))
        if cur.fetchone() is None:
            print("!! INVALID USER NAME OR PASSWORD !!")
        else:
            print("SIGNED IN SUCCESSFULLY!")


# ---------- PRODUCT INSERTION ----------
def PRO_INSERTION():
    try:
        while True:
            PCODE = int(input("Enter product code: "))
            PNAME = input("Enter product name: ")
            PSIZE = input("Enter product size (S, M, L, XL, XXL): ")
            PCOST = int(input("Enter cost of product per piece: "))

            Rec = (PCODE, PNAME.upper(), PSIZE.upper(), PCOST)
            Cmd = "INSERT INTO FACULTY VALUES (%s, %s, %s, %s)"
            cur.execute(Cmd, Rec)
            conn.commit()

            print("PRODUCT ADDED SUCCESSFULLY\n")
            ch = input("Do you want to enter more records? (Y/N): ")
            if ch.lower() == 'n':
                break
    except Exception as e:
        print("Error:", e)


# ---------- PRODUCT UPDATION ----------
def PRO_UPDATION():
    try:
        cur.execute("SELECT * FROM FACULTY")
        S = cur.fetchall()
        print("\nDISPLAYING PRODUCT LIST...")
        print("*" * 60)
        print("%5s %10s %14s %10s" % ("PCODE", "PNAME", "PSIZE", "PCOST"))
        print("*" * 60)

        for i in S:
            print("%-10s %-15s %-10s %-10s" % (i[0], i[1], i[2], i[3]))

        A = int(input("\nEnter the PRODUCT CODE to update: "))

        found = False
        for i in S:
            i = list(i)
            if i[0] == A:
                found = True
                # Change Product Name
                ch = input("Change Product Name? (Y/N): ")
                if ch.lower() == 'y':
                    i[1] = input("Enter Product Name: ")

                # Change Product Size
                ch = input("Change Product Size? (Y/N): ")
                if ch.lower() == 'y':
                    i[2] = input("Enter Product Size: ")

                # Change Product Cost
                ch = input("Change Product Cost? (Y/N): ")
                if ch.lower() == 'y':
                    i[3] = int(input("Enter Product Cost: "))

                # Update the database
                cmd = "UPDATE FACULTY SET PNAME=%s, PSIZE=%s, PCOST=%s WHERE PCODE=%s"
                val = (i[1], i[2], i[3], i[0])
                cur.execute(cmd, val)
                conn.commit()
                print("PRODUCT LIST UPDATED")
                break

        if not found:
            print("Record not found")

    except Exception as e:
        print("Error:", e)


    


# ---------- PRODUCT DELETION ----------
def PRO_DELETE():
    try:
        cur.execute("SELECT * FROM FACULTY")
        S = cur.fetchall()

        print('DISPLAYING PRODUCT LIST...')
        print("*" * 60)
        print("%10s %15s %10s %10s"%("PCODE", "PNAME", "PSIZE", "PCOST"))
        print("*" * 60)
        for i in S:
            print("%10s %15s %10s %10s"%(i[0], i[1], i[2], i[3]))

        A = int(input("\nEnter the PRODUCT CODE to DELETE: "))
        cur.execute("DELETE FROM FACULTY WHERE PCODE=%s", (A,))
        conn.commit()
        if cur.rowcount > 0:
            print("PRODUCT DELETED SUCCESSFULLY.")
        else:
            print("Record not found.")
    except Exception as e:
        print("Error:", e)


# ---------- PRODUCT SEARCH ----------
def PRO_SEARCH():
    try:
        ch = int(input("Enter the PRODUCT CODE to search: "))
        cur.execute("SELECT * FROM FACULTY WHERE PCODE=%s", (ch,))
        rec = cur.fetchone()
        if rec:
            print("=" * 60)
            print("%10s %15s %10s %10s"%("PCODE", "PNAME", "PSIZE", "PCOST"))
            print("=" * 60)
            print("%10s %15s %10s %10s"%(rec[0], rec[1], rec[2], rec[3]))
        else:
            print("Record Not Found")
    except Exception as e:
        print("Error:", e)


# ---------- PRODUCT DISPLAY ----------
def PRO_DISPLAY():
    try:
        cur.execute("SELECT * FROM FACULTY")
        data = cur.fetchall()
        print("\nPRODUCT LIST")
        print("*" * 60)
        print("%10s %15s %10s %10s"%("PCODE", "PNAME", "PSIZE", "PCOST"))
        print("*" * 60)
        for i in data:
            print("%10s %15s %10s %10s"%(i[0], i[1], i[2], i[3]))
    except Exception as e:
        print("Error:", e)


# ---------- MAIN MENU ----------
def FACULTY_MENU():
    while True:
        print("\n" * 3)
        print("-" * 50)
        print("FACULTY ACCOUNT".center(50))
        print("-" * 50)
        print("1. LOGIN TO ACCOUNT")
        print("2. PRODUCT INSERTION")
        print("3. PRODUCT UPDATION")
        print("4. PRODUCT SEARCH")
        print("5. PRODUCT DELETION")
        print("6. PRODUCT LIST DISPLAY")
        print("7. EXIT")
        print("-" * 50)

        ch = int(input("Enter your choice: "))
        if ch == 1:
            FACULTY_LOGIN()
        elif ch == 2:
            PRO_INSERTION()
        elif ch == 3:
            PRO_UPDATION()
        elif ch == 4:
            PRO_SEARCH()
        elif ch == 5:
            PRO_DELETE()
        elif ch == 6:
            PRO_DISPLAY()
        elif ch == 7:
            print("EXITING...")
            break
        else:
            print("INVALID CHOICE!")

# ---------- USER LOGIN ----------
def USER_LOGIN():
    print("\n" * 5)
    print("*" * 50)
    print("1. CREATE LOGIN ID")
    print("2. LOGIN TO EXISTING ID")
    print("*" * 50)
    
    ch = int(input("Enter your choice: "))
    
    if ch == 1:
        conn = sql.connect(user='root', passwd='root', host="localhost", database='sure',auth_plugin="mysql_native_password")
        if conn.is_connected():
            cur = conn.cursor()
            cur.execute('''
            CREATE TABLE IF NOT EXISTS user_table (
                username VARCHAR(25) PRIMARY KEY,
                passwrd VARCHAR(25) NOT NULL
            )
            ''')
            name = input('ENTER A USER NAME: ')
            passwd = input('ENTER A 4 DIGIT PASSWORD: ')
            cur.execute("INSERT INTO user_table (username, passwrd) VALUES (%s, %s)", (name, passwd))
            conn.commit()
            print("\nLOGIN ID CREATED — CONGRATULATIONS!")
    
    elif ch == 2:
        conn = sql.connect(user='root', passwd='root', host='localhost', database='sure',auth_plugin="mysql_native_password")
        if conn.is_connected():
            cur = conn.cursor()
            name = input("ENTER YOUR USER NAME: ")
            passwd = input("ENTER YOUR 4 DIGIT PASSWORD: ")
            cur.execute("SELECT * FROM user_table WHERE username=%s AND passwrd=%s", (name, passwd))
            if cur.fetchone() is None:
                print("\nINVALID USERNAME OR PASSWORD!")
            else:
                print("\nSIGNED IN SUCCESSFULLY — CONGRATULATIONS!")



# ---------- STANDARD INSERTION (ADD TO CART) ----------
def STD_INSERTION():
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM FACULTY")
        S = cur.fetchall()

        if not S:
            print("FACULTY TABLE IS EMPTY — add products first!")
            return

        print("\nTHE DETAILS OF ITEMS IN THE SHOP")
        print("*" * 60)
        print("%10s %15s %10s %10s"%("PCODE", "PNAME", "PSIZE", "PCOST"))

        print("*" * 60)
        for i in S:
            print("%10s %15s %10s %10s"%(i[0],i[1],i[2],i[3]))
            
        print("\n!!!!! REMINDER !!!!!")
        print("ONLY ITEMS IN THE ABOVE TABLE CAN BE ADDED TO CART")

        while True:
            INO = int(input("\nEnter product code to add to cart: "))
            found = False
            for i in S:
                if i[0] == INO:
                    found = True
                    INAME, ISIZE, ICOST = i[1], i[2], i[3]
                    Rec = (INO, INAME.upper(), ISIZE.upper(), ICOST)
                    Cmd = "INSERT INTO STANDARD VALUES (%s, %s, %s, %s)"
                    cur.execute(Cmd, Rec)
                    conn.commit()
                    print("ITEM ADDED TO CART SUCCESSFULLY!")
                    break
            
            if not found:
                print("Product code not found in FACULTY table.")

            ch = input("Do you want to add more items? (Y/N): ")
            if ch.lower() == 'n':
                break

    except Exception as e:
        print("Error:", e)

def STD_SEARCH():
    try:
        cur=conn.cursor()
        cmd="select * from STANDARD"
        cur.execute(cmd)
        S=cur.fetchall()
        print('DISPLAYING THE ITEMS IN THE CART LIKE (ITEMNO, ITEM NAME, ITEM SIZE, ITEM COST) ....')
        print("\n \n \n\n\n\n")
        print("*"*100)
        F=" %15s %15s %15s %15s"
        print(F % ("INO","INAME", "ISIZE", "ICOST"))
        print("*"*100)
        for i in S:
            for j in i:
                print("%14s" % j, end="\t")
            print()
        print("\n \n \n\n\n\n")
        ch=input("Enter the Product Name to be searched... ")
        for i in S:
            if i[1]==ch:
                print("\n \n \n\n\n\n")
                print("*"*80)
                F="%15s %15s %15s %15s"
                print (F % ("INO", "INAME", "ISIZE","ICOST"))
                print("*"*80)
                for j in i:
                    print('%14s'%j,end="\t")
                print("\n \n \n\n\n\n")
                break
        else:
            print("Record Not found")
    except:
        print("Table doesn't exist")

def STD_DELETION():
    try:
        cur=conn.cursor()
        cmd="select * from STANDARD"
        cur.execute(cmd)
        S=cur.fetchall()
        print('DISPLAYING THE ITEMS IN THE CART ....................')
        print("\n \n \n \n \n \n")
        print("*"*100)
        F="%15s %15s %15s %15s"
        print(F % ("INO","INAME", "ISIZE","ICOST"))
        print("*"*100)
        for i in S:
            for j in i:
                print("%14s" % j, end="\t")
            print()
        print("\n \n \n \n \n \n")
        A=int(input("Enter the PRODUCT NUMBER of the PRODUCT whose details to be DELETED(ie INO). "))
        for i in S:
            i=list(i)
            if i[0]==A:
                cmd="delete from standard where ino=%s"
                val=(i[0],)
                cur.execute(cmd,val)
                conn.commit()
                print("PRODUCT DETAILS DELETED")
                break
        else:
            print("Record not found")
    except:
        print("No such Table")

def STD_DISPLAY():
    try:
        cur=conn.cursor()
        cmd="select * from STANDARD"
        cur.execute(cmd)
        S=cur.fetchall()
        print("\n \n \n \n \n \n")
        print("*"*100)
        F="%15s %15s %15s %15s "
        print(F % ("INO", "INAME", "ISIZE","ICOST"))
        print("*"*100)
        for i in S:
            for j in i:
                print("%14s" %j, end="\t")
            print()
        print("="*100)
        print("\n \n \n \n \n \n")
    except:
        print("Table doesn't exist")

def STD_AMOUNT():
    try:
        cur=conn.cursor()
        cmd="select SUM(ICOST) from STANDARD"
        cur.execute(cmd)
        print(cur.fetchall()[0])
        conn.close()
    except:
        print("Table does not exist")

def STD_SHIPMENT():
    ADDRESS=input("ENTER THE ADDRESS FOR THE ORDER TO BE SHIPPED:\n")
    print("\n")
    print(ADDRESS)
    print("\n \n \n")
    print("THANK YOU!!!!! ...... YOUR ORDER WILL BE SHIPPED SHORTLY")
    print("\n \n \n")

def STANDARD_MENU():
    while True:
        print("\n \n \n \n \n \n")
        print("-"*50)
        print('STANDARD ACCOUNT'.center(50))
        print('-'*50)
        print('1.LOGIN TO ACCOUNT')
        print('2.ADDING ITEMS TO THE CART')
        print('3.SEARCHING FOR A PARTICULAR ATTIRE IN THE CART')
        print('4.DELETING ITEMS FROM THE CART')
        print('5.DISPLAYING THE ITEMS IN CART')
        print('6.CALCULATING THE TOTAL AMOUNT')
        print('7.SHIPPING TO A PARTICULAR ADDRESS')
        print('8.EXIT')
        print("\n \n \n \n \n \n")
        ch=int(input('ENTER YOUR CHOICE:'))
        if ch==1:
            USER_LOGIN()
            move_in=input('PRESS ENTER TO CONTINUE ....................')
            print(move_in)
        elif ch==2:
            STD_INSERTION()
            move_in=input('PRESS ENTER TO CONTINUE ....................')
            print(move_in)
        elif ch==3:
            STD_SEARCH()
            move_in=input('PRESS ENTER TO CONTINUE ....................')
            print(move_in)
        elif ch==4:
            STD_DELETION()
            move_in=input("PRESS ENTER TO CONTINUE....................")
            print(move_in)
        elif ch==5:
            STD_DISPLAY()
            move_in=input("PRESS ENTER TO CONTINUE....................")
            print(move_in)
        elif ch==6:
            STD_AMOUNT()
            move_in=input('PRESS ENTER TO CONTINUE ....................')
            print(move_in)
        elif ch==7:
            STD_SHIPMENT()
            move_in=input("PRESS ENTER TO CONTINUE....................")
            print(move_in)
        elif ch==8:
            print("THANK YOU FOR SHOPPING WITH US....................")
            break
        else:
            print("ENTER A VALID CHOICE")

CH='y'
while (CH!='n'):
    print("\n \n \n \n \n \n")
    print("-"*50)
    print("WELCOME TO DOPE FASHION".center(50))
    print("-"*50)
    print('1. FACULTY ACCOUNT')
    print('2. STANDARD ACCOUNT')
    print('3. EXIT')
    print("\n \n")
    ch=int(input('Enter your choice:'))
    if ch==1:
        try:
            cur.execute('''
            CREATE TABLE IF NOT EXISTS FACULTY (
            PCODE INT PRIMARY KEY,
            PNAME VARCHAR(20),
            PSIZE VARCHAR(10),
            PCOST INT
            )
            ''') 
            print("Table 'FACULTY' created successfully.")
        except Exception as e:
            print("Error creating table:", e)
            input("PRESS ENTER TO CONTINUE...")
        FACULTY_MENU()
    elif ch==2:
        try:
            cur.execute('''
            CREATE TABLE IF NOT EXISTS STANDARD (
            INO INT PRIMARY KEY,
            INAME VARCHAR(20),
            ISIZE VARCHAR(10) NOT NULL,
            ICOST INT NOT NULL
            )
            ''')
            print("Table 'STANDARD' created successfully.")
        except Exception as e:
            print("Error creating table:", e)
            input("PRESS ENTER TO CONTINUE...")
        STANDARD_MENU()
    else:
        print("EXITING.....")
        break
    print("\n\n")
    print("DO YOU WANT TO CONTINUE Y/N?")
    CH=input("Enter your choice: ")
