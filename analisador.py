# Analisador de logs em Python — v1
# Projeto do plano de estudos (semanas 3 a 6).
# v1: abre um log de exemplo e imprime as linhas com login falho.
# Só usa logs de exemplo (fictícios). Nunca dados reais de terceiros.

ARQUIVO_LOG = "acesso-exemplo.log"


def main():
    print("=== Analisador de logs — v1 ===")
    print(f"Lendo: {ARQUIVO_LOG}\n")

    total_linhas = 0
    falhas = 0

    with open(ARQUIVO_LOG, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            total_linhas += 1
            linha = linha.strip()
            if "Failed password" in linha:
                falhas += 1
                print(linha)

    print(f"\nTotal de linhas lidas: {total_linhas}")
    print(f"Logins falhos encontrados: {falhas}")


if __name__ == "__main__":
    main()
