
print ("======ESERCIZI PYTHON - CICLO WHILE======\n    Seleziona un esercizio:")
esercizi = int (input ("1 - Verifica il numero positivo \n2 - Somma delle cifre di un numero "))

if esercizi == 1:
    # 1. Prova a scrivere un programma utilizzando il ciclo while che;
    # - Chiede all'utente di inserire un numero positivo 
    # - Continua a chiedere finchè l'utente non inserisce un numero positivo (>0)
    # - Quando il numero è positivo, stampa : "Hai inserito il numero positivo: x" e termina 

    numero = int (input ("Inserisci un numero positivo:"))
    while numero <= 0: 
        nuovo_numero = int (input("Riprova : Inserisci un numero positivo:"))
        numero = nuovo_numero 
    else:
     print (f"Hai inserito il numero positivo:{numero}")
  

elif esercizi == 2:
# 2. Calcolare la somma delle cifre di un numero   
    numero = int (input("Inserisci il numero:"));
    somma = 0 
    while numero > 0:
        valore = numero % 10
        somma = somma + valore
        numero = numero // 10 
        if numero == 0: 
            print (somma)
            numero = int (input("Inserisci un nuovo numero:"));
            somma = 0 
            continue


    
   

    



