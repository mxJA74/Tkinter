from tkinter import *
from tkinter import ttk
ventana = Tk()
#################################################################################################
#FRAMES
#Los frames se instancían mediante la clase ttk.Frame y el objeto al que serán insertados
mi_frame = ttk.Frame(ventana)
#el tamaño del frame será determinado por los widgets que contenga; pero también se puede determinar por sus medidas
mi_frame['width'] = 500
mi_frame['height'] = 400
# padding asigna espacio al interior del frame para evitar el amontonamiento de widgets
mi_frame['padding'] = 5
mi_frame.grid()
#################################################################################################
#LABEL
#Label es un widget que sirve para mostrar texto o imágenes
mi_label = ttk.Label(mi_frame, justify='right', text='Hola', background='white', width=42, anchor='e')
mi_label.grid(column=2, row=1)
#también se puede usar una variable de texto
mi_variable = StringVar()
otro_label = ttk.Label(mi_frame, textvariable=mi_variable)
otro_label.grid(column=2, row=2)
mi_variable.set('Hola de nuevo')#con set se asigna valor a la variable, y para leer se usa .get()
#Estas son las configuraciones para el widget Label
#background, foreground, font, borderwidth, relief, anchor, justify, wraplength, takefocus, text, textvariable,
#underline, width, image, compound, padding, state, cursor, style, class
#################################################################################################
#BUTTON
#es un widget de interacción, puede tener texto e imagen, y realizar acciones
def mi_accion():
    mi_variable.set('Presionaste el boton')
mi_boton = ttk.Button(mi_frame, text= 'Presioname', command= mi_accion)
mi_boton.grid(column=2, row=3)
# las opciones disponibles son: command, default, takefocus, text, textvariable, underline, width, image, compound,
# padding, state, cursor, style, class
#################################################################################################
#CHECKBUTTON
#Es un botón que suele tener un valor binario asociado. Generalmente se usa para ajustar una opción a encendido
#o apagado
Tigre = StringVar()
mi_checkbutton = ttk.Checkbutton(mi_frame, text='Soy tigre', variable= Tigre, onvalue='si',
                                 offvalue='no')
mi_checkbutton.grid(column=1, row=4)
label2 = ttk.Label(mi_frame, textvariable=Tigre)
label2.grid(column=2, row=4)
#opciones: variable, onvalue, offvalue, command, takefocus, text, textvariable, underline, width, image, compound,
#padding, state, cursor, style, class
#################################################################################################
#RADIOBUTTON
#Permite elegir una de varias opciones mutuamente excluyentes
genero = StringVar()
m = ttk.Radiobutton(mi_frame, text='Masculino', variable=genero, value='masculino')
f = ttk.Radiobutton(mi_frame, text='Femenino', variable=genero, value='femenino')
m.grid(column=1, row=5)
f.grid(column=1, row=6)
#Estas son las opciones: variable, value, command, takefocus, text, textvariable, underline, width, image, compound,
#padding, state, cursor, style, class
###################################################################################################
#ENTRY
#proporciona un campo para que el usuario introduzca una linea de texto
usuario = StringVar()
nombre = ttk.Entry(mi_frame, textvariable=usuario)
nombre.grid(column=2, row=7)
#opciones: exportselection, font, invalidcommand, justify, show, state, textvariable, validate, validatecommand, width,
#xscrollcommand, foreground, background, takefocus, cursor, style, class
#opciones: exportselection, font, invalidcommand, justify, show, state, textvariable, validate, validatecommand, width,
#xscrollcommand, foreground, background, takefocus, cursor, style, class
#>>>>>>>>>>>>>>>>>>>>ESTUDIAR MÁS A DETALLE LA VALIDACIÓN <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
####################################################################################################
#COMBOBOX
#combina una entrada con una lista de opciones
nivel_var = StringVar()
nivel = ttk.Combobox(mi_frame, textvariable=nivel_var)
nivel['values'] = ('Especiales', 'Preescolar', 'Primaria', 'Secundaria General', 'Secundaria Técnica', 'Superior')
nivel.state(['readonly'])#readonly restringe al usuario para que no pueda añadir opciones
nivel.grid()
#opciones: height, postcommand, values, exportselection, font, invalidcommand, justify, show, state, textvariable,
#validate, validatecommand, width, xscrollcommand, foreground, background, takefocus, cursor, style, class
####################################################################################################
mi_checkbutton.grid()

ventana.mainloop()