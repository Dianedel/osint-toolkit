#!/usr/bin/env python3
"""
Analyseur de technologies web OSINT
Identifie les technologies utilisées par un site web
"""

import requests
import sys
from datetime import datetime
from urllib.parse import urlparse

def analyze_headers(url):
    """
    Analyse les headers HTTP d'un site

    Args:
        url: URL du site à analyser

    Returns:
        dict: Dictionnaire avec les informations trouvées
    """
    results = {
        'server': 'Non détecté',
        'technologies': [],
        'security_headers': {},
        'cookies': []
    }

    try:
        # Ajouter https:// si pas de protocole
        if not url.startswith('http'):
            url = f'https://{url}'

        print(f"[*] Connexion à {url}...")
        response = requests.get(url, timeout=10, allow_redirects=True)

        # Serveur web
        if 'Server' in response.headers:
            results['server'] = response.headers['Server']

        # Technologies détectées via headers
        tech_headers = {
            'X-Powered-By': 'Langage/Framework',
            'X-Generator': 'CMS/Générateur',
            'X-AspNet-Version': 'ASP.NET',
            'X-Drupal-Cache': 'Drupal',
            'X-Varnish': 'Varnish Cache'
        }

        for header, tech in tech_headers.items():
            if header in response.headers:
                results['technologies'].append(f"{tech}: {response.headers[header]}")

        # Headers de sécurité
        security_headers = [
            'Strict-Transport-Security',
            'Content-Security-Policy',
            'X-Frame-Options',
            'X-Content-Type-Options',
            'X-XSS-Protection',
            'Referrer-Policy',
            'Permissions-Policy'
        ]

        for header in security_headers:
            if header in response.headers:
                results['security_headers'][header] = '✓ Présent'
            else:
                results['security_headers'][header] = '✗ Absent'

        # Cookies
        if response.cookies:
            for cookie in response.cookies:
                results['cookies'].append(cookie.name)

        # Détection basique dans le HTML
        html = response.text.lower()

        # Détection CMS/Frameworks
        if 'wordpress' in html or 'wp-content' in html:
            results['technologies'].append('CMS: WordPress')
        if 'drupal' in html:
            results['technologies'].append('CMS: Drupal')
        if 'joomla' in html:
            results['technologies'].append('CMS: Joomla')
        if 'react' in html or 'reactjs' in html:
            results['technologies'].append('Framework: React')
        if 'angular' in html or 'ng-' in html:
            results['technologies'].append('Framework: Angular')
        if 'vue' in html or 'vuejs' in html:
            results['technologies'].append('Framework: Vue.js')

        return results

    except requests.exceptions.RequestException as e:
        print(f"[!] Erreur de connexion: {e}")
        return None

def main():
    # Vérifier les arguments
    if len(sys.argv) != 2:
        print("Usage: python3 tech_analyzer.py <url>")
        print("Exemple: python3 tech_analyzer.py example.com")
        sys.exit(1)

    url = sys.argv[1]
    domain = urlparse(url if url.startswith('http') else f'https://{url}').netloc or url

    print("\n" + "="*60)
    print("ANALYSEUR DE TECHNOLOGIES WEB")
    print("="*60)
    print(f"Cible: {url}")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60 + "\n")

    # Analyser le site
    results = analyze_headers(url)

    if not results:
        print("\n[!] Impossible d'analyser le site\n")
        sys.exit(1)

    # Afficher les résultats
    print("\n" + "-"*60)
    print("SERVEUR WEB")
    print("-"*60)
    print(f"Serveur détecté: {results['server']}\n")

    print("-"*60)
    print("TECHNOLOGIES DETECTEES")
    print("-"*60)
    if results['technologies']:
        for tech in results['technologies']:
            print(f"• {tech}")
    else:
        print("Aucune technologie spécifique détectée")
    print()

    print("-"*60)
    print("HEADERS DE SECURITE")
    print("-"*60)
    for header, status in results['security_headers'].items():
        symbol = "✓" if "Présent" in status else "✗"
        print(f"{symbol} {header}: {status}")
    print()

    print("-"*60)
    print("COOKIES")
    print("-"*60)
    if results['cookies']:
        print(f"Nombre de cookies: {len(results['cookies'])}")
        for cookie in results['cookies'][:5]:  # Limiter à 5
            print(f"• {cookie}")
        if len(results['cookies']) > 5:
            print(f"... et {len(results['cookies']) - 5} autre(s)")
    else:
        print("Aucun cookie détecté")
    print()

    # Sauvegarder les résultats
    filename = f"tech_analysis_{domain.replace('.', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write("ANALYSE TECHNOLOGIES WEB\n")
        f.write("="*60 + "\n")
        f.write(f"Cible: {url}\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*60 + "\n\n")

        f.write("SERVEUR WEB\n")
        f.write("-"*60 + "\n")
        f.write(f"{results['server']}\n\n")

        f.write("TECHNOLOGIES\n")
        f.write("-"*60 + "\n")
        for tech in results['technologies']:
            f.write(f"• {tech}\n")
        f.write("\n")

        f.write("HEADERS DE SECURITE\n")
        f.write("-"*60 + "\n")
        for header, status in results['security_headers'].items():
            f.write(f"{header}: {status}\n")
        f.write("\n")

        f.write("COOKIES\n")
        f.write("-"*60 + "\n")
        f.write(f"Nombre: {len(results['cookies'])}\n")
        for cookie in results['cookies']:
            f.write(f"• {cookie}\n")

    print(f"[*] Résultats sauvegardés dans: {filename}\n")

if __name__ == "__main__":
    main()
