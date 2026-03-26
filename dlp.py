from prime import is_probable_prime
from math import sqrt
import random


#Exercice 1
#Q1
def bezout(a, b):
    u0 =1
    v1= 1
    u1= 0
    v0 = 0
    while (b != 0):
        q = a //b
        r = a % b
        a= b
        b= r
        u2 = u0 -q *u1
        v2 = v0-q*v1
        u0=u1
        u1= u2
        v0=v1
        v1= v2
    return (a, u0, v0)


#Q2
def inv_mod(a, n):
    if(n<= 0 or n ==1):
        return None
    a_mod = a % n #cas a négatif

    if(a_mod == 0):
        return None #(car pgcd(a, n) = n != 1)
    pgcd, u, v = bezout(a,n)

    if(pgcd != 1):
        return None
    
    return u % n #pour gérer le cas où u est négatif


def invertibles(N):
    inv = set()
    if(N<1): #si N est négatif alors pas d'inverse modulaire de l'anneau Z/NZ
        return set()
    
    for i in range (1, N):
        pgcd, u,v = bezout(i, N)
        if(pgcd == 1): 
            inv.add(i)
    return inv

#Q3
def phi(N): #les nombres premiers entre eux ont leurs pgcd égal à 1
    s=invertibles(N) #on utilise la liste des inverses modulaires calculée précédemment
    return len(s)

def exp(a, n, p):
        r =1
        a = a %p
        binaire = bin(n)[2:] #conversion en binaire de n (sans le 0b)

        for bit in binaire :
            r = r**2 % p
            if bit == '1':
                r = r*a % p
        print(r)
        return r 


#Q2
def factor(n):
    facteurs = []
    d = 2  
    cpt=0
    #on vérifie si 2 ets un facteur de n
    while ( n % d) == 0:  
        cpt += 1
        n //= d
    if cpt > 0:  
        facteurs.append((d, cpt))
    
    d = 3  # on passe aux nombres impairs
    while (d * d <= n):  # vérification jusqu'à √n
        cpt = 0
        while (n % d == 0):
            cpt += 1
            n //= d
        if cpt > 0:
            facteurs.append((d, cpt))
        d += 2  # on passe au nombre impair suivant
  # Si après la boucle n > 1, c'est que n est un facteur premier
    if n > 1:
        facteurs.append((n, 1))
   

    print(facteurs)
    return facteurs


#Q3
def order(g, p, factors_p_minus1):
    ord = p - 1 #on part de l'ordre max
    for i,j in factors_p_minus1:
        while ord % i== 0:
            if pow(g, ord // i, p) == 1: #on utulise la définition de l'odre
                ord //= i #on réduit l'odre d'un facteur i
            else:
                break #si la condition échoue, sortie du while
    return ord #on retourne l'odre minimal



#Q4
def find_generator(p, factors_p_minus1):
     #on teste tous les entiers de 2 à p-1
     for g in range(2, p): 
        #on vérifie si c'est l'odre maximal
        if order(g, p, factors_p_minus1) == p - 1:  
            return g
        return None 

#Q5
import random

def generate_safe_prime(k):
    while True:
        # On suppose que k est suffisamment grand pour éviter des problèmes avec la plage.
        q = 2 * k + 1  # q est un nombre premier probable, on le calcule

        # Vérifier si q est un nombre premier probable
        if is_probable_prime(q):
            # Calculer p en fonction de q
            p = 2 * q + 1

            # Vérifier si p est aussi un nombre premier probable
            if is_probable_prime(p):
                return p

#Q6
def bsgs(n, g, p):
    """
    Résout g^x = n (mod p) pour x, avec g générateur modulo p
    en utilisant l'algorithme Baby-Step Giant-Step.
    """
    from math import isqrt

    N = p - 1  # ordre du groupe multiplicatif modulo p
    m = isqrt(N) + 1  # taille des "baby steps"

    # Baby steps : construire un dictionnaire {g^j mod p : j}
    baby_steps = {}
    gj = 1
    for j in range(m):
        baby_steps[gj] = j
        gj = (gj * g) % p

    # Calculer g^(-m) mod p
    g_inv_m = pow(g, -m, p)  # inverse modulo p

    # Giant steps : parcourir n * g^(-m*i) jusqu'à trouver correspondance
    gamma = n
    for i in range(m):
        if gamma in baby_steps:
            return i * m + baby_steps[gamma]
        gamma = (gamma * g_inv_m) % p

    return None  # si aucune solution n'est trouvée
