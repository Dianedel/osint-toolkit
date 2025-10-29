#!/usr/bin/env python3
"""
Générateur de formats d'emails OSINT
Génère les formats d'emails courants pour un domaine
"""

import sys
from datetime import datetime

def generate_email_formats(first_name, last_name, domain):
    """Génère les formats d'emails courants"""
    f = first_name.lower()
    l = last_name.lower()

    formats = [
        f"{f}.{l}@{domain}",           # prenom.nom@
        f"{f}{l}@{domain}",             # prenomnom@
        f"{f[0]}.{l}@{domain}",         # p.nom@
        f"{f[0]}{l}@{domain}",          # pnom@
        f"{l}.{f}@{domain}",            # nom.prenom@
        f"{l}{f}@{domain}",             # nomprenom@
        f"{f}_{l}@{domain}",            # prenom_nom@
        f"{f}-{l}@{domain}",            # prenom-nom@
        f"{f}@{domain}",                # prenom@
        f"{l}@{domain}",                # nom@
    ]

    return list(set(formats))  # Enlever les doublons

def main():
    if len(sys.argv) != 4:
        print("Usage: python3 email_finder.py <prenom> <nom> <domaine>")
        print("Exemple: python3 email_finder.py john doe example.com")
        sys.exit(1)

    first_name = sys.argv[1]
    last_name = sys.argv[2]
    domain = sys.argv[3]

    print("\n" + "="*60)
    print("GENERATEUR DE FORMATS D'EMAILS")
    print("="*60)
    print(f"Prénom: {first_name}")
    print(f"Nom: {last_name}")
    print(f"Domaine: {domain}")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60 + "\n")

    emails = generate_email_formats(first_name, last_name, domain)

    print("FORMATS D'EMAILS PROBABLES:")
    print("-"*60)
    for i, email in enumerate(emails, 1):
        print(f"{i:2d}. {email}")

    print("\n" + "-"*60)
    print(f"Total: {len(emails)} formats générés\n")

    # Sauvegarder
    filename = f"emails_{first_name}_{last_name}_{domain.replace('.', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, 'w') as f:
        f.write(f"Formats d'emails pour {first_name} {last_name} @ {domain}\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-"*60 + "\n\n")
        for email in emails:
            f.write(f"{email}\n")

    print(f"[*] Résultats sauvegardés dans: {filename}\n")

if __name__ == "__main__":
    main()
