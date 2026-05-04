from tkinter import *

class Help:
    def __init__(self, root):
        self.root = root
        self.root.title("Help Desk")
        self.root.geometry("500x400")

        title = Label(
            self.root,
            text="Help Desk",
            font=("Times New Roman", 25, "bold"),
            bg="black",
            fg="red"
        )
        title.pack(fill=X)

        help_text = Label(
            self.root,
            text="How to use the system:\n\n"
                 "1. Add student details\n"
                 "2. Train the model\n"
                 "3. Use face recognition\n"
                 "4. Attendance will be marked automatically\n\n"
                 "For issues:\n"
                 "Contact Developer",
            font=("Times New Roman", 14),
            justify=LEFT,
            bg="black",
            fg="red"
        )
        help_text.place(x=0,y=45,width=500,height=352)

if __name__=="__main__":
    root=Tk()
    obj=Help(root)
    root.mainloop()