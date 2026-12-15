import requests
import time
import sys


def main(banana):
    
    inicio = time.perf_counter()  
    response = requests.get(url, timeout=10)
    fim = time.perf_counter()

    tempo_resposta = fim - inicio
    milisegundos = tempo_resposta * 1000
    
    if response.history:
        for history in response.history:
            print(f"[+] redirect {history.url} -> {history.status_code}")
    else:
        pass

    
    SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Content-Type-Options",
    "X-Frame-Options",
    "Referrer-Policy",
    "Permissions-Policy",
    "Cross-Origin-Opener-Policy",
    "Cross-Origin-Embedder-Policy",
    "Cross-Origin-Resource-Policy",
    "X-XSS-Protection",
    "X-Permitted-Cross-Domain-Policies",
    "Cache-Control",
    "Clear-Site-Data",
    ]
    
    for header in SECURITY_HEADERS:
        if header in response.headers:
            print(f"headers --> {header} http code --> {response.status_code}")
        else:
            print(f"[+]{url}--->{response.status_code}")



url = sys.argv[1]
main(url)
