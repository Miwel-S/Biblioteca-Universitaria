#Autor: Miguel Silva
#Clase de una biblioteca universitaria

class BibliotecaUniversitaria: #Clase principal
    def __init__(self): #Metodo constructor
        self.__datos_usuario={} #Atributo que guarda los datos del usuario
        self._libros={} #Atributo que guarda los libros del usuario

    def menu(self): #Metodo menu donde el usuario elige lo que quiera realizar
        print("-"*35)
        print("Bienvenido a tu biblioteca, selecciona la opción que desees realizar:")
        opcion=int(input("1. Crear usuario\n2. Agregar libros\n3. Mostrar libros agregados\n4. Mostrar tus datos\n5. Salir\n\nTu opción: "))
        match opcion:
            case 1:
                self.__crear_usuario()
            case 2:
                self.__agregar_libros()
            case 3:
                self.__mostrar_libros_agregados()
            case 4:
                self.__mostrar_datos()
            case 5:
                pass

    def __crear_usuario(self): #Metodo crear usuario, el usuario podra crear un perfil y se guardaran los datos
        print("-"*35)
        self.__nombre=input("Ingresa tu nombre: ")
        self.__datos_usuario["Nombre"]=self.__nombre

        self.__edad=int(input("Ingresa tu edad: "))
        self.__datos_usuario["Edad"]=self.__edad

        self.__id=input("Ingresa un numero de identificacion: ")
        self.__datos_usuario["Numero de identificación"]=self.__id

        print("Se ha creado exitosamente tu perfil.")
        eleccion=input("¿Deseas volver al menu de tu biblioteca? (Si/No): ")
        eleccion_lower=eleccion.lower()
        match eleccion_lower:
            case "si":
                self.menu()
            case "no":
                pass
    
    def __agregar_libros(self): #Metodo agregar libros, el usuario podra agregar libros entre una serie de categorias o generos
        self.categorias=["Terror","Drama","Ciencia Ficcion","Ciencia", "Historia"]
        print("-"*35)
        print("Categorias disponibles de libros")
        for i in range(len(self.categorias)):
            print(f"{i+1}. {self.categorias[i]}")

        libro_usuario=input("Escribe el nombre del libro que deseas añadir: ")
        genero_usuario=input("Escribe el genero del libro que deseas añadir: ")

        if genero_usuario not in self.categorias:
            print("No existe ese genero, vuelve a intentar.")
            self.__agregar_libros()
        self._libros[libro_usuario]=genero_usuario

        eleccion1=input("Libro añadido correctamente, ¿deseas añadir otro? (Si/No): ")
        eleccion1_lower=eleccion1.lower()
        match eleccion1_lower:
            case "si":
                self.__agregar_libros()
            case "no":
                eleccion2=input("¿Deseas volver al menu de tu biblioteca? (Si/No): ")
                eleccion2_lower=eleccion2.lower()
                match eleccion2_lower:
                    case "si":
                        self.menu()
                    case "no":
                        pass
    
    def __mostrar_libros_agregados(self): #Metodo mostrar libros, el usuario podra consultar los libros que haya añadido anteriormente, si no ha añadido alguno lo devolvera al menu
        print("-"*35) 
        if len(self._libros)==0:
            print("No has agregado ningun libro.")
            self.menu()

        for libro, genero in self._libros.items():
            print(f"Libro: {libro} / Genero: {genero}")
        
        eleccion=input("¿Deseas volver al menu de tu biblioteca? (Si/No): ")
        eleccion_lower=eleccion.lower()
        match eleccion_lower:
            case "si":
                self.menu()
            case "no":
                pass

    def __mostrar_datos(self): # Metodo mostrar datos, el usuario podra consultar los datos del perfil que ha creado, si no ha creado el perfil lo devolvera al menu
        print("-"*35) 
        if len(self.__datos_usuario)==0:
            print("No has creado tu usario")
            self.menu()

        for tipo_dato, dato in self.__datos_usuario.items():
            print(f"{tipo_dato}: /{dato}")
        
        eleccion=input("¿Deseas volver al menu de tu biblioteca? (Si/No): ")
        eleccion_lower=eleccion.lower()
        match eleccion_lower:
            case "si":
                self.menu()
            case "no":
                pass