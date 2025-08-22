import mysql.connector as sqltor
try:
    conn=sqltor.connect(host="localhost",port='6447',user="root",passwd="root")
    cur=conn.cursor()
    cur.execute("create database medical_shop")
    print("medical_shop NAMED DATABASE CREATED SUCCESSFULLY")
    
    a=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    b=a.cursor()
    b.execute("create table medicine(medicine_no integer(10),medicine_name varchar(200),price float(10),quantity integer(10))")
    b.execute("create table customer(cust_id varchar(100),cust_name varchar(200),address varchar(200),contact varchar(200))")
    b.execute("create table medicine_purchase(med_code varchar(50),cust_id varchar(100),med_name varchar(200),qty integer(10),d_o_pur varchar(12),pur_unitprice integer(10),total_pamount integer(10))")
    print("Customer and Medicine tables are created in Sql....")
except:
    if(conn.is_connected()):
        cur.close()
        conn.close()



def main_menu():
    while True:
        print("\t\t\t\t\t___________________________________________")
        print("\t\t\t\t\t*******************************************")
        print("\t\t\t\t\t*****WELCOME TO MEDICAL SHOP MANAGEMENT****")
        print("\t\t\t\t\t*******************************************")
        print("\t\t\t\t\t___________________________________________")
        print("\t\t\t\t\t")
        print("1. DETAILS OF CUSTOMERS")
        print("2. DETAILS OF MEDICINE")
        print("3. DETAILS OF BILL")
        choice=int(input("ENTER YOUR CHOICE : "))
        if choice==1:
            cust_menu()
        elif choice==2:
            med_purch()
        elif choice==3:
            bill_data()
        else:
            print("ERROR: INVALID CHOICE TRY AGAIN.....")
            conti=input("PRESS ENTER KEY TO CONTINUE")

def cust_menu():
    while True:
        print("\t\t\t\t\t    ___________________________________")
        print("\t\t\t\t\t    ********** CUSTOMER MENU **********")
        print("\t\t\t\t\t    ___________________________________")
        print("1. ADD CUSTOMER DETAILS")
        print("2. SHOW CUSTOMER DETAILS")
        print("3.SEARCH")
        print("4.DELETION OF RECORD")
        print("5.UPDATE CUSTOMER DETAILS")
        print("6.RETURN")
        choice=int(input("ENTER YOUR CHOICE : "))
        if choice==1:
            cust_details()
        elif choice==2:
            show_cust_details()
        elif choice==3:
            search_cust_details()
        elif choice==4:
            delete_cust_details()
        elif choice==5:
            edit_cust_details()
        elif choice==6:
            return 
        else:
            print("ERROR: INVALID CHOICE TRY AGAIN.....")
            conti=input("PRESS ENTER KEY TO CONTINUE")


def cust_details():
    while True:
        mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
        cursor=mycon.cursor()
        cust_id=input("Enter customer ID:")
        cust_name=input("Enter customer name:")
        address=input("Enter customer address:")
        contact=int(input("Enter customer contact no.:"))
        query="insert into customer (cust_id,cust_name,address,contact)values('{}','{}','{}',{})".format(cust_id,cust_name,address,contact)
        cursor.execute(query)
        mycon.commit()
        mycon.close()
        cursor.close()
        print("RECORD HAS BEEN SAVED IN CUSTOMER TABLE")
        break
    else:
        print("ERROR")

def show_cust_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    cursor.execute("select * from customer")
    print("\t\t\t\t\t","*"*55)
    print("\t\t\t\t\tCUST_ID  \tCUST_NAME  \tADDRESS  \t\tCONTACT")
    data=cursor.fetchall()
    for row in data:
        print("\t\t\t\t\t",row[0],'\t\t',row[1],'\t\t',row[2],'\t\t',row[3])
    print("\t\t\t\t\t","*"*55)
    
    

def search_cust_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("\nEnter customer ID: ")
    st="select * from customer where cust_id='%s' "%(ac)
    
    cursor.execute(st)
    data=cursor.fetchall()
    print("-"*25)
    for row in data:
        print("CUST_ID:   ",row[0])
        print("CUST_NAME: ",row[1])
        print("ADDRESS:   ",row[2])
        print("CONTACT:   ",row[3])
    print("-"*25)

def delete_cust_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("\nEnter customer ID:")
    st="delete from customer where cust_id='%s' "%(ac)
    cursor.execute(st)
    com=mycon.commit()
    print("Data deleted successfully")

def edit_cust_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    print("1.Edit customer name")
    print("2.Edit address")
    print("3.Edit contact")
    print("4.Return")
    print("\t\t\t__________________________________")
    choice=int(input("Enter Your Choice:"))
    if choice == 1:
          edit_name()
    elif choice == 2:
          edit_address()
    elif choice == 3:
          edit_contact()
    elif choice == 4:
          return
    else:
        print("Error:Invalid choice---")
        conti="Press any key to continue"

def edit_name():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter customer ID:")
    name=input("Enter correct name:")
    st="update customer set cust_name='%s'where cust_id='%s'"%(name,ac)
    cursor.execute(st)
    mycon.commit()
    print("Data updated successfully")
