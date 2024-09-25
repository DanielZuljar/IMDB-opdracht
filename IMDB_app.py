def film_toevoegen():
    bestand_toevoegen = open("film_data.txt", "a")
    naam = input("Naam film/serie: ")
    type = input("Film of Serie: ").capitalize()
    genre = input("Genre: ").capitalize()
    rating = float(input("Rating: "))
    beschrijving = input("Beschrijving: ")

    bestand_toevoegen.write(f"\n{naam};;{type};;{genre};;{rating};;{beschrijving}")
    bestand_toevoegen.close()


def main():

    print(film_toevoegen())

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



if __name__ == '__main__':
    main()