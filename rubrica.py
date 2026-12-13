
#  PROGRAMMA di GESTIONE RUBRICA
#  ------------------------------------------------------------------
import json

def check_telefono(telefono):
    try:
        if not (telefono.isdigit()):
            raise ValueError("Inserisci un numero di telefono valido")

    except ValueError as e:
        print(f"ERRORE: {e}")

def aggiungi_contatto(contatto):
    rubrica.append(contatto)
    print("Contatto inserito")

def elimina_contatto(contatto):
    rubrica.remove(contatto)

def salva_rubrica(rubrica):
    with open("rubrica.json", "w") as rubrica_json:
        json.dump(rubrica, rubrica_json)

rubrica=[] #lista vuota che contiene tutti i dizionari
categorie=("lavoro", "amici", "famiglia") #tupla categorie disponibili

def menu():
    contatto=dict
    scelta=""

    while True:
        print("\nG E S T I O N E   R U B R I C A\n")
        print("   1. Aggiungi nuovo contatto")
        print("   2. Modifica contatto")
        print("   3. Elimina contatto")
        print("   4. Visualizza elenco contatti")
        print("   5. Salva rubrica su file JSON")
        print("   6. Exit\n")

        scelta=input("Scegli un'opzione: ").strip()

        if scelta=="1":
# Inserimento nuovo contatto in rubrica
            nome = input("Inserisci il nome: ").strip().lower()
            telefono = input("Inserisci il numero di telefono: ").strip()
            categoria=input("Inserisci la categoria (amici/lavoro/famiglia): ").strip().lower()

            trovato=False
            for contatto in rubrica:
                if contatto["nome"].lower() == nome:
                    print("Contatto già esistente")
                    trovato=True

            if not (trovato):
                check_telefono(telefono)
                if telefono.isdigit():
                    if categoria.strip().lower() in categorie:
                        contatto = { "nome": nome, "telefono": telefono, "categoria": categoria}
                        aggiungi_contatto(contatto)
                    else:
                        print("Categoria non disponibile")

        elif scelta=="2":
# Aggiornamento contatto in rubrica
            nome = input("Inserisci il nome: ").strip().lower()
            trovato = False
            for contatto in rubrica:
                if contatto["nome"].lower() == nome:
                    trovato = True
                    break

            if not (trovato):
                print("Contatto non trovato")
            else:
                telefono = input("Inserisci il nuovo numero di telefono: ").strip()
                check_telefono(telefono)
                if telefono.isdigit():
                    contatto["telefono"] = telefono
                    print("Contatto aggiornato")

        elif scelta=="3":
# Cancellazione contatto dalla rubrica
            nome = input("Inserisci il nome: ").strip().lower()
            trovato = False
            for contatto in rubrica:
                if contatto["nome"].lower() == nome:
                    elimina_contatto(contatto)
                    trovato = True
                    break
            if not (trovato):
                print("Contatto non trovato")
            else:
                print("Contatto eliminato")

        elif scelta=="4":
# Visualizzazione elenco contatti in rubrica
            trovato = False
            if len(rubrica)==0:
                print("La rubrica è vuota")
            else:
                print("\nELENCO CONTATTI IN RUBRICA\n")
                print(f" {'NOME' :<15} | {'TELEFONO':<15} | {'CATEGORIA':<15}")
                print(f"-----------------------------------------------------")
                for contatto in rubrica:
                    print(f" {contatto['nome']:<15} | {contatto['telefono']:<15} | {contatto['categoria']:<15}")

        elif scelta=="5":
# Salvataggio dati rubrica su file JSON
            if len(rubrica) == 0:
                print("La rubrica è vuota")
            else:
                salva_rubrica(rubrica)
        elif scelta=="6":
            break
        else :
            print("Scelta non valida")

menu()





