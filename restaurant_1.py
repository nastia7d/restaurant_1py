
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}


def toon_menu():
    print("MENU")

    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<15} €{prijs:.2f}")


def doe_bestelling():
    print("Wat wilt u bestellen?")
    bestelling = input("Gerecht: ").lower().strip()

    if bestelling in menu:
        prijs = menu[bestelling]
        print(f"Uw bestelling van {bestelling} is bevestigd!")
        print(f"Prijs: €{prijs:.2f}")
    else:
        print(f"Sorry, {bestelling} staat niet op ons menu.")


print("Welkom bij Anastasia's Restaurant!")

while True:
    print("\nWat wilt u doen?")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")

    keuze = input("Maak uw keuze (1, 2 of 3): ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        print("Bedankt voor uw bezoek!")
        print("Uw bestelling is afgerond.")
        break

    else:
        print("Ongeldige invoer. Kies 1, 2 of 3.")
