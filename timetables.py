from tkinter import *
from tkinter.ttk import Combobox
#this will create output window
window = Tk()

number=(IntVar())


#a title for the window
window.title('timetables')
#window size
window.geometry('600x700')
#bg color
window.configure(bg='white')

def multiplucator():
    multiples= ''
    for i in range(11):
        multiples += str(number.get())+'x'+str(i)+'='+str(number.get()*i)+'\n'
    result_label.config(text=multiples)


















heading= Label(window,text='Time Tables generator',bg='sky blue',font=('Ariel',20,'bold'))
heading.place(x=160,y=30)

choose_label= Label(window,text='Choose which number',bg='pink',font=('Ariel',17,'bold'))
choose_label.place(x=30,y=200)

number_combobox= Combobox(window,textvariable=number,font=('Comic Sans',17,'bold'))
number_combobox['values']= list(range(1,13))
number_combobox.place(x=300,y=200)

generate_button= Button(window,text='Generate',font=('Input Mono',13,'bold'),command=multiplucator)
generate_button.place(x=230,y=260)

result_label= Label(window,font=('Ariel',20,'bold'))
result_label.place(x=230,y=320)


window.mainloop()
