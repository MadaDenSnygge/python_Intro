import tkinter

def set_tile(row,column):
    global current_player

    if board[row][column]["text"] != "":
        return

    board[row][column]["text"] = current_player
    
    check_winner()
    
    if current_player == playerO:
        current_player = playerX
    else:
        current_player = playerO 
        
    label["text"] = current_player+"'s turn"
    
    check_winner()
    
def check_winner():
    pass


def new_game():
    pass


playerX = "X"
playerO = "O"
current_player = playerX
board = [[0,0,0] ,[0,0,0], [0,0,0]]

color_blue = "#4584b6"
color_yellow = "#ffde57"
color_gray = "#343434"
color_light_gray = "#646464"

window = tkinter.Tk()
window.title("Tic Tac Toe")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text=current_player+"'s turn", font=("Consolas", 20), background=color_gray,
                      foreground="white")
label.grid(row=0,column=0,columnspan=3,sticky="we")

for row in range(3):
    for column in range(3):
        board[row][column] = tkinter.Button(frame, text="",font=("Consolas",50, "bold"),
                                            background=color_gray,foreground=color_blue,width=4,height=1,
                                            command=lambda row=row, column=column:set_tile(row,column))
        board[row][column].grid(row=row+1, column = column)
button = tkinter.Button(frame,text="restart",font=("Consolas",20),background=color_gray, 
                        foreground= "white",command=new_game)
button.grid(row=4,column=0,columnspan=3,sticky="we")
frame.pack()
window.mainloop()
#22:47 i videon