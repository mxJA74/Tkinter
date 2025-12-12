#Grid es uno de varios administradores de geometría en tkinter. Otros son pack y place; pero grid es el más
#eficiente
#en grid se usa un numerador de columna y otro de fila para definir la ubicación de los widgets
# un widget puede ocupar más de una columna con columnspan o más de una fila con rowspan
from tkinter import *
from tkinter import ttk

root = Tk()

content = ttk.Frame(root)
frame = ttk.Frame(content, borderwidth=5, relief="ridge", width=200, height=100)
namelbl = ttk.Label(content, text="Nombre")
name = ttk.Entry(content)

onevar = BooleanVar(value=True)
twovar = BooleanVar(value=False)
threevar = BooleanVar(value=True)

one = ttk.Checkbutton(content, text="One", variable=onevar, onvalue=True)
two = ttk.Checkbutton(content, text="Two", variable=twovar, onvalue=True)
three = ttk.Checkbutton(content, text="Three", variable=threevar, onvalue=True)
ok = ttk.Button(content, text="Okey")
cancel = ttk.Button(content, text="Cancel")

content.grid(column=0, row=0)
frame.grid(column=0, row=0, columnspan=3, rowspan=2)
namelbl.grid(column=3, row=0, columnspan=2, sticky= SW)
name.grid(column=3, row=1, columnspan=2, sticky= NW)
one.grid(column=0, row=5)
two.grid(column=1, row=5)
three.grid(column=2, row=5)
ok.grid(column=3, row=5)
cancel.grid(column=4, row=5)

#para que la interfaz se ajuste cuando es redimensionada la ventana, se tiene que asignar un peso weight a cada columna
#y a cada fila del grid
content.columnconfigure(0, weight=3)
content.columnconfigure(1, weight=3)
content.columnconfigure(2, weight=3)
content.columnconfigure(3, weight=1)
content.columnconfigure(4, weight=1)
content.rowconfigure(1, weight=1)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
# para que los widgets no luzcan amontonados se puede utilizar la opción padding al crear el frame, y también
# se puede usar padx y pady al añaadir los widgets. columnconfigure y rowconfigure también aceptan el argumento pad


root.mainloop()