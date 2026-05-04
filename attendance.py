from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox 
import os
import csv
from tkinter import filedialog

my_data=[]
class Attendance:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1200x750+0+0")
        self.root.title("Face Recognition System")

        title_lbl = Label(
            self.root,
            text="Students Attendance",
            font=("Times New Roman", 35, "bold"),
            bg="black",
            fg="red"
        )
        title_lbl.place(x=0, y=0, width=1200, height=60)

        left_frame=LabelFrame(
            self.root,
            bd=2,
            relief=RIDGE,
            text="Student Details",
            font=("Times New Roman",12,"bold"),
            background="red"
        )
        left_frame.place(x=1,y=61,width=580,height=600)

        left_student_img=Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\Student Details.jpeg")
        left_student_img=left_student_img.resize((620,220),Image.LANCZOS)
        self.left_photo_student=ImageTk.PhotoImage(left_student_img)
        left_f_label=Label(left_frame,image=self.left_photo_student)
        left_f_label.place(x=0,y=0,width=577,height=220)

        left_inside_frame=Frame(left_frame,bd=2,relief=RIDGE,bg="black")
        left_inside_frame.place(x=1,y=222,width=577,height=350)

        #LEFT INSIDE FRAME

        #Variables
        self.var_att_id = StringVar()
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_dep = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()
        self.var_attendance = StringVar()

        #Row
        attendance_id_label = Label(left_inside_frame, text="Attendance ID:", font=("Times New Roman",12,"bold"), bg="black", fg="white")
        attendance_id_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)

        attendance_entry = Entry(left_inside_frame, textvariable=self.var_att_id, font=("Times New Roman",12,"bold"), width=15)
        attendance_entry.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        roll_label = Label(left_inside_frame, text="Roll:", font=("Times New Roman",12,"bold"), bg="black", fg="white")
        roll_label.grid(row=0, column=2, padx=10, pady=5, sticky=W)

        roll_entry = Entry(left_inside_frame, textvariable=self.var_roll, font=("Times New Roman",12,"bold"), width=15)
        roll_entry.grid(row=0, column=3, padx=10, pady=5, sticky=W)

        #Row 1
        name_label = Label(left_inside_frame, text="Name:", font=("Times New Roman",12,"bold"), bg="black", fg="white")
        name_label.grid(row=1, column=0, padx=10, pady=5, sticky=W)

        name_entry = Entry(left_inside_frame, textvariable=self.var_name, font=("Times New Roman",12,"bold"), width=15)
        name_entry.grid(row=1, column=1, padx=10, pady=5, sticky=W)

        dep_label = Label(left_inside_frame, text="Department:", font=("Times New Roman",12,"bold"), bg="black", fg="white")
        dep_label.grid(row=1, column=2, padx=10, pady=5, sticky=W)

        dep_entry = Entry(left_inside_frame, textvariable=self.var_dep, font=("Times New Roman",12,"bold"), width=15)
        dep_entry.grid(row=1, column=3, padx=10, pady=5, sticky=W)

        #Row 2
        time_label = Label(left_inside_frame, text="Time:", font=("Times New Roman",12,"bold"), bg="black", fg="white")
        time_label.grid(row=2, column=0, padx=10, pady=5, sticky=W)

        time_entry = Entry(left_inside_frame, textvariable=self.var_time, font=("Times New Roman",12,"bold"), width=15)
        time_entry.grid(row=2, column=1, padx=10, pady=5, sticky=W)

        date_label = Label(left_inside_frame, text="Date:", font=("Times New Roman",12,"bold"), bg="black", fg="white")
        date_label.grid(row=2, column=2, padx=10, pady=5, sticky=W)

        date_entry = Entry(left_inside_frame, textvariable=self.var_date, font=("Times New Roman",12,"bold"), width=15)
        date_entry.grid(row=2, column=3, padx=10, pady=5, sticky=W)

        #Row 3
        attendance_label = Label(left_inside_frame, text="Attendance Status:", font=("Times New Roman",12,"bold"), bg="black", fg="white")
        attendance_label.grid(row=3, column=0, padx=10, pady=5, sticky=W)

        attendance_combo = ttk.Combobox(
            left_inside_frame,
            textvariable=self.var_attendance,
            font=("Times New Roman",12,"bold"),
            width=13,
            state="readonly"
        )
        attendance_combo["values"] = ("Select Status", "Present", "Absent")
        attendance_combo.current(0)
        attendance_combo.grid(row=3, column=1, padx=10, pady=5, sticky=W)

        # Save frame
        btn_frame=Frame(
            left_inside_frame,
            bd=2,
            bg="black",
            relief=RIDGE
        )
        btn_frame.place(x=5,y=200,width=565,height=50)

        # Button Frame (optional background)
        btn_frame.configure(bg="white")

        #Import Button
        btn_Import = Button(
            btn_frame,
            text="Import csv",
            command=self.import_csv,
            font=("Times New Roman", 13, "bold"),
            bg="black",
            fg="red",
            width=12
        )
        btn_Import.grid(row=0, column=0, padx=5, pady=5)

        # Exort Button
        btn_Export = Button(
            btn_frame,
            text="Export csv",
            command=self.export_csv,
            font=("Times New Roman", 13, "bold"),
            bg="black",
            fg="red",
            width=12
        )
        btn_Export.grid(row=0, column=1, padx=5, pady=5)

        #update Button
        btn_update = Button(
            btn_frame,
            text="Update csv",
            command=self.update_data,
            font=("Times New Roman", 13, "bold"),
            bg="black",
            fg="red",
            width=12
        )
        btn_update.grid(row=0, column=2, padx=5, pady=5)

        #Reset Button
        btn_reset = Button(
            btn_frame,
            text="Reset csv",
            command=self.reset_data,
            font=("Times New Roman", 13, "bold"),
            bg="black",
            fg="red",
            width=12
        )

        btn_reset.grid(row=0, column=3, padx=5, pady=5)

        #Right_label_frame
        right_frame=LabelFrame(
            self.root,
            bd=2,
            relief=RIDGE,
            text="Student Details",
            font=("Times New Roman",12,"bold"),
            bg="red"
        )
        right_frame.place(x=582,y=61,width=615,height=600)

        table_frame=LabelFrame(
            right_frame,
            bd=2,
            relief=RIDGE,
            text="Attendance Details",
            font=("Times New Roman",12,"bold"),
            bg="white"
        )
        table_frame.place(x=5,y=5,width=605,height=565)

        # ===== Treeview Style =====
        style = ttk.Style()
        style.configure("Treeview", rowheight=28, font=("Times New Roman", 11))
        style.configure("Treeview.Heading", font=("Times New Roman", 12, "bold"))

        #scrool bar table
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.attendance_report_table = ttk.Treeview(table_frame,
            columns=("id","roll","name","department","time","date","attendance"))

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.attendance_report_table.xview)
        scroll_y.config(command=self.attendance_report_table.yview)

        self.attendance_report_table.heading("id",text="Attendance_ID")
        self.attendance_report_table.heading("roll",text="Roll")
        self.attendance_report_table.heading("name",text="Name")
        self.attendance_report_table.heading("department",text="Department")
        self.attendance_report_table.heading("time",text="Time")
        self.attendance_report_table.heading("date",text="Date")
        self.attendance_report_table.heading("attendance",text="Attendance")

        self.attendance_report_table["show"]="headings"

        self.attendance_report_table.column("id",width=100)
        self.attendance_report_table.column("roll",width=100)
        self.attendance_report_table.column("name",width=100)
        self.attendance_report_table.column('department',width=100)
        self.attendance_report_table.column("time",width=100)
        self.attendance_report_table.column("date",width=100)
        self.attendance_report_table.column("attendance",width=100)

        self.attendance_report_table.pack(fill=BOTH,expand=1)
        self.attendance_report_table.bind("ButtonRelease",self.get_cursor)

    #fetch data
    def fetch_data(self,rows):
        self.attendance_report_table.delete(*self.attendance_report_table.get_children())
        for i in rows:
            self.attendance_report_table.insert("",END,values=i)

    def import_csv(self):
        global my_data
        my_data.clear()
        file_name=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("csv file",".csv"),("all File","*.*" )),parent=self.attendance_report_table)
        if file_name=="":
            return
        self.file_name=file_name
        with open (file_name,"r",newline="") as my_file:
            csvread=csv.reader(my_file,delimiter=",")
            for i in csvread:
                my_data.append(i)
            self.fetch_data(my_data)

    def export_csv(self):
        try:
            if len(my_data)<1:
                messagebox.showerror("no data","no data found to export",parent=self.root)
                return False
            file_name=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("csv file",".csv"),("all File","*.*" )),parent=self.attendance_report_table)
            if file_name=="":
                return
            with open(file_name,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in my_data:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your Data Exported"+os.path.basename(file_name)+"successfully")
        except Exception as es:
            messagebox.showerror("Error",f"Due to: {str(es)}",parent=self.root)

    def get_cursor(self,event=""):
        cursor_row=self.attendance_report_table.focus()
        content=self.attendance_report_table.item(cursor_row)
        row=content['values']
        if len(row) == 0:
            return
        else:
            self.var_att_id.set(row[0])
            self.var_roll.set(row[1])
            self.var_name.set(row[2])
            self.var_dep.set(row[3])
            self.var_time.set(row[4])
            self.var_date.set(row[5])
            self.var_attendance.set(row[6])


    def reset_data(self):
        self.var_att_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_dep.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_attendance.set("")

    def update_data(self):
        if self.var_att_id.get() == "":
            messagebox.showerror("Error", "Attendance ID is required")
            return        
        
        if not hasattr(self, "file_name"):
            messagebox.showerror("Error", "No CSV file loaded")
            return

        if not os.path.exists(self.file_name):
            messagebox.showerror("Error","File Not Found")
            return

        updated = False
        data = []

        # Read existing CSV
        with open(self.file_name, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == self.var_att_id.get():
                    # Replace row with updated values
                    data.append([
                        self.var_att_id.get(),
                        self.var_roll.get(),
                        self.var_name.get(),
                        self.var_dep.get(),
                        self.var_time.get(),
                        self.var_date.get(),
                        self.var_attendance.get()
                    ])
                    updated = True
                else:
                    data.append(row)

        # Write updated data back
        with open(self.file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(data)

        if updated:
            messagebox.showinfo("Success", "Record updated successfully")
        else:
            messagebox.showerror("Error", "Record not found")

        self.fetch_data(data)
        self.reset_data()

if __name__=="__main__":
    root=Tk()
    obj=Attendance(root)
    root.mainloop()