def edit_address():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter customer ID:")
    address2=input("Enter correct address:")
    st="update customer set address='%s'where cust_id='%s'"%(address2,ac)
    cursor.execute(st)
    mycon.commit()
    print("Data updated successfully")
def edit_contact():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter customer ID:")
    contact3=int(input("Enter correct contact no.:"))
    st="update customer set contact='%s'where cust_id='%s'"%(contact3,ac)
    cursor.execute(st)
    mycon.commit()
    print("Data updated successfully")





    






def med_purch():
    while True:
        print("\t\t\t\t\t    ___________________________________")
        print("\t\t\t\t\t    ****** MEDICINE PURCHASE MENU *****")
        print("\t\t\t\t\t    ___________________________________")
        print("1. ADD MEDICINE DETAILS")
        print("2. SHOW MEDICINE DETAILS")
        print("3. SEARCH")
        print("4. DELETION OF RECORD")
        print("5. UPDATE RECORD")
        print("6. RETURN")
        choice=int(input("ENTER YOUR CHOICE : "))
        if choice==1:
             med_details()
        elif choice==2:
             show_med_details()
        elif choice==3:
             search_med_details()
        elif choice==4:
             delete_med_details()
        elif choice==5:
             update_med_details()
        elif choice==6:
             return
        else:
            print("ERROR: INVALID CHOICE TRY AGAIN.....")
            conti=input("PRESS ENTER KEY TO CONTINUE")

def med_details():
    try:
       mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
       cursor=mycon.cursor()
       med_code=input("Medicine code:")
       cust_id=input("Customer id:")
       med_name=input("Medicine name:")
       
       qty=int(input("Quantity:"))
       d_o_pur=input("Date of purchase:")
       pur_unitprice=int(input("Purchase unit price:"))
       total_pamount=int(qty*pur_unitprice)
       print("Total purchase amount:%s"%(total_pamount))
       query="insert into medicine_purchase (med_code,cust_id,med_name,qty,d_o_pur,pur_unitprice,total_pamount)values('{}','{}','{}',{},'{}',{},{})".format(med_code,cust_id,med_name,qty,d_o_pur,pur_unitprice,total_pamount)
       cursor.execute(query)
       mycon.commit()
       mycon.close()
       cursor.close()
       print("RECORD HAS BEEN SAVED IN MEDICINE PURCHASE TABLE")
    except:
        print("ERROR")
def show_med_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    cursor.execute("select * from medicine_purchase")
    print("\t\t\t","*"*115)
    print("\t\t\tmed_code \t CUST_ID \t med_name  \t QUANTITY \t D_O_PURCH \t UNITPRICE \t TOTAL_AMOUNT")
    data=cursor.fetchall()
    for row in data:
        print("\t\t\t",row[0],'\t\t',row[1],'\t\t',row[2],'\t',row[3],'\t',row[4],'\t\t',row[5],'\t',row[6])
    print("\t\t\t","*"*115)
##    print("med_code CUST_ID med_name MODEL QUANTITY D_O_PURC UNITPRICE TOTAL_AMOUNT")
##    data=cursor.fetchall()
##    for row in data:
##        print(row)    

def search_med_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter Medicinal Code:")
    st="select * from medicine_purchase where med_code=%s"%(ac)
    cursor.execute(st)
    data=cursor.fetchall()
    for row in data:
        print(row)
       
def delete_med_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter Medicinal Code:")
    st="delete from medicine_purchase where med_code=%s"%(ac)
    cursor.execute(st)
    mycon.commit()
    print("Data deleted successfully")
    
def update_med_details():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    print("1.Edit Medicine name")
    print("2.Edit Quantity")
    print("3.Edit Purchase unit price")
    print("4.Return")
    print("\t\t\t__________________________________")
    choice=int(input("Enter Your Choice:"))
    if choice == 1:
        edit_medicinename()
    elif choice == 2:
        edit_qty()
    elif choice == 3:
        edit_pur_unitprice()
    elif choice == 4:
        return
    else:
        print("Error:Invalid choice---")
        conti="Press any key to continue"

def edit_medicinename():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter Medicinal code:")
    name=input("Enter correct Medicine name:")
    st="update medicine_purchase set med_name='%s' where med_code='%s'"%(name,ac)
    cursor.execute(st)
    mycon.commit()
    print("Data updated successfully")
def edit_qty():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter Medicinal code:")
    address2=input("Enter correct quantity:")
    st="update medicine_purchase set qty='%s'where med_code='%s'"%(address2,ac)
    cursor.execute(st)
    mycon.commit()
    print("Data updated successfully")
def edit_pur_unitprice():
    mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
    cursor=mycon.cursor()
    ac=input("Enter Medicinal code:")
    contact3=int(input("Enter correct unit price:"))
    st="update medicine_purchase set pur_unitprice='%s'where med_code='%s'"%(contact3,ac)
    cursor.execute(st)
    mycon.commit()
    print("Data updated successfully")



    
    



