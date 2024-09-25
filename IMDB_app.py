def film_toevoegen():
    bestand_toevoegen = open("film_data.txt", "a")
    naam = input("Naam film/serie: ")
    type = input("Film of Serie: ").capitalize()
    genre = input("Genre: ").capitalize()
    rating = float(input("Rating: "))
    beschrijving = input("Beschrijving: ")

    bestand_toevoegen.write(f"\n{naam};;{type};;{genre};;{rating};;{beschrijving}")
    bestand_toevoegen.close()

def film_verwijderen():
    bestand_toevoegen = open("film_data.txt", "w")
    naam = input("Geef de naam van de film/serie die je wilt verwijderen: ")

    bestand_toevoegen.write(f"\n{naam}")
    bestand_toevoegen.close()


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
        print(IMDB_dictionary)
        print("------")
    bestand.close()

def main():
    keuze = input("Ben je gebruiker of admin? ")

    if keuze.lower() == "admin":
        keuze_admin = input("Wat wil je doen? Kies uit: Toevoegen, verwijderen. ")
        if keuze_admin.lower() == "toevoegen":
            print(film_toevoegen())

        # elif keuze_admin.lower() == "verwijderen":



    elif keuze.lower() == "gebruiker":
        keuze_gebruiker = input("Wat wil je doen? Kies uit: Opzoeken, rating, beschrijving. ")
        # if keuze_gebruiker.lower() == "opzoeken":

    tekst_naar_lijst_met_dicts()


if __name__ == '__main__':
    main()