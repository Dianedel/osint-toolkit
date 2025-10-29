#!/usr/bin/env python3
"""
Vérificateur de sous-domaines OSINT
Teste une liste de sous-domaines courants pour un domaine donné
"""

import socket
import sys
from datetime import datetime

def check_subdomain(subdomain, domain):
    """
    Vérifie si un sous-domaine existe

    Args:
        subdomain: Le sous-domaine à tester (ex: 'www')
        domain: Le domaine principal (ex: 'example.com')

    Returns:
        tuple: (sous-domaine complet, IP) si existe, None sinon
    """
    full_domain = f"{subdomain}.{domain}"
    try:
        ip = socket.gethostbyname(full_domain)
        return (full_domain, ip)
    except socket.gaierror:
        return None

def main():
    # Vérifier les arguments
    if len(sys.argv) != 2:
        print("Usage: python3 subdomain_checker.py <domaine>")
        print("Exemple: python3 subdomain_checker.py example.com")
        sys.exit(1)
    
    domain = sys.argv[1]
    
    # Liste de sous-domaines courants à tester
    subdomains = [
        'www', 'mail', 'ftp', 'smtp', 'pop', 'ns1', 'ns2',
        'webmail', 'admin', 'blog', 'dev', 'test', 'staging',
        'api', 'mobile', 'vpn', 'remote', 'shop', 'store',
        'support', 'help', 'forum', 'portal', 'secure'
    ]
    
    print(f"\n[*] Vérification des sous-domaines pour: {domain}")
    print(f"[*] Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"[*] Nombre de sous-domaines à tester: {len(subdomains)}\n")
    print("-" * 60)
    
    # Liste pour stocker les résultats
    found_subdomains = []
    
    # Tester chaque sous-domaine
    for subdomain in subdomains:
        result = check_subdomain(subdomain, domain)
        if result:
            full_domain, ip = result
            print(f"[+] TROUVÉ: {full_domain} -> {ip}")
            found_subdomains.append((full_domain, ip))
        else:
            print(f"[-] Introuvable: {subdomain}.{domain}")
    
    # Afficher le résumé
    print("-" * 60)
    print(f"\n[*] Résultats: {len(found_subdomains)} sous-domaine(s) trouvé(s)")
    
    # Sauvegarder les résultats
    if found_subdomains:
        filename = f"subdomains_{domain.replace('.', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w') as f:
            f.write(f"Sous-domaines trouvés pour {domain}\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("-" * 60 + "\n\n")
            for subdomain, ip in found_subdomains:
                f.write(f"{subdomain} -> {ip}\n")
        
        print(f"[*] Résultats sauvegardés dans: {filename}\n")
    else:
        print("[!] Aucun sous-domaine trouvé\n")

if __name__ == "__main__":
    main()
