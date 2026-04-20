from generator import generate_password
from checker import check_password
from utils import hash_password, save_password


def show_tips():
    print("\n BONNES PRATIQUES POUR UN MOT DE PASSE SÉCURISÉ :")
    print("- Au moins 12 caractères")
    print("- Mélanger MAJUSCULES, minuscules, chiffres et symboles")
    print("- Éviter : 123456, password, nom, date de naissance")
    print("- Utiliser une phrase secrète (ex: J@imeLeRiz!2024)")
    print("- Ne jamais réutiliser le même mot de passe\n")

def main():
    while True:
        print("\n=== MENU ===")
        print("1. Générer un mot de passe")
        print("2. Tester un mot de passe")
        print("3. Quitter")

        choice = input("Choix : ")

        if choice == "1":
            length = int(input("Longueur du mot de passe : "))
            password = generate_password(length)
            print("Mot de passe généré :", password)
           
            choix = input("Voulez-vous sauvegarder ce mot de passe ? (oui/non) : ").strip().lower()
            if choix in ["oui", "o"]:
                 hashed = hash_password(password)
                 filename = input("Nom du fichier de sauvegarde : ").strip()
            if filename == "":
                filename = "passwords.txt"
            if not filename.endswith(".txt"):
                filename += ".txt"
                save_password(hashed, filename)
                print(" Mot de passe sauvegardé dans", filename)
            else:
                print(" Mot de passe non sauvegardé")

        elif choice == "2":
            password = input("Entrez le mot de passe à tester : ")
            level, feedback = check_password(password)

            print("Niveau :", level)
            if feedback:
                print("Conseils :")
                for f in feedback:
                    print("-", f)
            if level == " FAIBLE":
                print(" Exemple de mot de passe fort :")
                print(generate_password(14))

        elif choice == "3":
            print("Au revoir !")
            break

        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()
    show_tips()
   