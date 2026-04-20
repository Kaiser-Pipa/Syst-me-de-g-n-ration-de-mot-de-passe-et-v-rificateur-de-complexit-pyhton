def check_password(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 1
    else:
        feedback.append(" Trop court (minimum 12 caractères)")

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append(" Ajoute des lettres minuscules")

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append(" Ajoute des lettres MAJUSCULES")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append(" Ajoute des chiffres")

    if any(not c.isalnum() for c in password):
        score += 1
    else:
        feedback.append(" Ajoute des symboles (!@#$...)")

    if "123" in password or "password" in password.lower():
        feedback.append(" Mot de passe très courant et facilement piratable")
        score = 0

    # Niveau
    if score <= 2:
        level = " FAIBLE"
    elif score <= 4:
        level = " MOYEN"
    else:
        level = " FORT"

    return level, feedback