# ============================================================
# DECOMPOSITION EN FACTEURS PREMIERS
# ============================================================
# Cette fonction décompose un entier n en facteurs premiers.
# Elle renvoie une liste de couples (p, e) où :
#   p = facteur premier
#   e = puissance de ce facteur
#
# Exemple :
# 1500 = 2^2 * 3^1 * 5^3
# la fonction renvoie : [(2,2),(3,1),(5,3)]

def decomposition_primaire(n):
    facteurs = []   # liste qui va contenir les facteurs premiers
    d = 2           # premier diviseur à tester

    # on teste tous les diviseurs jusqu'à sqrt(n)
    while d * d <= n:

        # si d divise n
        if n % d == 0:
            e = 0

            # on compte combien de fois d divise n
            while n % d == 0:
                n //= d
                e += 1

            # on ajoute (facteur, puissance)
            facteurs.append((d, e))

        # on teste le diviseur suivant
        d += 1

    # si à la fin n > 1 alors n est lui-même premier
    if n > 1:
        facteurs.append((n, 1))

    return facteurs


# Remarque :
# On pourrait aussi faire cette décomposition avec le
# crible d'Ératosthène (méthode plus rapide pour beaucoup de nombres).


# Exemple d'utilisation
print(decomposition_primaire(1500))


# ============================================================
# FONCTION INDICATRICE D'EULER φ(n)
# ============================================================
# φ(n) donne le nombre d'entiers inférieurs à n
# qui sont premiers avec n.
#
# Si :
# n = p1^e1 * p2^e2 * ... * pk^ek
#
# alors :
# φ(n) = (p1^e1 - p1^(e1-1)) * ... * (pk^ek - pk^(ek-1))

def phi(n):

    # on récupère la décomposition en facteurs premiers
    facteurs = decomposition_primaire(n)

    resultat = 1

    # application de la formule d'Euler
    for p, e in facteurs:
        resultat *= (p ** e - p ** (e - 1))

    return resultat


# Exemples
print(phi(1500))
print(phi(phi(1500)))
print()


# ============================================================
# ALGORITHME DE BEZOUT
# ============================================================
# Paramètres :
# a = premier entier
# b = deuxième entier
#
# Résultat :
# (pgcd, u, v) tels que :
#
# a*u + b*v = pgcd(a,b)
#
# Dans RSA on utilise Bézout pour trouver l'inverse modulaire.

"Bezout : param --> a : entier e, b : entier pih(N)"
"Resultat : (pgcd de a et b, u, v)"

def Bezout(a, b):

    # coefficients pour la combinaison linéaire
    xa, ya, xb, yb = 1,0,0,1

    # algorithme d'Euclide étendu
    while b != 0:
        q = a // b

        a, xa, ya, b, xb, yb = (
            b,
            xb,
            yb,
            a - q * b,
            xa - q * xb,
            ya - q * yb
        )

    # on renvoie pgcd, u, v
    if a < 0 :
        return -a, -xa, -ya

    return a, xa, ya


# ============================================================
# PGCD
# ============================================================
# On récupère simplement le premier élément retourné par Bézout

def pgcd(a, b):
    return Bezout(a, b)[0]


# ============================================================
# INVERSE MODULAIRE
# ============================================================
# On utilise Bézout pour trouver u tel que :
#
# a*u + b*v = 1
#
# donc :
#
# a*u ≡ 1 (mod b)
#
# Donc u est l'inverse modulaire de a modulo b.
#
# On prend u mod b pour éviter les valeurs négatives.

def inverse_modulaire(a, b):
    return Bezout(a, b)[1] % b


# ============================================================
# PUISSANCE MODULAIRE RAPIDE
# ============================================================
# Calcule :
#
# base^exposant mod modulo
#
# On fait le modulo à chaque multiplication pour éviter
# d'avoir des nombres énormes.
#
# Méthode : exponentiation rapide (square and multiply)

def puissance_modulaire(base, exposant, modulo):

    resultat = 1

    # on réduit déjà la base modulo N
    base = base % modulo

    while exposant > 0:

        # si l'exposant est impair
        if exposant % 2 == 1:

            # multiplication + modulo
            resultat = (resultat * base) % modulo

        # on met la base au carré
        base = (base * base) % modulo

        # on divise l'exposant par 2
        exposant = exposant // 2

    return resultat


# ============================================================
# CHIFFREMENT RSA
# ============================================================
# Formule :
#
# C = M^e mod N
#
# M = message
# e = clé publique
# N = module

def chiffrement(message, e, N):
    return puissance_modulaire(message, e, N)


# ============================================================
# DECHIFFREMENT RSA
# ============================================================
# Formule :
#
# M = C^d mod N
#
# C = message chiffré
# d = clé privée

def dechiffrement(chiffre, d, N):
    return puissance_modulaire(chiffre, d, N)



# ============================================================
# PROGRAMME PRINCIPAL RSA
# ============================================================

print("===============================================================================================")
print("                                        RSA                                                    ")

print()

# Message à chiffrer
message = 10331

# nombres premiers p et q
n = 101
p = 103

# exposant public
e = 7


# calcul de N
N = n * p

print("val N = n * p : ", N)


# calcul de φ(N)
print("val phi : " , phi(N))


# ============================================================
# Calcul de d (clé privée)
#
# On cherche :
#
# e*d ≡ 1 mod φ(N)
#
# donc d est l'inverse modulaire de e modulo φ(N)
# ============================================================

print("val Bezout : ", Bezout(e,phi(N)))


# vérification que e et φ(N) sont premiers entre eux
print("PGCD de " +  str(e) + " et "  + str(phi(N)) + " est : ",pgcd(e,phi(N)))


# calcul de la clé secrète d
d = inverse_modulaire(e, phi(N))

print("coef u (val de d qui est clé secrete) : ", inverse_modulaire(e, phi(N)))

# coefficient v de Bézout
print("coef v : ", Bezout(e,phi(N))[2])


# ============================================================
# Vérification que le message est premier avec N
# (condition pour appliquer Euler)
# ============================================================

print("PGCD de " +  str(message) + " et "  + str(N) + " est : ",pgcd(message,N))

print()


# ============================================================
# CHIFFREMENT
# ============================================================

chiffre = chiffrement(message, e, N)

print("Message chiffré :", chiffre)


# ============================================================
# DECHIFFREMENT
# ============================================================

dechiffre = dechiffrement(chiffre, d, N)

print("Message déchiffré :", dechiffre)