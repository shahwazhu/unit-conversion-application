
# = = = = = = = = = = = IMPORT area = = = = = = = = =

from tkinter import *
import tkinter.messagebox
from tkinter import ttk
import pygame
pygame.init()

# = = = = = = = = = WINDOW Creation & configuration = = = = = = = = = = = = = = = =

window = Tk()
window.title('Trans Mutation')
#window.config(bg ='snow')
window.iconbitmap(r'assets/hour.ico')
window.geometry('450x450')


# = = = = = = MENU BAR Creation = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =

menubar = Menu(window)
window.config(menu = menubar)

submenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label = 'File', menu=submenu)
submenu.add_cascade(label = 'Open')
submenu.add_separator() #to add a line to separator two submenus
submenu.add_cascade(label = 'Exit', command=window.destroy)


pho = PhotoImage(file = 'assets/conver.png')
photo = Label(window, image = pho)
photo.pack(pady=9)

window_label = Label(window, text = 'Unit Conversion Wizard' , font = ('Helvetica', 15, 'bold'))
window_label.pack()



# = = = = = = = = xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = 

def suk(value):
    global v
   
    value = combobox_1.get()
    v=value
    
        

def prefrence(value):

    
    global v
    v = value
    v = combobox_one.get()
    

    global combobox_1
    

    label_combobox_1 = Label(middleframe, text = 'Convert From                  ')
    label_combobox_1.grid(row = 1, column = 0, pady=7)
    
    if v == 'Length':

         
         c_1 = ['Meter to Centimeter', 'Centimeter to Meter']
         combobox_1 = ttk.Combobox(middleframe, values = c_1, state = 'readonly')
         combobox_1.set('select here....')
         combobox_1.grid(row = 1, column = 1, pady=7)
         combobox_1.bind('<<ComboboxSelected>>' , suk)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')
         

         

    elif v=='Mass':

         c_2 = ['Meter to Centimeter']
         combobox_2 = ttk.Combobox(middleframe, values = c_2, state = 'readonly')
         combobox_2.set('select here....')
         combobox_2.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Temperature':

         c_3 = ['Meter to Centimeter']
         combobox_3 = ttk.Combobox(middleframe, values = c_3, state = 'readonly')
         combobox_3.set('select here....')
         combobox_3.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Speed':

         c_4 = ['Meter to Centimeter']
         combobox_4 = ttk.Combobox(middleframe, values = c_4, state = 'readonly')
         combobox_4.set('select here....')
         combobox_4.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Volume':

         c_5 = ['Meter to Centimeter']
         combobox_5 = ttk.Combobox(middleframe, values = c_5, state = 'readonly')
         combobox_5.set('select here....')
         combobox_5.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Area':

         c_6 = ['Meter to Centimeter']
         combobox_6 = ttk.Combobox(middleframe, values = c_6, state = 'readonly')
         combobox_6.set('select here....')
         combobox_6.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Time':

         c_7 = ['Meter to Centimeter']
         combobox_7 = ttk.Combobox(middleframe, values = c_7, state = 'readonly')
         combobox_7.set('select here....')
         combobox_7.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Frequency':

         c_8 = ['Meter to Centimeter']
         combobox_8 = ttk.Combobox(middleframe, values = c_8, state = 'readonly')
         combobox_8.set('select here....')
         combobox_8.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Angle':

         c_9 = ['Meter to Centimeter']
         combobox_9 = ttk.Combobox(middleframe, values = c_9, state = 'readonly')
         combobox_9.set('select here....')
         combobox_9.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Force':

         c_10 = ['Meter to Centimeter']
         combobox_10 = ttk.Combobox(middleframe, values = c_10, state = 'readonly')
         combobox_10.set('select here....')
         combobox_10.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Pressure':

         c_11 = ['Meter to Centimeter']
         combobox_11 = ttk.Combobox(middleframe, values = c_11, state = 'readonly')
         combobox_11.set('select here....')
         combobox_11.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')
         
    elif v=='Energy':

         c_12 = ['Meter to Centimeter']
         combobox_12 = ttk.Combobox(middleframe, values = c_12, state = 'readonly')
         combobox_12.set('select here....')
         combobox_12.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Power':

         c_13 = ['Meter to Centimeter']
         combobox_13 = ttk.Combobox(middleframe, values = c_13, state = 'readonly')
         combobox_13.set('select here....')
         combobox_13.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Electric Current':

         c_14 = ['Meter to Centimeter']
         combobox_14 = ttk.Combobox(middleframe, values = c_14, state = 'readonly')
         combobox_14.set('select here....')
         combobox_14.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Voltage':

         c_15 = ['Meter to Centimeter']
         combobox_15 = ttk.Combobox(middleframe, values = c_15, state = 'readonly')
         combobox_15.set('select here....')
         combobox_15.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Resistance':

         c_16 = ['Meter to Centimeter']
         combobox_16 = ttk.Combobox(middleframe, values = c_16, state = 'readonly')
         combobox_16.set('select here....')
         combobox_16.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')

    elif v=='Digital Storage':

         c_17 = ['Meter to Centimeter']
         combobox_17 = ttk.Combobox(middleframe, values = c_17, state = 'readonly')
         combobox_17.set('select here....')
         combobox_17.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')
         

    elif v=='Fuel Consumption':

         c_18 = ['Meter to Centimeter']
         combobox_18 = ttk.Combobox(middleframe, values = c_18, state = 'readonly')
         combobox_18.set('select here....')
         combobox_18.grid(row = 1, column = 1, pady=7)
         entry_one.delete(0, 'end')
         displaybox.delete(0.0, 'end')
         

# = = = = = xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx = = = = = = = = = = = = = = = = = = = = = = = = = = = == = = = = = = = = = = = = == = == = = == == = == = = == = = == =         


# = = = = = = = = = = = = = = = = = = = = = MIDDLE FRAME = = = = = = = = = = = = = = =

middleframe = Frame(window)
middleframe.pack(pady=21)

# = = = = = = = this is main combobox = = = = = = = = = = = = = = = = = = = = = =

label_combobox_one = Label(middleframe, text = 'Choose Your Unit           ')
label_combobox_one.grid(row = 0 , column = 0, pady=7)

c_one = ['Length', 'Mass', 'Temperature', 'Speed', 'Volume', 'Area', 'Time', 'Frequency', 'Angle', 'Force', 'Pressure', 'Energy', 'Power', 'Electric Current', 'Voltage', 'Resistance', 'Digital Storage', 'Fuel Consumption']
combobox_one = ttk.Combobox(middleframe, values = c_one, state = 'readonly')
combobox_one.set('select here....')
combobox_one.grid(row = 0, column = 1, pady=7)
combobox_one.bind('<<ComboboxSelected>>' , prefrence)


# = = = = = = = = = = = = = = = = = = = = = = = = = LOWER FRAME = = = = = = = = = = = = = = = = = = =

lowerframe = Frame(window)
lowerframe.pack()

l=Label(lowerframe, text= 'Enter your Value             ')
l.grid(row=0,  column=0)

entry_one=Entry(lowerframe, width=23, bg = 'cornsilk2')
entry_one.grid(row=0, column=1)
e = entry_one.get()

displaybox = Text(window, width=63 , height=13, bg = 'cornsilk2')
displaybox.pack(pady=19)

def look():

    #sound = pygame.mixer.Sound('search.wav')
    #sound.play()
    
    v=combobox_1.get()
    e= entry_one.get()
    if v=='Meter to Centimeter':
        
        me=float(e)
        calculate= 100*me
        displaybox.delete(1.1,'end')
        displaybox.insert(INSERT, '\n')
        displaybox.insert(INSERT, '                     :: Your Result :: ' + '\n\n\n')
        displaybox.insert(INSERT, '  ' + str(me)+' '+'meter = ' + str(calculate)+' '+'cm' + '\n\n\n')
        displaybox.insert(INSERT, '  ' + 'NOTE ::' + '\n\n' + '  '+ '1 meter = 100 cm')
        

    elif v=='Centimeter to Meter':
         
         me=float(e)
         calculate= 1/100*me
         displaybox.delete(0.0,'end')
         displaybox.insert(INSERT, '                     :: Your Result :: ' + '\n\n\n')
         displaybox.insert(INSERT, '  ' + str(me)+' '+'Centi meter = ' + str(calculate)+' '+'m' + '\n\n\n')
         displaybox.insert(INSERT, '  ' + 'NOTE ::' + '\n\n' + '  '+ '1 meter = 100 cm')
     

search_image = PhotoImage(file ='assets/lookup.png')
search_button = Button(window, image = search_image, command=look)
search_button.pack()

# = = = == = = == = == = = = = = = == = = = = = = == = = = = = = == = = = 

bottomframe = Frame(window)
bottomframe.pack()


def refresh():
     #sound = pygame.mixer.Sound('refresh.wav')
     #sound.play()
     displaybox.delete(0.0, 'end')# these will clera the textbox as well as entry also
     entry_one.delete(0,'end')
     combobox_one.set('select here...')
     combobox_1.set('select here....')
     #combobox_2.set('select here....')
     #combobox_3.set('select here....')
     #combobox_4.set('select here....')
     
     
def Quit():
     #sound = pygame.mixer.Sound('exit.wav')
     #sound.play()
     q = tkinter.messagebox.askyesno('Quit', 'Do You Really Wanna Quit....?')
     if q == True:
          window.destroy()

photo_two = PhotoImage(file = 'assets/black.png')
photo = Button(bottomframe, image = photo_two, command=refresh)
photo.grid(row = 0, column = 7, padx = 59, pady= 41)  #side = LEFT ,padx = 47

photo_three = PhotoImage(file = 'assets/red.png')
photo = Button(bottomframe, image = photo_three, command = Quit)
photo.grid(row = 0, column = 9, padx = 59, pady=41)

# = = = = = = = = = = = = = = STATUSBAR & Window Loop = = = = = = = = = = = = =  

statusbar = Label(window, text = 'Welcome To Transmutation ', fg = 'white',anchor = W)
statusbar.config (bg = 'black')
statusbar.pack(side = BOTTOM, fill=X)


window.mainloop()
