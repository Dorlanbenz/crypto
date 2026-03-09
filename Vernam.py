def chiffrerVernam (cle, message) :

    if len(message) != len(cle) :
        taille_cle = ""
        while len(taille_cle) < len(message) :
            taille_cle += cle

        taille_cle = taille_cle[:len(message)]

        chiffrerMessage = ""

        for i in range(len(message)) :
            if taille_cle[i] == message[i] :
                chiffrerMessage += "0"
            else:
                chiffrerMessage += "1"
    else:

        chiffrerMessage = ""

        for i in range(len(message)):
            if cle[i] == message[i]:
                chiffrerMessage += "0"
            else:
                chiffrerMessage += "1"

    return  chiffrerMessage


message = "11100101"
cle = "01101110"

print("message :" , message)
print("cle  :", cle)

print(chiffrerVernam(cle, message))

print("=============//=============")

def dechiffrerVernam (cle, messageChiffre) :

    if len(messageChiffre) != len(cle) :
        taille_cle = ""
        while len(taille_cle) < len(messageChiffre) :
            taille_cle += cle

        taille_cle = taille_cle[:len(messageChiffre)]

        dechiffrerMessage = ""

        for i in range(len(messageChiffre)) :
            if taille_cle[i] == messageChiffre[i]:
                dechiffrerMessage += "0"
            else:
                dechiffrerMessage += "1"
    else:

        dechiffrerMessage = ""

        for i in range(len(messageChiffre)):
            if cle[i] == messageChiffre[i]:
                dechiffrerMessage += "0"
            else:
                dechiffrerMessage += "1"

    return dechiffrerMessage

messageChiffre = chiffrerVernam(cle, message)

print("messageChiffre :", messageChiffre)
print("cle  :", cle)

print(dechiffrerVernam(cle, messageChiffre))