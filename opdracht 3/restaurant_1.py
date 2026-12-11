# Opdracht 1 - Bestelprogramma voor een restaurant
RESTAURANT_NAAM = "Restaurant Adam's Keuken"

# Het menu: de key is de naam van het gerecht, de value is de prijs
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}


def toon_menu():
    """Toont alle gerechten op het menu met de prijs erachter."""
    print("\n========== MENU ==========")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<15} € {prijs:>6.2f}")
    print("==========================")


def doe_bestelling():
    """Vraagt de klant wat hij wil bestellen en controleert of het gerecht bestaat."""
    keuze = input("Wat wilt u bestellen? ").strip().lower()

    if keuze in menu:
        prijs = menu[keuze]
        print(f"U heeft {keuze} besteld. De prijs is € {prijs:.2f}.")
    else:
        print(f"Sorry, '{keuze}' staat niet op ons menu.")


def toon_hoofdmenu():
    """Toont de opties van het hoofdmenu."""
    print("\n--- Hoofdmenu ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")


# Start van het programma
print(f"Welkom bij {RESTAURANT_NAAM}!")

doorgaan = True
while doorgaan:
    toon_hoofdmenu()
    keuze = input("Maak een keuze (1, 2 of 3): ").strip()

    if keuze == "1":
        toon_menu()
    elif keuze == "2":
        doe_bestelling()
    elif keuze == "3":
        print("Bedankt voor uw bestelling. Tot ziens!")
        doorgaan = False
    else:
        print("Ongeldige invoer. Kies 1, 2 of 3.")