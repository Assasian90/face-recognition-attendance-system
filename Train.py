from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import cv2
import os
import numpy as np


class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x750+0+0")
        self.root.title("Face Recognition System")
        self.root.config(bg="black")

        # Title
        title_label = Label(
            self.root,
            text="Train Dataset",
            font=("Times New Roman", 35, "bold"),
            bg="black",
            fg="red"
        )
        title_label.place(x=0, y=20, width=1200, height=60)

        # Image
        img_top = Image.open(r"C:\Users\uday sharma\OneDrive\Desktop\facial detection\images\image.jpeg")
        img_top = img_top.resize((1000, 400), Image.LANCZOS)
        self.img = ImageTk.PhotoImage(img_top)

        img_label = Label(self.root, image=self.img, bd=2, relief=RIDGE)
        img_label.place(x=100, y=90, width=1000, height=400)

        # Train Button
        train_btn = Button(
            self.root,
            text="Train Data",
            command=self.train_classifier,
            font=("Times New Roman", 18, "bold"),
            bg="black",
            fg="red",
            cursor="hand2",
            activebackground="red",
            activeforeground="black",
            bd=2,
            relief=RIDGE
        )
        train_btn.place(x=450, y=510, width=300, height=50)

        # Status Frame
        status_frame = Frame(
            self.root,
            bg="black",
            bd=3,
            relief=RIDGE,
            highlightbackground="red",
            highlightthickness=1
        )
        status_frame.place(x=200, y=580, width=800, height=150)

        status_title = Label(
            status_frame,
            text="Training Status",
            font=("Times New Roman", 18, "bold"),
            bg="black",
            fg="red"
        )
        status_title.pack(pady=5)

        self.status_label = Label(
            status_frame,
            text="Click 'Train Data' to start training",
            font=("Times New Roman", 14, "bold"),
            bg="black",
            fg="white"
        )
        self.status_label.pack(pady=20)

    # ================= TRAIN FUNCTION =================
    def train_classifier(self):

        self.status_label.config(text="Initializing training...")
        self.root.update()

        data_dir = "data"

        # Check folder exists
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "Data folder not found")
            self.status_label.config(text="Error: Data folder missing ❌")
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        # Check images exist
        if len(path) == 0:
            messagebox.showerror("Error", "No images found in data folder")
            self.status_label.config(text="Error: No images found ❌")
            return

        faces = []
        ids = []

        self.status_label.config(text="Scanning dataset...")
        self.root.update()

        for image in path:
            try:
                img = Image.open(image).convert("L")
                imageNp = np.array(img, 'uint8')

                # Extract ID from filename
                id = int(os.path.split(image)[1].split('.')[1])

            except:
                continue

            if imageNp is None:
                continue

            faces.append(imageNp)
            ids.append(id)

            # Live status update
            self.status_label.config(
                text=f"Processing {len(ids)}/{len(path)} images..."
            )
            self.root.update()

            cv2.imshow("Training", imageNp)
            if cv2.waitKey(1) == 13:
                break

        if len(ids) == 0:
            messagebox.showerror("Error", "No valid training data found")
            self.status_label.config(text="Error: Invalid data ❌")
            return

        ids = np.array(ids)

        # Train model
        self.status_label.config(text="Training model...")
        self.root.update()

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)

        # Save model
        clf.write("classifier.xml")

        cv2.destroyAllWindows()

        # Final status
        if os.path.exists("classifier.xml"):
            self.status_label.config(text="Training Completed Successfully ✔")
            messagebox.showinfo("Result", "Training Dataset Completed")
        else:
            self.status_label.config(text="Training Failed ❌")


# ================= MAIN =================
if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()