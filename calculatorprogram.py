from tkinter import*

window=Tk()
window.title("BASIC CALCULATOR")
window.config(bg="white")
e=Entry(window,width=40,borderwidth=10,fg="yellow",bg="black")
e.grid(row=0,column=0,columnspan=3,padx=7.5,pady=7.5)

def buttonclick(n):
    current=e.get()
    e.delete(0,END)
    e.insert(0,str(current) + str(n))

def buttonclear():
    e.delete(0,END)

def buttonnadd():
    fn=e.get()
    global f_num
    global mode
    mode="addition"
    f_num=int(fn)
    e.delete(0,END)

def buttonsub():
    fn=e.get()  
    global f_num
    global mode
    f_num=int(fn)
    e.delete(0,END)
    mode="subtraction"

def buttonmul():
    fn=e.get()
    global f_num
    global mode
    f_num=int(fn)
    e.delete(0,END)
    mode="multiply"

def buttondiv():
    fn=e.get()
    global f_num
    global mode
    f_num=int(fn)
    e.delete(0,END)
    mode="division"

def buttoneq():
    sn=e.get()
    e.delete(0,END)
    if mode=="addition":
        e.insert(0,f_num + int(sn))
    if mode=="subtraction":
        e.insert(0,f_num - int(sn))
    if mode=="multiply":
        e.insert(0,f_num * int(sn))
    if mode=="division":
        e.insert(0,f_num/int(sn))
    
#creating buttons on window
bt1=Button(window,text="1",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(1))
bt2=Button(window,text="2",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(2))
bt3=Button(window,text="3",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(3))
bt4=Button(window,text="4",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(4))
bt5=Button(window,text="5",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(5))
bt6=Button(window,text="6",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(6))
bt7=Button(window,text="7",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(7))
bt8=Button(window,text="8",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(8))
bt9=Button(window,text="9",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(9))
bt0=Button(window,text="0",fg="black",bg="#647cc4",padx=40,pady=20,font=("NUMERIC",12),command=lambda:buttonclick(0))
btadd=Button(window,text="+",fg="black",bg="#647cc4",padx=39.1,pady=20,font=("NUMERIC",12),command=buttonnadd)
btsub=Button(window,text="-",fg="black",bg="#647cc4",padx=41,pady=20,font=("NUMERIC",12),command=buttonsub)
btmul=Button(window,text="x",fg="black",bg="#647cc4",padx=41.5,pady=20,font=("NUMERIC",12),command=buttonmul)
btdiv=Button(window,text="/",fg="black",bg="#647cc4",padx=41.5,pady=20,font=("NUMERIC",12),command=buttondiv)
bteq=Button(window,text="=",fg="black",bg="#eb5834",padx=90,pady=20,font=("Arial",13),command=buttoneq)
btclr=Button(window,text="CLEAR",fg="black",bg="grey",padx=69,pady=20,font=("Arial",12),command=buttonclear)

#putting buttons on window
btdiv.grid(row=1,column=0)
btmul.grid(row=1,column=1)
btsub.grid(row=1,column=2)
btadd.grid(row=2,column=0)
btclr.grid(row=2,column=1,columnspan=2)
bt1.grid(row=5,column=0)
bt2.grid(row=5,column=1)
bt3.grid(row=5,column=2)
bt4.grid(row=4,column=0)
bt5.grid(row=4,column=1)
bt6.grid(row=4,column=2)
bt7.grid(row=3,column=0)
bt8.grid(row=3,column=1)
bt9.grid(row=3,column=2)
bt0.grid(row=6,column=0)
bteq.grid(row=6,column=1,columnspan=2)

window.mainloop()