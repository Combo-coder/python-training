"""
Simulation d'un jeu de casino (roulette)
"""


import random
import math

def check_gain(user_num, user_bet, casino_num, user_token):
    """ 
    fonction qui verifie si le joueur a choisit la même nombre que le casino
    ou la même parité
    """
    

    print("le nombre choisi est: ", casino_num)

    if user_num == casino_num: # si le joueur choisit le nombre exact
        
        user_bet = user_bet * 4 # le joueur obtient 3x sa mise de départ
        user_token = user_token + user_bet
        print("Bravo, vous avez gagné, vous obtenez 3X la valeur de votre mise")

    elif (user_num % 2) == (casino_num % 2): # le joueur choist la même parité
        user_bet = user_bet + math.ceil((1/2) * user_bet) # gain augmenté de moitié
        user_token = user_token + user_bet

        print(" vous recevez la moitie de votre mise car vous avez la meme parite")

    else:
        print("vous n'avez pas le bon nombre ni la bonne parite...")
        print("desole, ce sera pou une prochaine fois peut etre")

    return user_token

    

CASINO_MAX_NUM = 49
CASINO_MIN_NUM = 0
restart = 'O'

keep_play = "O"

while restart.upper() == 'O':

    print( "BIENVENU DANS LE JEU DE ROULETTE A NOTRE CAZINO")

    user_token = 50
    keep_play = "O"

    print("vous disposez de ", user_token, " jetons pour debuter ")

    while user_token > 0 and keep_play.upper() == "O":
        user_bet = ""
        user_number_choice = ""

        
        casino_random_number = random.randrange(50)

        while type(user_number_choice) is not type(0) or not CASINO_MIN_NUM < user_number_choice <= CASINO_MAX_NUM:
            try:
                user_number_choice = int(input("choissisez votre chiffre de 0 à 49: "))

                if not CASINO_MIN_NUM < user_number_choice <= CASINO_MAX_NUM:
                    raise TypeError
            
            except ValueError:
                print("le choix doit etre un nombre entier")

            except TypeError:
                print ("les nombres possibles sont entre 0 et 49 ")




        while type(user_bet) is not type(0) or not 0 < user_bet <= user_token:
            try:
                user_bet = int(input("veuillez entrer votre mise : "))
                if not 0 < user_bet <= user_token:
                    raise TypeError

            except ValueError:
                print("la mise doit etre un nombre entier ")

            except TypeError:
                print("la mise doit etre comprise dans vos jetons et superieur a 0 ")

        user_token = user_token - user_bet
        print("jetons restants : ", user_token)

        print(" lancement de la roulette ... ")

        user_token = check_gain(user_number_choice, user_bet, casino_random_number, user_token)

        if user_token > 0:
            print("Vous avez ", user_token, " jetons")
            keep_play = input("voulez vous continuer ? O/N : ")

        else:
            print("vous n'avez plus de jetons!")

    print("vous terminez avec ", user_token, " jetons")
    restart = input('voulez vous RECOMMENCER ? O/N: ')


