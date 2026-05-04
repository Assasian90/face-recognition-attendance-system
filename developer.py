from tkinter import *

class Developer:
    def __init__(self, root):
        self.root = root
        self.root.title("Developer")
        self.root.geometry("500x400")

        title = Label(
            self.root,
            text="Developer Info",
            font=("Times New Roman", 25, "bold"),
            bg="black",
            fg="red"
        )
        title.pack(fill=X)

        info = Label(
            self.root,
            text="Name: Uday Sharma\n\n"
                 "Role: Face Recognition System Developer\n\n"
                 "Skills: Python, OpenCV, Tkinter\n\n"
                 "Project: Face Recognition Attendance System",
            font=("Times New Roman", 14),
            justify=LEFT,
            bg="black",
            fg="red"
        )
        info.place(x=0,y=45,width=500,height=352)

if __name__=="__main__":
    root=Tk()
    obj=Developer(root)
    root.mainloop()