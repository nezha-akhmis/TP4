
class Animal:
    def parler(self):
        """Méthode à redéfinir dans les classes filles"""
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


# Extension : nouvelle classe Vache
class Vache(Animal):
    def parler(self):
        return "Meuh !"


# Fonction polymorphe
def faire_parler(animal):
    print(animal.parler())


# Démonstration duck typing
class Robot:
    def parler(self):
        return "Bip bop !"


if __name__ == "__main__":
    # Liste polymorphe d'animaux
    animaux = [Chien(), Chat(), Chien(), Vache(), Robot()]

    for a in animaux:
        faire_parler(a)
