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
    global crupier_points

    while crupier_points < 17:
        if len(Cards) == 0:
            print("Brak kart w talii!")
            break

        draw_crupier()

    print(f"Krupier ma: {crupier_points} punktów")


def wynik(player, crupier):
    print(f"\nWynik: {player} pkt vs krupier {crupier} pkt")

    if player > 21:
        print("Gracz przegrał (powyżej 21).")
    elif crupier > 21:
        print("Gracz wygrał!")
    elif player > crupier:
        print("Gracz wygrał!")
    elif player < crupier:
        print("Krupier wygrał!")
    else:
        print("Remis")


def rozgrywka_split(player, numer):
    print(f"\n--- RĘKA {numer} ---")

    while player < 21:
        print(f"Masz {player} punktów")
        print("1 - hit")
        print("2 - stand")

        try:
            y = int(input("Wprowadź co chcesz zrobić: "))
        except ValueError:
            print("Wprowadź 1 lub 2!")
            continue

        if y == 1:
            if len(Cards) == 0:
                break

            card = random.choice(list(Cards.keys()))
            player += Cards[card]
            del Cards[card]

            print("Gracz wylosował:", card)
            print(f"Ręka {numer} ma {player} punktów.")

        elif y == 2:
            break

        else:
            print("Niepoprawny wybór!")

    return player


def play():

    global player_points, crupier_points, Cards

    dalej = 1

    while dalej == 1:

        Cards = Cards.copy()
        player_points = 0
        crupier_points = 0
        save.clear()

        draw()
        draw_crupier()
        draw()

        points()

        if save[0] == save[1]:

            try:
                odp = int(input("Czy chcesz split? 1 - TAK, 2 - NIE: "))
            except ValueError:
                odp = 2

            if odp == 1:

                player1 = save[0]
                player2 = save[1]

                card = random.choice(list(Cards.keys()))
                player1 += Cards[card]
                print("Gracz wylosował:", card)

                del Cards[card]

                card = random.choice(list(Cards.keys()))
                player2 += Cards[card]
                print("Gracz wylosował:", card)

                del Cards[card]

                player1 = rozgrywka_split(player1, 1)
                player2 = rozgrywka_split(player2, 2)

                print("\n--- TURA KRUPIERA ---")
                ranndomly_crupier()

                print("\n--- WYNIKI SPLITU ---")

                wynik(player1, crupier_points)
                wynik(player2, crupier_points)

            else:
                pass

        else:

            while player_points < 21:

                print(f"Masz {player_points} punktów")
                print("1 - hit")
                print("2 - stand")

                try:
                    x = int(input("Wprowadź co chcesz zrobić: "))
                except ValueError:
                    print("Wprowadź 1 lub 2!")
                    continue

                if x == 1:

                    if len(Cards) == 0:
                        break

                    draw()

                elif x == 2:
                    break

                else:
                    print("Niepoprawny wybór!")

            print("\n--- TURA KRUPIERA ---")
            ranndomly_crupier()

            print("\n--- WYNIK ---")
            wynik(player_points, crupier_points)

        print("---------------------------")

        odp = input("Czy chcesz zagrać ponownie? TAK/NIE: ").upper().strip()

        while odp not in ["TAK", "NIE"]:
            print("Niepoprawna odpowiedź!")
            odp = input("Wpisz TAK lub NIE: ").upper().strip()

        if odp == "NIE":
            dalej = 0

    print("Dziękujemy za grę!")


play()
