import random
import time
import sys

# Tenta importar colorama para visual bonitão, se não tiver, usa padrão
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COR_TITULO = Fore.YELLOW + Style.BRIGHT
    COR_SUCESSO = Fore.GREEN
    COR_TAG = Fore.CYAN
    COR_RESET = Style.RESET_ALL
except ImportError:
    # Fallback se não tiver lib instalada
    COR_TITULO = ""
    COR_SUCESSO = ""
    COR_TAG = ""
    COR_RESET = ""

def carregar_antigravidade():
    print("🚀 Carregando Algoritmos de Engajamento...")
    for i in range(101):
        time.sleep(0.02)
        sys.stdout.write(f"\r[{'#' * (i // 5):<20}] {i}% Otimizando...")
        sys.stdout.flush()
    print("\n")

def gerar_titulos_magneticos(keyword):
    templates = [
        f"O Segredo sobre {keyword} que Ninguém te Conta",
        f"7 Dicas de {keyword} para Iniciantes (A #3 é Inacreditável)",
        f"Pare de Errar no {keyword}: O Guia Definitivo",
        f"Como Dominar {keyword} em 30 Dias ou Menos",
        f"A Verdade Chocante sobre {keyword}",
        f"Tutorial Completo de {keyword}: Do Zero ao Pro",
        f"Por que {keyword} vai Mudar sua Vida em 2024"
    ]
    return random.sample(templates, 5) # Escolhe 5 aleatorios

def gerar_hashtags(keyword):
    base_tags = ["#fyp", "#viral", "#tendencia", "#explore"]
    specific_tags = [f"#{keyword}", f"#{keyword}dicas", f"#{keyword}brasil", f"#{keyword}tutorial", f"#{keyword}hacker"]
    return " ".join(base_tags + specific_tags)

def main():
    print(COR_TITULO + "========================================")
    print("      MÁQUINA DE ATENÇÃO (SEO TOOL)      ")
    print("   Faça as pessoas procurarem por VOCÊ!   ")
    print("========================================" + COR_RESET)
    
    while True:
        tema = input("\n📢 Sobre o que você vai postar hoje? (ou 'sair'): ").strip()
        if tema.lower() == 'sair':
            break
            
        carregar_antigravidade()
        
        print(COR_TITULO + "\n--- 🏆 TÍTULOS DE ALTO CLIQUE (CLICKBAIT DO BEM) ---" + COR_RESET)
        titulos = gerar_titulos_magneticos(tema)
        for i, t in enumerate(titulos, 1):
            print(f"{i}. {t}")
            
        print(COR_TITULO + "\n--- 🚀 HASHTAGS PARA EXPLODIR ---" + COR_RESET)
        print(COR_TAG + gerar_hashtags(tema.replace(" ", "")) + COR_RESET)
        
        print(COR_TITULO + "\n--- 📝 ESTRUTURA DE LEGENDA SUGERIDA ---" + COR_RESET)
        print(f"1. GANCHO: Você sabia que {tema} é mais simples do que parece?")
        print(f"2. VALOR: Neste post, eu te mostro exatamente como resolver...")
        print(f"3. CTA: Salve este post para não perder quando precisar! 👇")
        
        print("\n" + "="*40)

if __name__ == "__main__":
    main()
