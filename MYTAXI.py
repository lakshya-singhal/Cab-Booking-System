design1="+----------+----------+----------+------------------------------------------------------------------------+----------+----------+----------+----------+"
design2="+------------------------------------------------------------------------+----------+----------+----------+----------+----------+----------+----------+"
tb="\t\t\t\t\t\t\t\t\t\t\t\t\t"

def menu1(): 
    import time
    while True: 
        createdatabase()
        createtable()
        print(f"\n\n{design1}")
        print(f"\n{tb}+----------------------+")
        print(f"{tb}| Welecome! To MY_TAXI |")
        print(f"{tb}+----------------------+\n")
        print(f"{design1}")
        print(f"{tb}For Customer Login Enter 1.")
        print(f"{tb}For Customer Signup Press 2.")
        print(f"{tb}Enter 0 to Exit.")
        print()
        try: 
            choi= int(input("Enter Your Choice: "))      
            print()
        except ValueError: 
            print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
            time.sleep(5)
            continue
        if choi==0: 
            print(f"{design1}")
            print(f"{tb}The program is closing!")
            print(f"{tb}Take a RIDE again!!")
            print(f"{design1}")
            break
        elif choi==1: 
            menu_login()
        elif choi==2: 
            menu_signin()
                
def menu_login(): 
    import mysql.connector as msql
    import time
    db=msql.connect(user='root',passwd='spd007',host='localhost',database='CBSDB')
    cur=db.cursor()
    while True: 
        username=input("Please enter your username: ")
        pas=input("Please enter your password: ")
        cur.execute("SELECT USERNAME,PASSW FROM LOGIN;")
        F=cur.fetchall()
        db.commit()
        tr=0
        for i in F: 
            if username not in i: 
                tr=0
                continue
            else: 
                tr=1 
                break 
        if (f'{username}',f'{pas}') in F: 
            for i in F: 
                if username==i[0]: 
                    if i[0]!=username and i[1]!=pas: 
                        continue  
                    elif i[0]==username and i[1]==pas: 
                        login(username,pas)
                        break 
        elif tr==1: 
            print(f"{tb}Wrong Username or Password")
            time.sleep(4)
            break
        else: 
            print(f"{tb}Please Sign Up before logging in!!")
            time.sleep(2) 
        break

def createdatabase(): 
    import mysql.connector as msql
    db=msql.connect(user='root',passwd='spd007',host='localhost')
    cur=db.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS CBSDB;")
    db.commit()
    
