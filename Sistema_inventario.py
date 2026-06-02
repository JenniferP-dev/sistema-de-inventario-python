"""
==========================================================================
                    Sistema de control de inventario
==========================================================================
Funcionalidades:

✔️ Menú interactivo para que el usuario elija acciones
✔️ Registro de múltiples productos sin un limite predefinido
✔️ Eliminación de productos del inventario
✔️ Visualización del inventario actualizado
✔️ Creación de funciones (def) para modularizar el código
✔️ Generación del inventario en formato PDF
✔️ Uso de docstrings para documentar cada función
✔️ Organización del código para mayor claridad y mantenibilidad
✔️ Separación de responsabilidades: cada función tiene una única tarea

Author: JenniferP-dev
"""
# -> Crear una lista vacía
lista_productos = []

# -> Mostrar mensaje de bienvenida
print("=" * 60)
print("     Bienvenidos al sistema de control de inventarios")
print("=" * 60)

def iniciar_inventario():
    """ Función iniciar_inventario

    Solicita al usuario la cantidad de productos a ingresar y los agrega uno por uno a la lista global de inventario.

    Args:
        None

    Return:
        None    
    """

    # Solicta la cantidad de productos que se van a ingresar
    cantidad = int(input("Cuantos productos desea ingresar? "))

    for i in range(cantidad):
        # -> Pedir al usuario ingresar: nombre del producto, cantidad, precio unitario
        print("-" * 60)
        producto = input(f"Ingrese el nombre del producto: ").strip().title()
        cantidad_producto =  int(input("Ingrese la cantidad del producto: "))
        precio_unitario = float(input("Ingrese la precio unitario del producto: "))
                        
        # -> Crear un diccionario 
        datos_productos = {
            "nombre" : producto,
            "cantidad" : cantidad_producto,
            "precio_unitario" : precio_unitario,
            "valor_total" : cantidad_producto * precio_unitario
        }
                            
        # -> Pasar la información del diccionario a la lista
        lista_productos.append(datos_productos)
        print(f"✅ El producto {producto} se ha agregado al inventario con exito!")    

def eliminar_producto():
    """ Función eliminar_producto

    Solicita el nombre de un prodcuto y lo elimina del inventario si existe.
    Informa al usuario si el inventario está vacío o si el producto no fue encuentrado.

    Args:
        None

    Return:
        None    
    """

    if not lista_productos:
        print("\n⚠ El inventario está vacío!")
        return
        
    producto_eliminar = input("Ingrese el nombre del producto que desea eliminar ->").strip().title()

    # Buscar producto en el inventario
    for producto in lista_productos:
        if producto["nombre"] == producto_eliminar:
            lista_productos.remove(producto)
            print(f"\n ✅ Producto '{producto_eliminar}' eliminado del inventario")
            break
        else:
            print(f"\n ❌ Producto '{producto_eliminar}' no existe en la listas")       
             
def mostrar_inventario():
    """ Función mostrar_inventario

    Muestra en pantalla todos los prodcutos del inventario con su nombre, cantidad, precio unitario
    y valor total. Si el inventario está vacío, lo notifica al usuario.

    Args:
        None

    Return:
        None    
    """
    # Muestra el inventario actualizado
    if not lista_productos:
        print("\n⚠ El inventario está vacío!")
    else:
        # -> Impresión de inventario
        print("\n📋 Inventario inicial")
        print("=" * 60)

        for producto in lista_productos:
            print(f"Producto         : {producto['nombre']}")
            print(f"Cantidad         : {producto['cantidad']}")
            print(f"Precio Unitario  : ${producto['precio_unitario']:.2f}")
            print(f"Valor Total      : ${producto['valor_total']:.2f}")
            print("-" * 60)      

