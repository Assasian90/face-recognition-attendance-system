from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox 
import mysql.connector
import cv2

class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1200x750+0+0")
        self.root.title("Face Recognition System")


        #variables
        self.var_dept=StringVar()
        self.var_Course=StringVar()
        self.var_Year=StringVar()
        self.var_Semester=StringVar()
        self.var_ID=StringVar()
        self.var_Name=StringVar()
        self.var_Div=StringVar()
        self.var_Roll=StringVar()
        self.var_gender=StringVar()
        self.var_DOB=StringVar()
        self.var_Email=StringVar()
        self.var_Phone=StringVar()
        self.var_Address=StringVar()
        self.var_Teacher=StringVar()
        self.var_Photo=StringVar()

        # background image
        bg_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\bg.jpeg")
        bg_img=bg_img.resize((1200,750),Image.LANCZOS)
        self.bg_photo=ImageTk.PhotoImage(bg_img)
        bg_label=Label(self.root,image=self.bg_photo)
        bg_label.place(x=0,y=0,width=1200,height=750)

        #Title
        title_label=Label(
            bg_label,
            text="Student DETAILS",
            font=("Times New Roman",35,"bold"),
            bg="black",
            fg="red"
        )
        title_label.place(x=0,y=20,width=1200,height=60)


        #main frame
        main_frame=Frame(bg_label,bd=2,background="black")
        main_frame.place(x=50,y=100,width=1100,height=600)

        #left_label_frame
        left_frame=LabelFrame(
            main_frame,
            bd=2,
            relief=RIDGE,
            text="Student Details",
            font=("Times New Roman",12,"bold"),
            background="red"
        )
        left_frame.place(x=10,y=20,width=530,height=550)

        left_student_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\Student Details.jpeg")
        left_student_img=left_student_img.resize((520,120),Image.LANCZOS)
        self.left_photo_student=ImageTk.PhotoImage(left_student_img)
        left_f_label=Label(left_frame,image=self.left_photo_student)
        left_f_label.place(x=5,y=0,width=515,height=120)

        #Current_course
        Course_frame=LabelFrame(
            left_frame,
            bd=2,
            bg="black",
            relief=RIDGE,
            text="Current Course Info",
            font=("Times New Roman",12,"bold"),
            fg="red"
            )
        Course_frame.place(x=5,y=125,width=515,height=80)

        #Department
        dep_label=Label(Course_frame,text="Department:",font=("Times New Roman",12,"bold"),state="active",bg="black",fg="red")
        dep_label.grid(row=0,column=0,padx=2)

        dep_combo=ttk.Combobox(Course_frame,textvariable=self.var_dept,font=("Times New Roman",12,"bold"),width=15)
        dep_combo["values"]=("Select Department","Computer","IT","Civil","Mechanical","Electronics")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=5,sticky=W)

        #Course
        Course_label=Label(Course_frame,text="Course:",font=("Times NEw Roman",12,"bold"),state="active",bg="black",fg="red")
        Course_label.grid(row=0,column=2,padx=2,pady=5,sticky=W)
        Course_combo=ttk.Combobox(Course_frame,textvariable=self.var_Course,font=("Times New Roman",12,"bold"),width=15)
        Course_combo["values"]=("Select Course","B.Tech","BCA","BSC","BBA")
        Course_combo.current(0)
        Course_combo.grid(row=0,column=3,padx=2,sticky=W)


        #year
        year_label=Label(Course_frame,text="Year:",font=("times new roman",12,"bold"),state="active",bg="black",fg="Red")
        year_label.grid(row=1,column=0,padx=2,pady=5,sticky=W)
        year_combo=ttk.Combobox(Course_frame,textvariable=self.var_Year,font=("Times new Roman",12,"bold"),width=15)
        year_combo["values"]=("Select Year","1st","2nd","3rd","4th","5th")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,sticky=W)

        #semester
        Semester_label=Label(Course_frame,text="Select semester:",font=("times new Roman",12,'bold'),state="active",bg="black",fg="red")
        Semester_label.grid(row=1,column=2,padx=2,pady=5,sticky=W)
        Semester_Combo=ttk.Combobox(Course_frame,textvariable=self.var_Semester,font=("Times New Roman",12,"bold"),width=15)
        Semester_Combo["values"]=("Select semester","1st","2nd","3rd","4th","5th","6th","7th","8th")
        Semester_Combo.current(1)
        Semester_Combo.grid(row=1,column=3,padx=2,sticky=W)

        #student info box
        Student_info_frame=LabelFrame(
            left_frame,
            bd=2,
            bg="black",
            relief=RIDGE,
            text="Student Information",
            font=("Times New Roman",12,"bold"),
            fg="red"
        )
        Student_info_frame.place(x=5,y=210,width=515,height=310)


        #student_ID
        student_id_label=Label(Student_info_frame,text="Student_ID:",font=("Times New Roman",12,"bold"),state="active")
        student_id_label.grid(row=0,column=0,padx=2,pady=5,sticky=W)
        student_entry=Entry(Student_info_frame,textvariable=self.var_ID,font=("times New Roman",12,"bold"),width=15)
        student_entry.grid(row=0,column=1,padx=2,pady=5,sticky=W)


        #student Name
        student_name_label=Label(Student_info_frame,text="Student Name:",font=("Times New Roman",12,"bold"),state="active")
        student_name_label.grid(row=0,column=2,padx=2,pady=5,sticky=W)
        student_Name_entry=Entry(Student_info_frame,textvariable=self.var_Name,font=("times new roman",12,"bold"),width=15)
        student_Name_entry.grid(row=0,column=3,padx=2,pady=5,sticky=W)


        #Class Divison
        Class_label=Label(Student_info_frame,text="Class Division",font=("times New Roman",12,"bold"),state="active")
        Class_label.grid(row=1,column=0,padx=2,pady=5,sticky=W)
        Division_Combo=ttk.Combobox(Student_info_frame,textvariable=self.var_Div,font=("Times New Roman",12,"bold"),width=15)
        Division_Combo["values"]=("Select Division","A","B","C")
        Division_Combo.current(0)
        Division_Combo.grid(row=1,column=1,padx=2,pady=5,sticky=W)


        #roll No
        Roll_no_label=Label(Student_info_frame,text="Roll No:",font=("Times New Roman",12,"bold"),state="active")
        Roll_no_label.grid(row=1,column=2,padx=2,pady=5,sticky=W)
        Roll_no_entry=Entry(Student_info_frame,textvariable=self.var_Roll,font=("Times New Roman",12,"bold"),width=15)
        Roll_no_entry.grid(row=1,column=3,padx=2,pady=5,sticky=W)


        #Gender
        Gender_label=Label(Student_info_frame,text="Gender:",font=("Times New Roman",12,"bold"),state="active")
        Gender_label.grid(row=2,column=0,padx=2,pady=5,sticky=W)
        Gender_Combo=ttk.Combobox(Student_info_frame,textvariable=self.var_gender,font=("Times New Roman",12,"bold"),width=15)
        Gender_Combo["values"]=("Enter Your Gender","M","F","Other")
        Gender_Combo.current(0)
        Gender_Combo.grid(row=2,column=1,padx=2,pady=5,sticky=W)


        #DOB
        DOB_Label=Label(Student_info_frame,text="D.O.B:",font=("Times New Roman",12,"bold"),state="active")
        DOB_Label.grid(row=2,column=2,padx=2,pady=5,sticky=W)
        DOB_entry=Entry(Student_info_frame,textvariable=self.var_DOB,font=("TImes New Roman",12,"bold"),width=15)
        DOB_entry.grid(row=2,column=3,padx=2,pady=5,sticky=W)

        #Email
        Email_Label=Label(Student_info_frame,text="Email:",font=("Times New Roman",12,"bold"),state="active")
        Email_Label.grid(row=3,column=0,padx=2,pady=5,sticky=W)
        Email_entry=Entry(Student_info_frame,textvariable=self.var_Email,font=("TImes New Roman",12,"bold"),width=15)
        Email_entry.grid(row=3,column=1,padx=2,pady=5,sticky=W)


        #phone Number
        Phone_Number_Label=Label(Student_info_frame,text="Phone No:",font=("Times New Roman",12,"bold"),state="active")
        Phone_Number_Label.grid(row=3,column=2,padx=2,pady=5,sticky=W)
        Phone_Number_entry=Entry(Student_info_frame,textvariable=self.var_Phone,font=("TImes New Roman",12,"bold"),width=15)
        Phone_Number_entry.grid(row=3,column=3,padx=2,pady=5,sticky=W)


        #Address
        Address_Label=Label(Student_info_frame,text="Address:",font=("Times New Roman",12,"bold"),state="active")
        Address_Label.grid(row=4,column=0,padx=2,pady=5,sticky=W)
        Address_entry=Entry(Student_info_frame,textvariable=self.var_Address,font=("TImes New Roman",12,"bold"),width=15)
        Address_entry.grid(row=4,column=1,padx=2,pady=5,sticky=W)


        # Teacher Name
        Teacher_Label=Label(Student_info_frame,text="Teacher Name:",font=("Times New Roman",12,"bold"),state="active")
        Teacher_Label.grid(row=4,column=2,padx=2,pady=5,sticky=W)
        Teacher_entry=Entry(Student_info_frame,textvariable=self.var_Teacher,font=("TImes New Roman",12,"bold"),width=15)
        Teacher_entry.grid(row=4,column=3,padx=2,pady=5,sticky=W)
    
    #Radio Buttons
        #Take Photo Sample
        self.var_radio1=StringVar()
        Photo_sample=ttk.Radiobutton(Student_info_frame,variable=self.var_radio1,text="Take Photo Sample",value="yes",)
        Photo_sample.grid(row=6,column=0)

        #No Photo Sample
        #self.var_radio2=StringVar()
        No_photo_sample=ttk.Radiobutton(Student_info_frame,variable=self.var_radio1,text="No Photo Sammple",value="No")
        No_photo_sample.grid(row=6,column=1)


        # Save frame
        Save_frame=Frame(
            Student_info_frame,
            bd=2,
            bg="black",
            relief=RIDGE
        )
        Save_frame.place(x=5,y=200,width=500,height=35)


        #save_button
        Btn_save=Button(Save_frame,text="Save",command=self.add_data,font=("Times New Roman",13,"bold"),bg="black",fg="red",width=12)
        Btn_save.grid(row=0,column=0)


        #Update Button
        Update_button=Button(Save_frame,text="Update",command=self.update_data,font=("times New Roman",13,"bold"),bg="black",fg="red",width=12)
        Update_button.grid(row=0,column=1)


        #Delete Button
        Delete_button=Button(Save_frame,text="Delete",command=self.delete_data,font=("Times New Roman",13,"bold"),bg="black",fg="red",width=12)
        Delete_button.grid(row=0,column=2)


        #reset Button
        Reset_button=Button(Save_frame,text="Reset",command=self.reset_data,font=("Times New Roman",12,"bold"),bg="black",fg="red",width=12)
        Reset_button.grid(row=0,column=3)


        #other Button Frame
        btn_frame=Frame(
            Student_info_frame,
            bd=2,
            relief=RIDGE
        )
        btn_frame.place(x=5,y=240,width=500,height=35)


        #Take Photo BUtton
        Take_photo_button=Button(btn_frame,text="Take Photo Sample",command=self.generate_dataset,font=("TImes New Roman",13,"bold"),bg="black",fg="red",width=24)
        Take_photo_button.grid(row=0,column=0)


        #Update Photo BUtton
        Update_photo_button=Button(btn_frame,text="Update Photo Sample",font=("Times New Roman",13,"bold"),bg="black",fg="red",width=24)
        Update_photo_button.grid(row=0,column=1)


        #Right_label_frame
        right_frame=LabelFrame(
            main_frame,
            bd=2,
            relief=RIDGE,
            text="Student Details",
            font=("Times New Roman",12,"bold"),
            bg="red"
        )
        right_frame.place(x=550,y=20,width=530,height=550)


        # background image
        right_student_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\WhatsApp Image 2026-02-06 at 9.51.06 PM.jpeg")
        right_student_img=right_student_img.resize((520,120),Image.LANCZOS)
        self.right_photo_student=ImageTk.PhotoImage(right_student_img)
        right_f_label=Label(right_frame,image=self.right_photo_student)
        right_f_label.place(x=5,y=0,width=515,height=120)


        #search System
        Search_info_frame=LabelFrame(
            right_frame,
            bd=2,
            bg="black",
            relief=RIDGE,
            text="Student Information",
            font=("Times New Roman",12,"bold"),
            fg="red"
        )
        Search_info_frame.place(x=5,y=125,width=515,height=60)


        #Search Label
        Search_label=Label(Search_info_frame,text="Search By",font=("Times New Roman",12,"bold"))
        Search_label.grid(row=0,column=0,padx=5,pady=5,sticky=W)

        search_combo=ttk.Combobox(Search_info_frame,font=("Times New Roman",12,"bold"),state="readonly",width=10)
        search_combo['values']=("Select","roll_no","Phone_number")
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        Search_entry=Entry(Search_info_frame,text=("Phone No:"),font=("TImes New Roman",12,"bold"),width=10)
        Search_entry.grid(row=0,column=2,padx=2,pady=5,sticky=W)


        #search Button
        Search_button=Button(Search_info_frame,text="Search",font=("Times New Roman",13,"bold"),width=10)
        Search_button.grid(row=0,column=3,padx=2,pady=10)


        #reset Button
        Show_All_button=Button(Search_info_frame,text="Show All",font=("Times New Roman",12,"bold"),width=10)
        Show_All_button.grid(row=0,column=4,padx=2,pady=10)


        #table
        Table_frame=LabelFrame(
            right_frame,
            bd=2,
            bg="black",
            relief=RIDGE,
            text="Search System",
            font=("Times New Roman",12,"bold"),
            fg="red"
        )
        Table_frame.place(x=5,y=190,width=515,height=330)


        #scroll bar
        Scroll_x=ttk.Scrollbar(Table_frame,orient=HORIZONTAL)
        Scroll_y=ttk.Scrollbar(Table_frame,orient=VERTICAL)
        self.student_table=ttk.Treeview(Table_frame,columns=('Dept','Course','Year','Sem','ID','Name','Div','Roll','Gender','D.O.B','E.mail','Phone no','Address','Teacher','Photo'),xscrollcommand=Scroll_x.set,yscrollcommand=Scroll_y.set)
        Scroll_x.pack(side=BOTTOM,fill=X)
        Scroll_y.pack(side=RIGHT,fill=Y)
        Scroll_x.config(command=self.student_table.xview)
        Scroll_y.config(command=self.student_table.yview)
        self.student_table.heading("Dept",text="Department")
        self.student_table.heading("Course",text="Course")
        self.student_table.heading("Year",text="Year")
        self.student_table.heading("Sem",text="Semester")
        self.student_table.heading("ID",text="ID")
        self.student_table.heading("Name",text="Name")
        self.student_table.heading("Div",text="Division")
        self.student_table.heading("Roll",text="Roll no")
        self.student_table.heading("Gender",text="Gender")
        self.student_table.heading("D.O.B",text="D.O.B")
        self.student_table.heading("E.mail",text="E.mail")
        self.student_table.heading("Phone no",text="Phone Number")
        self.student_table.heading("Address",text="Address")
        self.student_table.heading("Teacher",text="Teacher")
        self.student_table.heading("Photo",text="Photo")
        self.student_table["show"]="headings"
        self.student_table.column("Dept",width=100)
        self.student_table.column("Course",width=100)
        self.student_table.column("Year",width=100)
        self.student_table.column("Sem",width=100)
        self.student_table.column("ID",width=100)
        self.student_table.column("Name",width=100)
        self.student_table.column("Div",width=100)
        self.student_table.column("Roll",width=100)
        self.student_table.column("Gender",width=100)
        self.student_table.column("D.O.B",width=100)
        self.student_table.column("E.mail",width=100)
        self.student_table.column("Phone no",width=100)
        self.student_table.column("Address",width=100)
        self.student_table.column("Teacher",width=100)
        self.student_table.column("Photo",width=100)

        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()
    # function declaration
    def add_data(self):
        print(
    "ID:", self.var_ID.get(),
    "Name:", self.var_Name.get(),
    "Roll:", self.var_Roll.get(),
    "Gender:", self.var_gender.get(),
    "DOB:", self.var_DOB.get(),
    "Email:", self.var_Email.get(),
    "Phone:", self.var_Phone.get(),
    "Address:", self.var_Address.get(),
    "Teacher:", self.var_Teacher.get()
)
        if (self.var_ID.get().strip()=="" or
            self.var_Name.get().strip()=="" or
            self.var_dept.get()=="select Department" or
            self.var_Course.get()=="select Course" or
            self.var_Year.get()=="select Year" or
            self.var_Semester.get()=="select semester" or
            self.var_Div.get()=="select Division"):
                messagebox.showerror("Error","All fields are required",parent=self.root)
                return
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Test@123",database="face_recognition")
                my_cursor=conn.cursor()
                my_cursor.execute("""
                    INSERT INTO student (
                        department, course, year, semester,
                        student_id, name, division, roll,
                        gender, dob, email, phone,
                        address, teacher, photo_sample
                    ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                    """,(self.var_dept.get(),
                    self.var_Course.get(),
                    self.var_Year.get(),
                    self.var_Semester.get(),
                    self.var_ID.get(),
                    self.var_Name.get(),
                    self.var_Div.get(),
                    self.var_Roll.get(),
                    self.var_gender.get(),
                    self.var_DOB.get(),
                    self.var_Email.get(),
                    self.var_Phone.get(),
                    self.var_Address.get(),
                    self.var_Teacher.get(),
                    self.var_radio1.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("success","Student details has been added Sucessfullly",parent=self.root)
            except Exception as es:
                messagebox.showerror("Eroor",f"Due to :{str(es)}",parent=self.root)
    

    #fetch data
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",user="root",password="Test@123",database="face_recognition")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()
        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert('',END,values=i[1:])
            conn.commit()
        conn.close()

    
    #get cursor
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]
        if not data:
            return

        self.var_dept.set(data[0])
        self.var_Course.set(data[1])
        self.var_Year.set(data[2])
        self.var_Semester.set(data[3])
        self.var_ID.set(data[4])
        self.var_Name.set(data[5])
        self.var_Div.set(data[6])
        self.var_Roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_DOB.set(data[9])
        self.var_Email.set(data[10])
        self.var_Phone.set(data[11])
        self.var_Address.set(data[12])
        self.var_Teacher.set(data[13])
        self.var_radio1.set(data[14])


    #update
    def update_data(self):
        if self.var_dept.get()=="select Department"or self.var_Name.get()=="" or self.var_ID.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("Update","Do you want to update this student details",parent=self.root)
                if Update>0:
                    conn=mysql.connector.connect(host="localhost",user="root",password="Test@123", database="face_recognition")
                    my_cursor=conn.cursor()
                    my_cursor.execute("""
                        UPDATE student SET 
                            department=%s,
                            course=%s,
                            year=%s,
                            semester=%s,
                            name=%s,
                            division=%s,
                            roll=%s,
                            gender=%s,
                            dob=%s,
                            email=%s,
                            phone=%s,
                            address=%s,
                            teacher=%s,
                            photo_sample=%s
                        WHERE student_id=%s
                    """, (
                        self.var_dept.get(),
                        self.var_Course.get(),
                        self.var_Year.get(),
                        self.var_Semester.get(),
                        self.var_Name.get(),
                        self.var_Div.get(),
                        self.var_Roll.get(),
                        self.var_gender.get(),
                        self.var_DOB.get(),
                        self.var_Email.get(),
                        self.var_Phone.get(),
                        self.var_Address.get(),
                        self.var_Teacher.get(),
                        self.var_radio1.get(),
                        self.var_ID.get()
                    ))
                else:
                    if not Update:
                        return
                messagebox.showinfo("Success","Student details successfully update completed",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)


    def delete_data(self):
        if self.var_ID.get()=="":
            messagebox.showerror("Error","Student id must be required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student detail delete page","Do you want to delete this student details",parent=self.root)
                if delete>0:
                    conn=mysql.connector.connect(host="localhost",user="root",password="Test@123", database="face_recognition")
                    my_cursor=conn.cursor()
                    sql="delete from student where student_id=%s"
                    val=(self.var_ID.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return 
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("delete","Successfully deleted Student details",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
    

    #reset
    def reset_data(self):
        self.var_dept.set("select Department")
        self.var_Course.set("select Course")
        self.var_Year.set("select Year")
        self.var_Semester.set("select semester")
        self.var_ID.set("")
        self.var_Name.set("")
        self.var_Div.set("")
        self.var_Roll.set("")
        self.var_gender.set("M")
        self.var_DOB.set("")
        self.var_Email.set("")
        self.var_Phone.set("")
        self.var_Address.set("")
        self.var_Teacher.set("")
        self.var_radio1.set("")


    # camera and cv functions
    #generate dataset and take photo sample
    def generate_dataset(self):
        if self.var_dept.get()=="select Department" or self.var_Name.get()=="" or self.var_ID.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Test@123", database="face_recognition")
                my_cursor=conn.cursor()
                my_cursor.execute("select * from student")
                myresult=my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1
                my_cursor.execute("""
                        UPDATE student SET 
                            department=%s,
                            course=%s,
                            year=%s,
                            semester=%s,
                            name=%s,
                            division=%s,
                            roll=%s,
                            gender=%s,
                            dob=%s,
                            email=%s,
                            phone=%s,
                            address=%s,
                            teacher=%s,
                            photo_sample=%s
                        WHERE student_id=%s
                    """, (
                        self.var_dept.get(),
                        self.var_Course.get(),
                        self.var_Year.get(),
                        self.var_Semester.get(),
                        self.var_Name.get(),
                        self.var_Div.get(),
                        self.var_Roll.get(),
                        self.var_gender.get(),
                        self.var_DOB.get(),
                        self.var_Email.get(),
                        self.var_Phone.get(),
                        self.var_Address.get(),
                        self.var_Teacher.get(),
                        self.var_radio1.get(),
                        self.var_ID.get()
                    ))
                conn.commit()
                self.fetch_data()
                conn.close()
    
                # Load predefined dataon face frontals from opencv
                face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                def face_cropped(img):
                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,5)
                    #scling factor=1.3(bydefault value)
                    #Minimum Neighbour=5

                    for(x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                cap=cv2.VideoCapture(0)
                cv2.namedWindow("Cropped Face", cv2.WINDOW_NORMAL)
                cv2.resizeWindow("Cropped Face", 1000, 1000)
                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id+=1
                        face=cv2.resize(face_cropped(my_frame),(200,200))
                        face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                        file_name_path="data/user."+str(self.var_ID.get())+"."+str(img_id)+".jpg"
                        cv2.imwrite(file_name_path,face)
                        cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                        cv2.imshow("Cropped Face",face)
                    if cv2.waitKey(1)==13 or int(img_id)==100:
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result","Generating data sets completed !!")
            
            except Exception as es:
                messagebox.showerror("Error:",f"due to:{str(es)}",parent=self.root)


if __name__=="__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()