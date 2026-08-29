
def classificar_porta(porta):
    if porta <1024:
        return "porta bem conhecida"
    else:
        return"porta alta"

print(classificar_porta(porta=22))    
lista_alvos = ["192.168.10", "192.168.20"]
lista_alvos.append("172.16.30")

for i in lista_alvos:
    print(i)