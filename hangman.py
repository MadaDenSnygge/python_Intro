import tkinter

board = [0,0,0,0,0,0]

window = tkinter.Tk()
window.title("Hangman")
window.resizable(False, False)

frame = tkinter.Frame(window)

label = tkinter.Label(frame,text="Hangman",font=("Consolas",20))

word = "snopp"
letters = word.split()
number =0
for letter in letters:
    
    board[number] = tkinter.Button(frame,text=letter)
    number+=1
# label = tkinter.Label(frame, text=current_player+"'s turn", font=("Consolas", 20), background=color_gray,
#                       foreground="white")
# label.grid(row=0,column=0,columnspan=3,sticky="we")

# for row in range(3):
#     for column in range(3):
#         board[row][column] = tkinter.Button(frame, text="",font=("Consolas",50, "bold"),
#                                             background=color_gray,foreground=color_blue,width=4,height=1,
#                                             command=lambda row=row, column=column:set_tile(row,column))
#         board[row][column].grid(row=row+1, column = column)
# button = tkinter.Button(frame,text="restart",font=("Consolas",20),background=color_gray, 
#                         foreground= "white",command=new_game)
# button.grid(row=4,column=0,columnspan=3,sticky="we")
frame.pack()
window.mainloop()