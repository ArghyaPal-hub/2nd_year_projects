import tkinter as tk
root = tk.Tk()
username1 = "Arghya"
password1= "12345"
dist1 = {
    "Name" : "Arghya Pal",
    "College" : "Dr.B.C.Roy Engineering College",
    "Department" : "CSE",
    "Semester" : "3rd",
    "Roll no" : "001"
 }
username2 = "Sayan"
password2 = "12345"
dist2 = {
    "Name" : "Sayan Pal",
    "College" : "Bolpur College",
    "Department" : "Biology",
    "Semester" : "3rd",
    "Roll no" : "005"
}

def details1():
    det = tk.Tk()
    det.title("User Details")
    det.geometry("800x550")
    det.configure(bg = "Lightblue")
    for key,value in dist1.items():
        l = tk.Label(det,text=f"{key} : {value}",font=("Arial",20,),bg="Lightblue")
    
        l.pack(pady=15)


def details2():
    det = tk.Tk()
    det.title("User Details")
    det.geometry("1000x600")
    det.configure(bg = "Lightblue")
    for key,value in dist2.items():
        l = tk.Label(det,text=f"{key} : {value}",font=("Arial",20),bg="Lightblue")
    
        l.pack(pady=15)

def login():
    username0 = id_entry.get()
    password0 = pass_entry.get()
    if(username0 == username1 and password0 == password1):
        new = tk.Tk()
        new.title("Welcome to Your Profile")
        new.geometry("800x550")
        new.configure(bg="#6D87B3")
        new_label = tk.Label(new,text=f"Dear {username1} !!! \n You are logged in succssfully !!!🎉🎉🎉",font=("Arial",20),bg="Green",fg="White")
        new_label.pack(pady=90)
        details = tk.Button(new,text="View Details",font=("Arial",20),bg="Red",fg="White",command = details1)
        details.pack(pady=40)

    elif(username0 == username2 and password0 == password2):
        new = tk.Tk()
        new.title("Welcome to Your Profile")
        new.geometry("800x550")
        new.configure(bg="#6D87B3")
        new_label = tk.Label(new,text=f"Dear {username2} !!! \n You are logged in succssfully !!!🎉🎉🎉",font=("Arial",20),bg="Green",fg="White")
        new_label.pack(pady=90)
        details = tk.Button(new,text="View Details",font=("Arial",20),bg="Red",fg="White",command = details2)
        details.pack(pady=40)


    else:
        new = tk.Tk()
        new.title("Welcome to Your Profile")
        new.geometry("800x550")
        new.configure(bg="#36185B")
        new_label = tk.Label(new,text="Invalid user name or Password !!!😶‍🌫️ \n Please Enter Correct Username or Password....",font=("Arial",20),bg="Red",fg="White")
        new_label.pack(pady=90)


root.title("Welcome to our website")
root.geometry("800x550")
root.configure(bg="#293851")
label=tk.Label(root,text="---User Login---",font=("Arial", 25),bg = "#293851",fg = "White")
label.pack(pady=50)
id_label = tk.Label(root,text = "👤Enter Your Username",font=("Arial", 18),bg="Lightblue")
id_label.pack(pady=10)
id_entry = tk.Entry(root,width=50)
id_entry.pack(pady=5)
pass_label = tk.Label(root,text = "🔒Enter Your Password",font=("Arial", 18),bg="Lightblue")
pass_label.pack(pady=20)
pass_entry = tk.Entry(root,text ="Password",width=50,show="*****")
pass_entry.pack(pady=5)
button = tk.Button(root,text="Login",font=("Arial", 25),bg="Green",fg="White",command=login)
button.pack(pady=50)
root.mainloop()