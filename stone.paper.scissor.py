import random 
import tkinter as tk

root = tk.Tk()
root.title("Stone Paper Scissor")
root.geometry("700x500")
root.configure(bg="#384e73")
title = tk.Label(root, text="Stone • Paper • Scissor", font=("Arial", 18, "bold"), bg="#384e73", fg="white")
title.pack(pady=10)

list = ["Stone","Paper","Scissor"]


def game(player_choice):
    computer_box.config(text="....")
    result_label.config(text="Computer is choosing...")
    root.after(1000,lambda: show_result(player_choice))




def show_result(player_choice):
    computer_choice = random.choice(list)
    player_box.configure(text=player_choice,bg="Red")
    computer_box.configure(text=computer_choice,bg="Green")
    if player_choice == computer_choice:
        result = "Match Tie!"
    elif (
        (player_choice == "Stone" and computer_choice == "Scissor") or
        (player_choice == "Paper" and computer_choice == "Stone") or
        (player_choice == "Scissor" and computer_choice == "Paper")):
        result = "You win! 🎉"
    else:
        result = "Computer wins!"

    result_label.config(text = result,font=("Arial", 18), bg="Green", fg="white")

 
    



boxes = tk.Frame(root, bg="#384e73")
boxes.pack(pady=20)
player_box = tk.Label(
boxes, text="Choose", font=("Arial", 18, "bold"),
width=10, height=3, bg="#4c8bf5", fg="white")
player_box.grid(row=0, column=0, padx=30,pady=10)


computer_box = tk.Label(
boxes, text="❓", font=("Arial", 18, "bold"),
width=10, height=3, bg="#ef6c5b", fg="white")
computer_box.grid(row=0, column=1, padx=20,pady=20)
    

tk.Label(boxes, text="You", font=("Arial", 14), bg="#384e73", fg="white").grid(row=1, column=0, pady=8)
tk.Label(boxes, text="Computer", font=("Arial", 14), bg="#384e73", fg="white").grid(row=1, column=1, pady=8)


result_label = tk.Label(root, text="Choose your option to play", font=("Arial", 18), bg="#384e73", fg="white")
result_label.pack(pady=20)


buttons = tk.Frame(root,bg="Lightblue")
buttons.pack(pady=20)
for choice in list :
    bt = tk.Button(buttons,text = choice,font=("Arial",14),width=10,height=3,bg="#4c8bf5",fg="white",command=lambda c=choice: game(c))
    bt.pack(side="left",pady=20,padx=20)


root.mainloop()