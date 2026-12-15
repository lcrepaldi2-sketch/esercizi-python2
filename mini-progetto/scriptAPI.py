
import requests

#imposta l'indirizzo https da cercare
url = "https://jsonplaceholder.typicode.com/users"

#prende le informazioni presenti all'indirizzo
risposta=requests.get(url)

#apre il pacchetto ricevuto in formato json e lo trasforma in una lista ordinata
utenti=risposta.json()

if risposta.status_code == 200:
    for utente in utenti:
        print(utente["name"], utente["address"], utente["email"])
else:
    print("Errore nella richiesta! Codice ricevuto: ", risposta.status_code)