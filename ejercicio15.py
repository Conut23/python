usuarios = []

number = int(input("escribe la cantidad de usuarios: "))

for i in range(number):
    user = input("introduce el nombre del usuario: ")
    usuarios.append(user)

delete_user = input("introduce el usuario a eliminar: ")

if delete_user in usuarios:
    usuarios.remove(delete_user)
    print("usuario eliminado")
else:
    print("este usuario no existe")

usuarios.sort()
print("lista de usuarios", usuarios)