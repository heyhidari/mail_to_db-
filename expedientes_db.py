'''
Versión 1
Este programa lee los correos que envían las facultades previo a la entrega de expedientes profesionales 
y envía los datos a una base de datos MongoDB.

file_name:: El formato de nombre

POR MEJORAR:
- Buscar compatibilidad de bases de datos entre esta y Access (Ver Profesionales_1.bddb).
- Asegurar que la ruta de archivos sea válida, por ahora sólo se busca y envía un error a posteriori.
'''
import helper_objects as obj
import helper_functions as func
import db.crud_operations as crud_ops
import readxl as xl
import readwd as wd

from sys import argv


def main():
    print("TEST Running")
    folder_root = "/Users/hidari/Downloads/"
    # Read argv values
    if len(argv) < 2:
        print("Intenta de nuevo, incluye el nombre del archivo. DEBE ESTAR EN LA CARPETA DOWNLOADS")
        return

    # Analize the file type
    file_name = folder_root + argv[1]
    extension = file_name.rsplit(".",2)

    if extension[1] not in ["xlsm", "xlsb"]:
        print(extension, "Este archivo no es compatible conmigo, revísalo.")
        return
    else:
        print("File is correct")
    
    # Analize file name format in case we can retrieve data from here, if not RETURN.
    file_name_format = argv[1].split('_')
    fac = ""
    gdo = ""
    carr = ""
    fec = ""

    if len(file_name_format) < 4:
        print("Este archivo tiene errores en el formato del nombre. Notificar al remitente.")
        return
    else:
        fac = file_name_format[0]
        gdo = file_name_format[1]
        carr = file_name_format[2]
        fec = file_name_format[3].strip(extension[1]).strip(".")

        print("Esta información viene del nombre del archivo:", fac, gdo, carr, fec)

    # Open file
    print("Opening file")
    try:
        archivo = xl.wb(file_name)
        hoja1 = archivo["Hoja1"]
    except Exception as e: print("Hubo un error al abrir el archivo, el motivo es:\n",e)

    # Iterate data sent from Escuela (iter_rows gets data as a single value tuple)
    data_from_sender = []
    for cell in hoja1.iter_rows(min_row=2, min_col=10, max_row=6, max_col=10, values_only=True):
        data_from_sender.append(cell[0])

    # Create a Escuela instance to analize the contents of the sender
    sender = obj.Escuela(
        siglas=fac,
        grado=data_from_sender[4],
        carrera=carr,
        fecha_envio=data_from_sender[3],
        num_exp=data_from_sender[2],
        responsable=data_from_sender[1])

    # Check for empty values in the sender, (TBD correct and continue)
    sender.is_sender_empty()
    
    # Validate sender data with the database
    new_sender = sender.data_integrity_and_validation(crud_ops.db)
    
    print("\n=> \nexpedientes_db\n     expedientes_db.py now developing")
    # If sender is new, add to DB, if not skip to avoid duplication but add this package deployment
    if new_sender[0] == True: print("Call insert one on this new school")
    else: print("This school is already registered, skip registration of new school")

    if new_sender[1] == True: print("Call insert one on this new carrera")
    else: print("This carrera is already registered, skip registration of new carrera")

    print("Add the envio")

    print(" <= \nEND expedientes_db.py now developing\n")
                
    # Check for alumni data, header in table determines some specialties
    alumni_header = []
    alumni_data = []

    
    # Determine the type of header
    """
    This fragment is not being used so far, but I left it so that it can develop further once more formats
    are added to be read, since a good number of schools have special needs and could be easier for everyone
    to have a specific format for their needs.
    """
    for cell in hoja1.iter_cols(min_row=19, min_col=2, max_row=19,max_col=12, values_only=True):
        alumni_header.append(cell[0])

    print("\n   Contents of header:\n")
    if alumni_header[-1] is None or "":
        print("This file is from a Non FMC Specialty")
    else:
        print("sender must be from a FMC specialty")

    print("\n   Contents of alumni:\n")
    
    
    # Read the alumni data, create Alumno instances and validate data structure.
    for cell in hoja1.iter_rows(min_row=20, min_col=2, max_col=12, values_only=True): 
        for i in range(0, 10):
            print(i)

        alumn = obj.Alumno(
                CURP = cell[0],
                primer_ap = cell[2],
                segundo_ap = cell[4],
                nombre = cell[6],
                modalidad = cell[8])        
        alumn._especialidad = cell[10] if cell[-1] != "" else next
            
        alumn.is_alumn_empty()

    
    
    """ 
    TODO
        5. Append instance to dict?? Corroborate to match with MongoDB
        6. Check for duplicates
        7. If no duplicates in DB, commit alumni data to it
        8. Message of success!
    """

    
    

    # Close file
    print("Closing file")
    archivo.close()

                        # TEMPORARY CLOSE FOR DEVELOPING. Remove and add to end of operations or EOF
    crud_ops.myClient.close()


    print("TEST END")
    return

    if len(file_name_format) < 3 or len(file_name_format) > 4:
        print("El formato del nombre de archivo no es adecuado para realizar esta operación")
        # TODO: Abrir módulo cambiar nombre
        """
        Módulo para cambiar nombre del archivo a algo que sea compatible con:

        Facultad_Grado_Carrera_Fecha

        De esta manera se asegura que todos los archivos sean compatibles con este nombre
        Sin embargo, queda pendiente limitar las opciones al Formato Digital, es decir,
        falta excluir los archivos que no son de excel 
        """
    else:
        print('Processing file')
    

if __name__ == '__main__':
    main()