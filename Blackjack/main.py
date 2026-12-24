import random
from cards import Cards

player_points = 0
crupier_points = 0
save = []

def points():
    global player_points, crupier_points
    print(f"Gracz ma: {player_points}")
    print(f"Krupier ma: {crupier_points}")


def draw():
    global player_points, Cards
    card = random.choice(list(Cards.keys()))
    value = Cards[card]
    player_points += value
    print("Gracz wylosował:", card)
    save.append(value)
    del Cards[card]

def draw_crupier():
    global crupier_points, Cards
    enemy = random.choice(list(Cards.keys()))
    value = Cards[enemy]
    crupier_points += value
    print("Krupier wylosował:", enemy)
    del Cards[enemy]

def ranndomly_crupier():
    global player_points, crupier_points
    while crupier_points < player_points and crupier_points < 17: 
        draw_crupier()
    points()

def play():
    
    global player_points, crupier_points
    player_points = 0
    crupier_points = 0
    dalej = 1
    while dalej == 1:
        save.clear()

        draw()
        draw_crupier()
        draw()
        points()

        if save[0] == save[1]:
            odp = int(input("Czy chcesz split? 1 - TAK, 2 - NIE: "))
            if odp == 1:
                player1 = save[0]
                player2 = save[1]

                card = random.choice(list(Cards.keys()))
                player1 += Cards[card]
                print("Gracz wylosował:", card)
                del Cards[card]
                print(f"Ręka 1 ma {player1} punktów.")
                while player1 < 21:
                    print("1 - hit")
                    print("2 - stand")
                    y = int(input("Wprowadź co chcesz zrobić: "))
                    if y == 1:
                        card = random.choice(list(Cards.keys()))
                        player1 += Cards[card]
                        print("Gracz wylosował:", card)
                        del Cards[card]
                        print(f"Ręka 1 ma {player1} punktów.")
                    else:
                        break

                card = random.choice(list(Cards.keys()))
                player2 += Cards[card]
                del Cards[card]
                print("Gracz wylosował:", card)
                print(f"Ręka 2 ma {player2} punktów.")
                while player2 < 21:
                    print("1 - hit")
                    print("2 - stand")
                    y = int(input("Wprowadź co chcesz zrobić: "))
                    if y == 1:
                        card = random.choice(list(Cards.keys()))
                        player2 += Cards[card]
                        del Cards[card]
                        print("Gracz wylosował:", card)
                        print(f"Ręka 2 ma {player2} punktów.")
                    else:
                        ranndomly_crupier()
                        break

                print("\n--- WYNIKI SPLITU ---")
                for i, wynik in enumerate([player1, player2], start=1):
                    print(f"Ręka {i}: {wynik} pkt vs krupier {crupier_points}")
                    if wynik > 21:
                        print("Gracz przegrał (powyżej 21).")
                    elif wynik > crupier_points or crupier_points > 21:
                        print("Gracz wygrał!")
                    elif wynik < crupier_points:
                        print("Krupier wygrał!")
                    else:
                        print("Remis")
                return

        while player_points < 21:
            print(f"Masz {player_points} punktów")
            print("1 - hit")
            print("2 - stand")
            x = int(input("Wprowadź co chcesz zrobić: "))
            if x == 1:
                if player_points < 21:
                    draw()
                else:
                    ranndomly_crupier()
                    break
            elif x == 2:
                ranndomly_crupier()
                break

        print("\n--- WYNIK ---")
        if player_points > 21:
            print("Gracz przegrał (powyżej 21).")
        elif player_points > crupier_points or crupier_points > 21:
            print("Gracz wygrał!")
        elif player_points < crupier_points:
            print("Krupier wygrał!")
        else:
            print("Remis")
        print("---------------------------")
        odp = int(input("Czy chcesz zagrać ponownie? 1 - TAK, 2 - NIE"))
        if(odp == "NIE"):
            dalej = 0
        elif(odp == "TAK"):
            continue
        elif(odp!="TAK" or odp!="NIE"):
            while (odp!="TAK" or odp!="NIE")
            
play()