def generar_informe():
    """ Función generar informe
    Genera el informe del inventario en formato PDF con una plantilla predefinida.  

    Args:
        None

    Return:
        Non
    
    """
    from fpdf import FPDF
    from PyPDF2 import PdfReader, PdfWriter
    import io

    if not lista_productos:
        print("\n⚠ El inventario está vacío! No se puede generar el informe.")
        return

    autor = input("Nombre de quien genera el informe:")
    revisor = input("Nombre de quien revisa el informe: ")

    pdf = FPDF() # Crear PDF
    pdf.add_page() # Añadir pagina
    pdf.set_font("helvetica", size=24, style="B") # Tipo de letra

    # Titulo del informe
    pdf.cell(w=190, h=40, txt="Sistema de Gestión de Inventario", align="C")
    pdf.ln(40)

    # Texto que se va a mostrar en el PDF 
    resumen = """
En seguida se muestra el inventario actual para todos los prodcutos después de su gestión (añadir o eliminar producto).
También se muestra el Total Unificado del inventario en la tabla que se muestra enseguida.
"""
    pdf.set_font("helvetica", size=14)
    pdf.multi_cell(w=190, h=10, txt=resumen.strip(), align="J")
    pdf.ln(10)

    # Creación de la tabla

    # Ancho de las columnas
    ancho_col = [60, 30, 60, 40]

    # Agregar encabezados a la tabla
    encabezado = ["Producto", "Cantidad", "Precio Unitario", "Valor Total"]

    # Agregar columnas y los encabezados
    for i, nombre_col in enumerate(encabezado):
        pdf.set_font("helvetica", size=16, style="B")
        pdf.cell(w= ancho_col[i], h=10, txt=nombre_col, border=1, align="C")
    pdf.ln()

    # Agregar data en las filas
    productos = [list(producto.values()) for producto in lista_productos] # Genera una lista de listas

    for fila in productos: # Lista 1 - recorre la lista 1
        for i, item in enumerate(fila): # Lista Anidada         
            if isinstance(item, float) or isinstance(item, int) and fila.index(item) !=1: # Valida si el item es un float o int y si es diferente al item 1. Para agregar el simbolo de la moneda         
                pdf.set_font("helvetica", size=14)     
                pdf.cell(w=ancho_col[i], h=10, txt=f"${item:.2f}", border=1, align="C") 
            else:
                pdf.set_font("helvetica", size=14)     
                pdf.cell(w=ancho_col[i], h=10, txt=str(item), border=1, align="C")
        pdf.ln()

    gran_total = sum(producto["valor_total"] for producto in lista_productos) # Suma el total de todos los productos
    pdf.set_font("helvetica", size=14, style="B")
    pdf.cell(w=sum(ancho_col[:-1]), h=10, txt="TOTAL", border=1, align="C") # Une las 3 primeras columnas para mostar la palabra "TOTAL"
    pdf.cell(w=ancho_col[-1], h=10, txt=f"${gran_total:.2f}", border=1, align="C")

    pdf.ln(80)

    pdf.cell(w=80, h=10, txt = f"Autor: {autor.strip().title()}", border="T")  # Agrega el espacio para la firma del autor
    pdf.ln(40)
    pdf.cell(w=80, h=10, txt = f"Revisor: {revisor.strip().title()}", border="T") # Agrega el espacio para la firma del revisor

    buffer = io.BytesIO()
    pdf_bytes = pdf.output(dest="S".encode("latin1"))
    buffer.write(pdf_bytes)
    buffer.seek(0)

    # Leer la plantilla
    template_pdf = PdfReader("plantilla.pdf")
    overlay_pdf = PdfReader(buffer)
    write = PdfWriter()

    # Combinar páginas
    template_page = template_pdf.pages[0]
    overlay_page = overlay_pdf.pages[0]
    template_page.merge_page(overlay_page)
    write.add_page(template_page)

    # Guardar el nuevo PDF final
    with open("Informe Sistema de Gestión de Inventario.pdf", "wb") as f:
        write.write(f)

    print("✅ Archivo pdf generado con éxito!!!")

def menu(nombre_usuario):
    """Función inventario

    Controla el flujo principal del sistema mostrando el menú de opciones y ejecutando la acción
    elegida por el usuario.

    Args:
        nombre_producto (str): Nombre del producto a agregar

    Returns:
        None      
    """

    if nombre_usuario.isdigit() or nombre_usuario.isnumeric() or nombre_usuario.isdecimal():
        print(f"Valor no valido {nombre_usuario}. Por favor intenta de nuevo...")

    else:
        while True:
            
            print("\nMenú de opciones")
            print("1. Iniciar inventario")
            print("2. Eliminar producto")
            print("3. Mostrar inventario")
            print("4. Exportar informe actual a formato PDF")
            print("5. Salir\n")

            solicitud = input(f"{nombre_usuario.title()}, ingrese una opción del menú: ").title()

            if solicitud == "1":
                iniciar_inventario() 
            elif solicitud == "2":
                eliminar_producto()
            elif solicitud == "3":
                mostrar_inventario()  
            elif solicitud == "4":
                generar_informe()
            elif solicitud == "5":
                print("👉 Ha salido del sistema de inventario! 👍")
                break
            else:
                print(f"\n ❌ Opción invalida. Por favor eliga una opción del menú. 😎")      


nombre_usuario = input("Ingresa tu nombre -> ").title()
menu(nombre_usuario)