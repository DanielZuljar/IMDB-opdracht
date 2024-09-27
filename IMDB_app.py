def tekst_naar_lijst_met_dicts():
    bestand = open("film_data.txt")

    film_bestand_data = bestand.readlines()
    imdb_lijst = []

    for regel in film_bestand_data:
        gestripte_regel = regel.strip()
        lijst_met_data = gestripte_regel.split(";;")
        imdb_dictionary = {
            "naam": lijst_met_data[0],
            "type": lijst_met_data[1],
            "genre": lijst_met_data[2],
            "rating": float(lijst_met_data[3]),
            "aantal_ratings": int(lijst_met_data[4]),
            "beschrijving": lijst_met_data[5],
        }
        imdb_lijst.append(imdb_dictionary)
    bestand.close()
    return imdb_lijst

def film_toevoegen():
    bestand_toevoegen = open("film_data.txt", "a")
    naam = input("Naam film/serie: ")
    type = input("Film of Serie: ").capitalize()
    genre = input("Genre: ").capitalize()
    rating = float(input("Rating: "))
    beschrijving = input("Beschrijving: ")
    aantal_ratings = 1

    bestand_toevoegen.write(f"\n{naam};;{type};;{genre};;{rating};;{aantal_ratings};;{beschrijving}")
    bestand_toevoegen.close()

def film_verwijderen(imdb_lijst):
    bestand_verwijderen = open("film_data.txt", "w")
    naam_verwijder = input("Geef de naam van de film/serie die je wilt verwijderen: ")
    for dictionary in imdb_lijst:
        if dictionary["naam"] == naam_verwijder:
            imdb_lijst.remove(dictionary)
            break
    for index, dictionary in enumerate(imdb_lijst):
        for key, value in dictionary.items():
            bestand_verwijderen.write(f"{value};;")
        if index < len(imdb_lijst)-1:
            bestand_verwijderen.write("\n")
    bestand_verwijderen.close()

def film_opzoeken(imdb_lijst):
    zoeken = open("film_data.txt", "r")
    naam = input("Geef de naam van de show die je wilt opzoeken: ")
    keys_tonen = ["naam", "type", "genre", "rating"]
    for dictionary in imdb_lijst:
        if dictionary["naam"] == naam:
            for key in keys_tonen:
                if key in dictionary:
                    print(f"{key}: {dictionary[key]}")
    zoeken.close()

def filter_op_genre(imdb_lijst):
    zoeken = open("film_data.txt", "r")
    genre = input("Geef de naam van de genre die je wilt opzoeken: ")
    for dictionary in imdb_lijst:
        if dictionary["genre"] == genre:
            if "naam" in dictionary:
                print(f"{dictionary['naam']}")
    zoeken.close()

def rating_toevoegen(imdb_lijst):
    rating = open("film_data.txt", "w")
    naam_film = input("Voor welke film wilt u een rating toevoegen: ")

    for dictionary in imdb_lijst:
        if dictionary["naam"] == naam_film:
            nieuwe_rating = float(input("geef uw nieuwe rating:"))
            totale_rating = dictionary["rating"] * dictionary["aantal_ratings"]
            nieuwe_totale_rating = totale_rating + nieuwe_rating
            nieuw_aantal_ratings = dictionary['aantal_ratings'] + 1

            dictionary["rating"] = nieuwe_totale_rating/nieuw_aantal_ratings
            dictionary["aantal_ratings"] = nieuw_aantal_ratings
            print(f"De nieuwe rating voor {naam_film} is: {dictionary['rating']}")
            break
    else:
        print(f"{naam_film} niet gevonden")
    for index, dictionary in enumerate(imdb_lijst):
        for key, value in dictionary.items():
            rating.write(f"{value};;")
        if index < len(imdb_lijst)-1:
            rating.write("\n")
    rating.close()

def beschrijving_opvragen(imdb_lijst):
    zoeken = open("film_data.txt", "r")
    naam = input("Geef de naam van de show waarvan je de beschrijving wilt opzoeken: ")
    for dictionary in imdb_lijst:
        if dictionary["naam"] == naam:
            print(f"\nBeschrijving: {dictionary['beschrijving']}")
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
                keuze_admin = input("Wat wil je doen? Kies uit: Toevoegen, verwijderen, opzoeken, rating, beschrijving of stop: ")

                if keuze_admin.lower() == "toevoegen":
                    film_toevoegen()

                elif keuze_admin.lower() == "verwijderen":
                    film_verwijderen(imdb_lijst=tekst_naar_lijst_met_dicts())

                elif keuze_admin.lower() == "opzoeken":
                    film_opzoeken(imdb_lijst=tekst_naar_lijst_met_dicts())

                elif keuze_admin.lower() == "rating":
                    rating_toevoegen(imdb_lijst=tekst_naar_lijst_met_dicts())

                elif keuze_admin.lower() == "beschrijving":
                    beschrijving_opvragen(imdb_lijst=tekst_naar_lijst_met_dicts())

                elif keuze_admin.lower() == "filter":
                    filter_op_genre(imdb_lijst=tekst_naar_lijst_met_dicts())

                elif keuze_admin.lower() == "stop":
                    print("De IMDB app wordt afgesloten")

                    app_draait = False
                else:
                    print("Kies een geldige optie")

            else:
                print("Onjuist wachtwoord.")

        elif keuze.lower() == "gebruiker":
            keuze_gebruiker = input("\nWat wil je doen? Kies uit: Opzoeken, rating, beschrijving, filter of stop. ")

            if keuze_gebruiker.lower() == "opzoeken":
                film_opzoeken(imdb_lijst=tekst_naar_lijst_met_dicts())

            elif keuze_gebruiker.lower() == "rating":
                rating_toevoegen(imdb_lijst=tekst_naar_lijst_met_dicts())

            elif keuze_gebruiker.lower() == "beschrijving":
                beschrijving_opvragen(imdb_lijst=tekst_naar_lijst_met_dicts())

            elif keuze_gebruiker.lower() == "filter":
                filter_op_genre(imdb_lijst=tekst_naar_lijst_met_dicts())

            elif keuze_gebruiker.lower() == "stop":
                print("De IMDB app wordt afgesloten.")
                app_draait = False

            else:
                print("Kies een geldige optie.")
        else:
            print("Ongeldige keuze, probeer opnieuw.")



    tekst_naar_lijst_met_dicts()


if __name__ == '__main__':
    main()
