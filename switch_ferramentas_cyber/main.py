import helpers
import brute_force
import packet_snifer
import port_scaner

def mostrar_menu():
    print()
    print("=" *50 )
    print("Suite de seguranca - FERRAMENTAS DO CURSO")
    print("  1 - Port Scanner")
    print("  2 - Forca bruta")
    print("  3 - Packet Sniffer")
    print("  0 - Sair")
    print( "="*50)

def main():
    while True:
        mostrar_menu()    
        opcao = int(input("escolha uma opcao: ").strip())

        match opcao:
            case 1:
                port_scaner.executar()
            case 2:
                brute_force.executar()
            case 3:
                packet_snifer.executar()     
            case 0:
                break

if __name__ == "__main__":
    main()            

            