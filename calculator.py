import tkinter as tk
'''Imports Tkinter module
tk is an alias for easy access'''

#button click handler
def press(v):
    entry.insert(tk.END, v)
    '''Called when a number or operator button is clicked
    Inserts the pressed value at the end of Entry Widget'''

#clear function
def clear():
    entry.delete(0,tk.END)
'''clears the calculator screen 
Deletes all characters from index 0 to END'''

#calculation function
def calc():
    try:
        result = eval(entry.get())
        '''entry.get() retrieves the expression(e.g. 5+3)
        eval() evaluates the string as a python expression'''
        entry.delete(0,tk.END)
        '''clears the old expression'''
        entry.insert(0,result)
        '''displays the result of expression'''
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"cannot divide by zero")
        '''handles invalid expression(e.g.5++)
        displays error instead of crashing'''

#Main window creation
root=tk.Tk()
'''creates the main application window'''
root.title("Calculator")
'''sets window title'''
root.configure(bg="#1e1e1e")
'''Sets the background colour(dark theme)'''
root.resizable(False,False)

#Entry Widgets(Display screen)
entry=tk.Entry(
    root,
    font=("Times new Roman",20),
    bg='#2d2d2d',
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
'''Place entry at top
columnspan=4 makes it stretch across 4 columns'''

#Button Labels
buttons=[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]
r=1
c=0
'''Rows and Column counters for grid layout'''
for b in buttons:
    cmd=calc if b == "=" else lambda x=b: press(x)
    '''if button is "=",cal calc()
    otherwise call press() with the button value
    lambda x=b prevents late binding issue'''
    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Calibri",14),
        width=5,
        height=2,
        bg="#ff9500"  if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0,
    ).grid(row=r,column=c,padx=6,pady=6)

    c+=1
    #after 4 columns move to next row
    if c==4:
        r+=1
        c=0
    #Moves to next row  after 4 buttons
#clearer Button
tk.Button(
    root,
    text="C",
    command=clear,
    font=("Calibri",14),
    bg="#f3bf3b",
    fg="white",
    bd=0,
    width=22,
    height=2
).grid(row=r,column=0,columnspan=4,pady=8)
'''clear the calculator
spans across all columns'''
#Event loop
root.mainloop()
'''Keeps the window running
Listens for users interaction'''