def createtable(): 
    import mysql.connector as msql
    db=msql.connect(user='root',passwd='spd007',host='localhost',database='CBSDB')
    cur=db.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS LOGIN(
                USERNAME VARCHAR(50),
                PASSW VARCHAR(50),
                NAME VARCHAR(50),
                PHONE VARCHAR(50),
                ADDR VARCHAR(256),
                EMAIL VARCHAR(50));""") 
    db.commit()
    cur.execute("""CREATE TABLE IF NOT EXISTS BOOKING(
              UNIQUE_ID INT AUTO_INCREMENT PRIMARY KEY,
              USERNAME varchar(255),
              PASSWORD varchar(255),
              NAME varchar(255),
              ADDRS varchar(255),
              DESTIN varchar(255),
              DISTANCE INT,
              PEOPLE varchar(255),
              TRIP_TYPE varchar(255),
              PHNO varchar(13),
              DATE date,
              TIME time,
              TYPE_CAB varchar(255),
              COST varchar(255));""")
    db.commit()
       
def login(username,pas): 
    import mysql.connector as msql
    import time
    db=msql.connect(user='root',passwd='spd007',host='localhost',database='CBSDB')
    cur=db.cursor()
    print(f"{tb}\n{design1}")
    print(f"{tb}Succesfully Logged In")
    print(f"{design1}")
    while True: 
        print(f"{design1}")
        print(f"\n{tb}+------+")
        print(f"{tb}| MENU |")
        print(f"{tb}+------+\n")
        print(f"{tb}To Book a New CAB press    1.")
        print(f"{tb}To see past Bookings press 2.")
        print(f"{tb}To see your profile press  3.")
        print(f"{tb}To cancel a booking press  4.")
        print(f"{tb}To exit press              0.\n")
        print(f"{design1}")
        try: 
            ch=int(input("\nEnter Your Choice: "))
        except ValueError: 
            print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
            time.sleep(5)
            continue
        print(f"{design1}\n")
        if ch==1: 
            while True: 
                print(f"{design2}")
                name=input("Please Enter Your Full Name: ")
                if len(name)>5: 
                    name=next_line(name)    
                else: 
                    pass
                print(f"{design2}")
                adr=input("Please Enter your starting address: ")
                if len(adr)>7: 
                    adr=next_line(adr)    
                else: 
                    pass
                print(f"{design2}")
                des=input("Please Enter your destination address: ")
                if len(des)>7: 
                    des=next_line(des)    
                else: 
                    pass
                print(f"{design2}")
                try: 
                    dis=int(input("Please Enter distance between starting and destination address in KM: "))
                except ValueError: 
                    print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                    time.sleep(5)
                    continue
                print(f"{design2}")
                if dis<10: 
                    print(f"{tb}We do not provide Cabs under 10km distance!")
                    time.sleep(4)
                    continue
                if dis>4000: 
                    print(f"{tb}We do not provide Cabs that far!")
                    time.sleep(4)
                    continue
                else: 
                    pass
                try: 
                    ppl=int(input("Please Enter number of passengers: "))
                except ValueError: 
                    print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                    time.sleep(5)
                    continue
                if ppl>4:
                    print("Only 4 people can travel in a cab!")
                    continue
                else:
                    pass
                print(f"{design2}")
                print(f"{tb}\nPlease Enter 1. for One Way Trip\nPlease Enter 2. for Round Trip")
                try: 
                    ttype=int(input("Enter Your Choice: "))
                except ValueError: 
                    print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                    time.sleep(5)
                    continue
                print(f"{design2}")
                phno=input("Please Enter you phone number: ")
                if len(phno)>13: 
                    print("Please Enter a Valid Phone Number!!")
                    continue
                elif len(phno)<5: 
                    print("Please Enter a Valid Phone Number!!")
                    continue
                else: 
                    pass
                print(f"{design2}")
                date=input("Please Enter Date of Departure in the format YYYY,MM,DD: ")
                print(f"{design2}")
                time=input("Please enter time in the format HH: MM: SS in 24hr format: ")
                print(f"{design2}")
                print("Please select type of cab.")
                print("1.Classic with A.C. and free wifi.")
                print("2.Premimum Sedan with comfortable seats and features of classic.")
                print("3.Luxurious SUV for group travels.")
                try: 
                    n=int(input("\nEnter Your Choice: "))
                except ValueError: 
                    print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                    time.sleep(5)
                    continue
                print(f"{design2}")
                if ttype==1: 
                    tt=1
                    ttr="OneWayTrip"
                elif ttype==2: 
                    tt=2
                    ttr="RoundTrip"
                else: 
                    print(f"{tb}Wrong Input!!")
                    continue
                a=n-1
                cabt=["Classic","Premium","Luxurious"]
                comf=[300,600,900]
                confirm=input("Do you confirm all entries(y/n): ")
                if confirm=="y"or confirm=="Y": 
                    costtot=compu_price(ppl,dis,tt,comf[a]) 
                    while True: 
                        print(f"The cost of travel is '{costtot}'.")
                        print("\nTo change type of cab press 1.\nTo continue and finish your booking press 2.\n")  
                        try: 
                            c1=int(input("Enter Your Choice: "))
                            print(f"{design2}")
                        except ValueError: 
                            print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                            time.sleep(5)
                            continue
                        if c1==1: 
                            print("\nPlease select type of cab: ")
                            print("1.Classic with A.C. and free wifi.")
                            print("2.Premimum Sedan with comfortable seats and features of classic.")
                            print("3.Luxurious SUV for group travels.")
                            try: 
                                n2=int(input("\nEnter Your Choice: "))
                            except ValueError: 
                                print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                                time.sleep(5)
                                continue
                            print(f"{design2}")
                            a=n2-1
                            costtot=compu_price(ppl,dis,tt,comf[a])
                            continue
                        elif c1==2: 
                            try: 
                                cur.execute(f"""INSERT INTO BOOKING
                                (USERNAME,PASSWORD,NAME,ADDRS,DESTIN,DISTANCE,
                                PEOPLE,TRIP_TYPE,PHNO,DATE,TIME,TYPE_CAB,COST) 
                                VALUES('{username}','{pas}','{name}','{adr}','{des}',
                                {dis},'{ppl}','{ttr}','{phno}','{date}',
                                '{time}','{cabt[a]}','{costtot}');""")
                            except: 
                                print(f"{tb}Please enter date and time values in correct format!!")
                                aa=0
                                break
                            print(f"{design1}")
                            print(f"{tb}Conglratulations!! Your Booking is Confirmed!!!")
                            print(f"Total Cost of Your Booking is {costtot}")
                            print(f"{design1}\n")
                            db.commit()
                            aa=1
                            break
                        else: 
                            print(f"{tb}Enter a Valid Choice!!")
                            continue     
                    if aa==1: 
                        break
                    elif aa==0: 
                        continue
                else: 
                    print(f"{tb}Do you want to continue or go back?\nPress 1. to continue\nPress 2. to go back")
                    try: 
                        cho=int(input("Enter Your Choice"))
                    except ValueError: 
                        print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                        time.sleep(5)
                        continue
                    if cho==1: 
                        continue
                    else: 
                        break
            continue                     
        if ch==2: 
            cur.execute("SELECT UNIQUE_ID,USERNAME,NAME,ADDRS,DESTIN,DISTANCE,PEOPLE,TRIP_TYPE,PHNO,DATE,TIME,TYPE_CAB,COST FROM BOOKING;")
            F=cur.fetchall()
            print(f"{tb}Your Past Bookings are listed below: \n")
            if F==[]: 
                print(f"{design1}")
                print(f"\n{tb}Nothing to see here\n")
                print(f"{design1}")
                time.sleep(4)   
            else: 
                show()
            continue           
        if ch==3: 
            cur.execute(f"SELECT USERNAME,NAME,PHONE,ADDR,EMAIL FROM LOGIN WHERE username LIKE '{username}';")
            ab=cur.fetchall()
            db.commit()
            for i in ab: 
                print(f"{design1}")
                print(f"\n{tb}+------------+")
                print(f"{tb}|Your Profile|")
                print(f"{tb}+------------+\n")
                print(f"{tb}NAME: {i[1]}")
                print(f"{tb}USER NAME: {i[0]}")
                print(f"{tb}PHONE NUMBER: {i[2]}")
                print(f"{tb}ADDRESS: {i[3]}")
                print(f"{tb}EMAIL ID: {i[4]}\n")
                print(f"{design1}")
            print(f"{tb}To change any details press  1.")  
            print(f"{tb}To delete your account press 2.")
            print(f"{tb}To go back press             0.")
            print(f"{design1}")
            try: 
                ch_1=int(input("Enter Your Choice: "))
            except ValueError: 
                print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                time.sleep(5)
                continue
            if ch_1==0: 
                continue
            if ch_1==1: 
                while True: 
                    print(f"{design1}")
                    print(f"{tb}To change name press           1.")
                    print(f"{tb}To change phone number press   2.")
                    print(f"{tb}To change address press        3.")
                    print(f"{tb}To change email address press  4.")
                    print(f"{tb}To change password press       5.")
                    print(f"{tb}To exit press                  0.")
                    print(f"{design1}")
                    try: 
                        ch_2=int(input("Enter Your Choice: "))
                    except ValueError: 
                        print(f"{tb}\nPlease Enter a Valid Choice!!\n")
                        time.sleep(5)
                        continue
                    if ch_2==0: 
                        break
                    if ch_2==1: 
                        print(f"{design2}")
                        xyz=input("Please enter new name: ")
                        pa=input("Please enter password: ")
                        print(f"{design1}")
                        sql=f"UPDATE LOGIN SET NAME='{xyz}' WHERE username LIKE '{username}';"
                        check_passw(sql,username,pa,xyz)
                        print(f"{tb}Successfully Changed Name ")
                        break
                    if ch_2==2: 
                        print(f"{design2}")
                        xyz=input("Please enter new phone number: ")
                        pa=input("Please enter password: ")
                        print(f"{design1}")
                        sql=f"UPDATE LOGIN SET PHONE='{xyz}' WHERE username LIKE '{username}';"
                        check_passw(sql,username,pa,xyz)
                        print(f"{tb}Successfully Changed Phone Number")
                        break
                    if ch_2==3: 
                        print(f"{design2}")
                        xyz=input("Please enter new address: ")
                        pa=input("Please enter password: ")
                        print(f"{design1}")
                        sql=f"UPDATE LOGIN SET ADDR='{xyz}' WHERE username LIKE '{username}';"
                        check_passw(sql,username,pa,xyz)
                        print(f"{tb}Successfully Changed Address")
                        break
                    if ch_2==4: 
                        print(f"{design2}")
                        xyz=input("Please enter new email: ")
                        pa=input("Please enter password: ")
                        print(f"{design1}")
                        sql=f"UPDATE LOGIN SET EMAIL='{xyz}' WHERE username LIKE '{username}';"
                        check_passw(sql,username,pa,xyz)
                        print(f"{tb}Successfully Changed Email")
                        break
                    if ch_2==5: 
                        print(f"{design2}")
                        pa=input("Please enter old password: ")
                        xyz=input("Please enter new password: ")
                        xyz1=input("Please enter new password again: ")
                        print(f"{design1}")
                        if xyz==xyz1: 
                            sql=f"UPDATE LOGIN SET PASSW='{xyz}' WHERE username LIKE '{username}';"
                            check_passw(sql,username,pa,xyz)
                            print(f"{tb}Successfully Changed Password")
                            break
                        else: 
                            print(f"{tb}Password Does not match!!")
                            print(f"{tb}Please Try Again\n\n")                          
                            time.sleep(3)
                continue
            if ch_1==2: 
                print(f"{tb}Do you really want to delete your account?")
                co=input("(y/n): ")
                if co=="y" or co=="Y": 
                    print(f"{design2}")
                    pp=input("Please Enter your Password to Confirm: ")
                    xyz=username
                    sql=f"DELETE FROM BOOKING WHERE USERNAME LIKE '{xyz}';"
                    check_passw(sql, username, pp, xyz)
                    cur.execute(f"DELETE FROM LOGIN WHERE USERNAME LIKE '{username}';")
                    db.commit()
                    print(f"{tb}You have successfully deleted your profile =-)")
                    print(f"{design1}")
                    time.sleep(4)
                    break
                break
            else: 
                print(f"{tb}Enter a Valid Choice!!")
                time.sleep(3)
                continue
        if ch==4: 
            print(f"{tb}Do you really want to cancel a booking?")
            conf=input("(y/n): ")
            if conf=="Y" or conf=="y": 
               show()
               try: 
                   uq=int(input("Enter unique ID of booking to be cancelled: "))
               except ValueError: 
                   print(f"{tb}\nPlease Enter a Valid Choice!!\n\n")
                   time.sleep(5)
                   continue
               p=input("Please Enter your Password to Confirm: ")
               xyz=uq
               cur.execute(f"SELECT UNIQUE_ID FROM BOOKING WHERE USERNAME LIKE '{username}'")
               f=cur.fetchall()
               if (uq,) in f:
                   for i in f:
                       if i[0]!=uq:
                           continue
                       elif i[0]==uq:
                           sql2=f"DELETE FROM BOOKING WHERE UNIQUE_ID={xyz}"
                           check_passw(sql2, username, p, xyz)
                           print(f"Booking with Unique ID {uq} has been Cancelled")
                           break
               else:
                   print("No Booking Found With the UID Eneterd!")
               continue
        if ch==0: 
            break      
        else: 
            print(f"{tb}Enter a valid choice!!")

def next_line(abc): 
    a=''
    ab=''
    for i in abc: 
        a=a+i
        if i!=' ': 
            continue
        else: 
            a=a+'\n'
            ab=ab+a
            a=''
    ab=ab+a
    return ab            
            
def check_passw(sql,username,pa,xyz): 
    import mysql.connector as msql
    import time
    db=msql.connect(user='root',passwd='spd007',host='localhost',database='CBSDB')
    cur=db.cursor()
    cur.execute(f"SELECT PASSW FROM LOGIN WHERE username LIKE '{username}';")
    ff=cur.fetchall()
    for i in ff: 
        if i[0]==pa: 
            cur.execute(sql)
            db.commit()
            break
        else: 
            print(f"{tb}Wrong password!!!")
            time.sleep(5)
            break
        
def show(): 
    import mysql.connector as msql
    from tabulate import tabulate
    db=msql.connect(user='root',passwd='spd007',host='localhost',database='CBSDB')
    cur=db.cursor()
    sql="SELECT UNIQUE_ID,USERNAME,NAME,ADDRS,DESTIN,DISTANCE,PEOPLE,TRIP_TYPE,PHNO,DATE,TIME,TYPE_CAB,COST FROM BOOKING;"
    cur.execute(sql)
    f=cur.fetchall()
    h=['UID','USERNAME','NAME','ADDRESS','DESTINATION','DISTANCE','PEOPLE','TRIP TYPE','PHONE','DATE','TIME','TYPE CAB','COST']
    data=list(f)
    print(tabulate(data,headers=h,tablefmt="pretty"))

def menu_signin(): 
    import mysql.connector as msql
    db=msql.connect(user='root',passwd='spd007',host='localhost',database='CBSDB')
    cur=db.cursor()
    while True: 
        print(f"{design2}")
        username=input("Enter your desired username: ")
        cur.execute("SELECT * FROM LOGIN;")
        f=cur.fetchall()
        db.commit()
        if f!=[]: 
            for i in f: 
                if username==i[0]: 
                    a=1
                else: 
                    a=0           
            if a==1: 
                print(f"{tb}Username already exists, Please try another username.")
                print(f"{design1}")
            elif username.isspace() or username=="": 
                print(f"{tb}Please Enter a Valid Username!!")
                print(f"{design1}")
            else:    
                signup(username)
                break
        else: 
            signup(username)
            break
            
def signup(username): 
    import mysql.connector as msql
    import time
    db=msql.connect(user='root',passwd='spd007',host='localhost',database='CBSDB')
    cur=db.cursor()
    print(f"{design2}")
    pas=input("Enter your desired password: ")
    print(f"{design2}")
    pas1=input("Please retype your password: ")
    print(f"{design2}")
    nm=input("Enter Your Full Name: ")
    print(f"{design2}")
    phno=input("Enter your moblie no. with country code: ")
    print(f"{design2}")
    addr=input("Enter your home address: ")
    print(f"{design2}")
    email=input("Enter your email address: ")
    print(f"{design1}")
    if pas1==pas: 
        cur.execute(f"""INSERT INTO LOGIN VALUES(
            '{username}','{pas}','{nm}','{phno}','{addr}','{email}');""")
        db.commit()
        print(f"{tb}You have successfully signed up!")  
        print(f"{design1}")
    else: 
        print(f"{tb}\n\nBoth passwords DONT! MATCH")
        time.sleep(5)
        print(f"{tb}\nPlease try again\n")
        print(f"{design1}")
    
def compu_price(ppl,dis,tt,comf): 
    cost=(((ppl*100)+(dis*7)+comf)*tt)
    tax=(18/100)*cost
    tocost=cost+tax
    return tocost

menu1()       