def bill_data():
   mycon=sqltor.connect(host="localhost",port='6447',user="root",passwd="root",database="medical_shop")
   cursor=mycon.cursor()
   o="y"
   while(o=="y" or o=="Y"):
      print("\t\t\t\t\t\t******MEDICINE SHOP BILL******")
      print("\t\t\t\t\t\t*********TAX # INVOICE********")
      print("\t\t\t\t\t\t***SHOP NO.4 RATANLAL NAGAR***")
      print("\t\t\t\t\t\t************KANPUR************")
      print("\t\t\t\t\t\t****MOBILE NO.:-8421468850****")   
      print("PRESS *1* TO MAKE BILL")
      print("PRESS *2* TO SHOW BILL")
      print("PRESS *3* TO EXIT")
      c=int(input("\t\t\tENTER YOUR CHOICE:"))
      if c==1:
         print("\t\t\t\t\tMEDICINE SHOP BILL")
         date=input("Date:")
         impt=int(input("NO.OF MEDICINE PURCHASE:"))
         print("DETAILS OF CUSTOMER")
         customer=str(input("CUSTOMER'S NAME:Mr./Miss:"))
         address=str(input("CUSTOMER'S ADDRESS:"))
         mobileno=int(input("CUSTOMER'S NO.:"))
         total=0 
         maxitem=41 # maximum  number of items can be purchased at a time 
         if(impt<=maxitem):
            for a in range(1,impt+1):
               print("SERIAL NO.:",a)
               i=str(input("ENTER MEDICINE NAME:"))
               rate=float(input("ENTER PRICE:"))
               qty=int(input("ENTER QUANTITY:"))
               value=qty*rate # total  price of product with no. of quantity 
               print("Total price:",value)  # total  amount of particular product
               total=total+value # total  amount of all products
               sql="insert into medicine (medicine_no,medicine_name,price,quantity) values({},'{}',{},{})".format(a,i,rate,qty)
               cursor.execute(sql)
               mycon.commit()
            print("\t____________________________________________________________________________________________________")   
            print("\t\t\t\t\tMEDICAL SHOP BILL")
            print("CUSTOMER NAME:%s\t\t\t\t\t\t\t\t DATE=:%s"%(customer,date))
            print("CUSTOMER ADDRESS:%s"%(address))
            print("CUSTOMER CONTACT NO.:%s"%(mobileno))
            print("\t\t\t\t\t\t\t\t")
            print("\t\t\t\t\t\t\t\t")
            print("\tMEDICINES Purchased Till Now:")
            print("\t\t\t\t\t\t\t\t")
            cursor.execute('select * from medicine')
            print("MEDNO MEDNAME PRICE QUANTITY")
            data=cursor.fetchall()
            for row in data:
               print(row)
            print("\t\t\t\t\t\t\t\t\t\t\tTotal Amount:",total)
            gst=18/100
            gtax=total*gst #gst taxed amount
            price=total+gtax # total amount of all products after adding gst 
            if(total<1200):
               print("\t\t\t\t\t\t\t\t\t\tPAYABLE AMOUNT(inc.GST):",price)
            elif(total>=1200 and total<=4000):
               discount=5/100
               dprice=total*discount # discount amount
               print("\t\t\t\t\t\t\t\t\t\tPAYABLE AMOUNT(inc.GST):",price-dprice)
            elif(total>4000 and total<=7000):
               discount=15/100
               dprice=total*discount
               print("\t\t\t\t\t\t\t\t\t\tPAYABLE AMOUNT(inc.GST):",price-dprice)
            elif(total>7000 and total<=12000):
               discount=20/100
               dprice=total*discount
               print("\t\t\t\t\t\t\t\t\t\tPAYABLE AMOUNT(inc.GST):",price-dprice)
            elif(total>12000):
               discount=25/100
               dprice=total*discount
               print("\t\t\t\t\t\t\t\t\t\tPAYABLE AMOUNT(inc.GST):",price-dprice)
         else:
            print(" Sorry You Can Only Buy 41 Items At A Time")
      elif c==2:
            print("\tMedicines Purchased Till Now:")
            print("\t\t\t\t\t\t\t\t")
            cursor.execute('select * from medicine')
            print("\t\t","*"*55)
            print("\t\tMED_NO  \tMED_NAME  \tPRICE  \t  QUANTITY")
            data=cursor.fetchall()
            for row in data:
                print("\t\t",row[0],'\t\t',row[1],'\t\t',row[2],'\t     ',row[3])
                print("\t\t","*"*55)

      elif c==3:
         return
      else:
         print("PLEASE ENTER A VALID CHOICE")
      print("\t\t\t\t\t*******THANK YOU*******")
      print("\t\t\t\t\t******stay healthy*****")
      print("\t\t\t\t\t***SHOP NO.4 RATANLAL NAGAR***")
      print("\t\t\t\t\t************KANPUR************")
      print("\t\t\t\t\t****MOBILE NO.:-8421468850****")   
      print("\t\t\t\t\t*****NINJAFAME@gmail.COM*****")
      o=input("want to run again y/n or Y/N:")

main_menu()

