from abc import ABC, abstractmethod


# ------------------------------------------------------
# Classe abstraite Paiement
# ------------------------------------------------------
class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = float(montant)

    @abstractmethod
    def payer(self):
        """Retourne un message de confirmation"""
        pass


# ------------------------------------------------------
# Paiement par carte bancaire
# ------------------------------------------------------
class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not (isinstance(numero, str) and numero.isdigit()):
            raise ValueError("Le numéro de carte doit contenir uniquement des chiffres.")
        if len(numero) not in (13, 16):
            raise ValueError("Numéro carte invalide (13 ou 16 chiffres).")

        if not (isinstance(cvv, str) and cvv.isdigit() and len(cvv) == 3):
            raise ValueError("CVV invalide (3 chiffres).")

        self.numero = numero
        self.cvv = cvv

    def payer(self):
        return f"Paiement de {self._montant:.2f} € par Carte Bancaire **** **** **** {self.numero[-4:]} effectué."


# ------------------------------------------------------
# Paiement PayPal
# ------------------------------------------------------
class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Email PayPal invalide.")
        if len(token) < 6:
            raise ValueError("Token PayPal trop court.")

        self.email = email
        self.token = token

    def payer(self):
        return f"Paiement de {self._montant:.2f} € via PayPal (compte {self.email}) confirmé."


# ------------------------------------------------------
# Paiement Crypto
# ------------------------------------------------------
class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)

        if len(wallet_id) < 6:
            raise ValueError("Identifiant wallet trop court.")

        if reseau.upper() not in ("BTC", "ETH", "BNB", "SOL"):
            raise ValueError("Réseau crypto non supporté.")

        self.wallet_id = wallet_id
        self.reseau = reseau.upper()

    def payer(self):
        return f"Transaction crypto de {self._montant:.6f} {self.reseau} envoyée depuis {self.wallet_id}."


# ------------------------------------------------------
# Fonction polymorphe
# ------------------------------------------------------
def traiter_paiements(liste):
    """Appelle payer() sur chaque paiement (polymorphisme pur)"""
    for paiement in liste:
        print(paiement.payer())


# ------------------------------------------------------
# Programme principal
# ------------------------------------------------------
if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "1234567890123", "123"),
        CarteBancaire(75.90, "4444333322221111", "999"),
        PayPal(50, "client@example.com", "TOK12345"),
        PayPal(20, "test@paypal.com", "ABCDEFG"),
        Crypto(0.0025, "WALLET12345", "BTC"),
        Crypto(0.15, "CRYPTOWALLET777", "ETH")
    ]

    traiter_paiements(paiements)
