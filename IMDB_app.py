def tekst_naar_lijst_met_dicts():
    bestand = open("film_data.txt")

    film_bestand_data = bestand.readlines()
    IMDB_lijst = []

    for regel in film_bestand_data:
        gestripte_regel = regel.strip()
        lijst_met_data = gestripte_regel.split(";;")
        IMDB_dictionary = {
            "naam": lijst_met_data[0],
            "type": lijst_met_data[1],
            "genre": lijst_met_data[2],
            "rating": float(lijst_met_data[3]),
            "beschrijving": lijst_met_data[4],
        }
        IMDB_lijst.append(IMDB_dictionary)
    bestand.close()
    return IMDB_lijst

def film_toevoegen():
    bestand_toevoegen = open("film_data.txt", "a")
    naam = input("Naam film/serie: ")
    type = input("Film of Serie: ").capitalize()
    genre = input("Genre: ").capitalize()
    rating = float(input("Rating: "))
    beschrijving = input("Beschrijving: ")

    bestand_toevoegen.write(f"\n{naam};;{type};;{genre};;{rating};;{beschrijving}")
    bestand_toevoegen.close()

def film_verwijderen(IMDB_lijst):
    bestand_verwijderen = open("film_data.txt", "w")
    naam_verwijder = input("Geef de naam van de film/serie die je wilt verwijderen: ")
    for dictionary in IMDB_lijst:
        if dictionary["naam"] == naam_verwijder:
            IMDB_lijst.remove(dictionary)
            break
    for index, dictionary in enumerate(IMDB_lijst):
        for key, value in dictionary.items():
            bestand_verwijderen.write(f"{value};;")
        if index < len(IMDB_lijst)-1:
            bestand_verwijderen.write("\n")
    bestand_verwijderen.close()

def film_opzoeken(IMDB_lijst):
    zoeken = open("film_data.txt", "r")
    naam = input("Geef de naam van de show die je wilt opzoeken: ")
    for dictionary in IMDB_lijst:
        if dictionary["naam"] == naam:
            for key, value in dictionary.items():
                print(f"\n{key}: {value}")
    zoeken.close()


def main():
    print("\nWelkom bij de IMDb python app!"
          "\n----------------------")
    keuze = input("Ben je gebruiker of admin? ")
    app_draait = True

    while app_draait:

        if keuze.lower() == "admin":
            wachtwoord = "wachtwoord"
            wachtwoord_invoer = input("Voer wachtwoord in:  ")
            if wachtwoord_invoer == wachtwoord:
                keuze_admin = input("Wat wil je doen? Kies uit: Toevoegen, verwijderen of stop: ")
                if keuze_admin.lower() == "toevoegen":
                    print(film_toevoegen())
                elif keuze_admin.lower() == "verwijderen":
                    print(film_verwijderen(IMDB_lijst=tekst_naar_lijst_met_dicts()))
                elif keuze_admin.lower() == "stop":
                    print("De IMDB app wordt afgesloten")
                    app_draait = False
                else:
                    print("Kies een geldige optie")
            else:
                print("Onjuist wachtwoord.")

        elif keuze.lower() == "gebruiker":
            keuze_gebruiker = input("Wat wil je doen? Kies uit: Opzoeken, rating, beschrijving, stop. ")

            if keuze_gebruiker.lower() == "opzoeken":
                print(film_opzoeken(IMDB_lijst=tekst_naar_lijst_met_dicts()))

            # elif keuze_gebruiker.lower() == "rating":
            #     input("Geef de naam van de show en jouw rating (1-10): ")
            #
            # elif keuze_gebruiker.lower() == "beschrijving":
            #     input("Geef de naam van de show en jouw beschrijving: ")
            elif keuze_gebruiker.lower() == "stop":
                app_draait = False
            #
            # else:
            #     print("Kies een geldige optie.")



    tekst_naar_lijst_met_dicts()


if __name__ == '__main__':
    main()
