
ostoskori = ["omena", "päärynä"]  #

tuloste = "ostoskori on tyhjä" if not ostoskori else f"ostoskorissa on {len(ostoskori)} tuotetta"

print(tuloste)


print("hello")
print("hello", "world")
print("terve", "maailma", "!")


def tulosta_validit(*arvot):
    """
    Sallii minkä vain määrän parametreja, tulostaa vain ne, jotka ovat "Tosia"
    """
    ei_tyhjat = [x for x in arvot if x]

    print(*ei_tyhjat, sep=", ")


tulosta_validit("Matti", None, "Meikäläinen")

tulosta_validit(False, [], "omena", "päärynä")
