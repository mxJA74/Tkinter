from tkinter import *
from tkinter import ttk

root = Tk()
marco = ttk.Frame(root, padding="3 3 12 12")
marco.grid(column=0, row=0, sticky="ew")
####################################################################################
# LISTBOX
# Le muestra al usuario una lista de elementos para que elija uno o más de estos
lista_cajon = Listbox(marco, height=10, width=15, selectmode=MULTIPLE)
lista_cajon.grid(column=1, row=0, sticky="ew", padx=5)
# Para añadir los elementos es necesario crear una lista y pasarla a traves de una variable string
elementos = ["Niveles Especiales", "Preescolar", "Primaria", "Secundarias Generales", "Secundarias Técnicas"]
opcion = StringVar(value=elementos)
lista_cajon['listvariable'] = opcion
elementos.append("Superior")
opcion.set(elementos)
#Opciones: activestyle, background, bd, bg, borderwidth, cursor, disabledforeground, exportselection, fg, font,
# foreground, height, highlightbackground, highlightcolor, highlightthickness, justify, relief, selectbackground,
# selectborderwidth, selectforeground, selectmode, setgrid, state, takefocus, width, xscrollcommand, yscrollcommand,
# listvariable
####################################################################################
# SCROLLBAR
#Ayuda a que el usuario vea to do el contenido de otro widget
mi_scroll = ttk.Scrollbar(marco, orient="vertical", command=lista_cajon.yview)
mi_scroll.grid(column=2, row=0, sticky="ns")
#opciones: command, orient, takefocus, cursor, style, class
####################################################################################
# TEXT


root.mainloop()

