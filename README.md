# Analisador de logs em Python

Projeto prático do plano de estudos de cibersegurança — feito em versões
pequenas e publicado no GitHub, uma por sessão de sábado.

## O que faz (v1)

Lê um arquivo de log de acessos e imprime as linhas com login falho.
É o tipo de tarefa real de um analista júnior e de um freela de suporte
e segurança: olhar o log, achar o estranho, mostrar o que encontrou.

## Como rodar

```bash
python analisador.py
```

Precisa só do Python 3 instalado, sem nenhuma biblioteca extra.
Roda até num PC simples — não precisa de máquina forte.

## Exemplo de saída

```
=== Analisador de logs — v1 ===
Lendo: acesso-exemplo.log

Dec  7 08:02:03 servidor sshd[1012]: Failed password for root from 203.0.113.45 port 52100 ssh2
... (linhas com login falho)

Total de linhas lidas: 15
Logins falhos encontrados: 11
```

## O que aprendi (v1)

- Ler arquivos e texto em Python (`open`, `for`, `strip`)
- Procurar um trecho dentro da linha (`in`)
- Contar o que foi encontrado e mostrar um resumo no final

## Próximas versões

- **v2:** contagem de falhas por IP, ordenada do maior para o menor
- **v3:** alerta quando um IP passa de um limite de falhas (ex.: 5) e
  relatório salvo em arquivo `.txt` ou `.md`
- **v4:** código organizado, log de exemplo próprio, README com prints e
  explicação do que o relatório significa

## Regras do projeto

- Só uso logs de exemplo, gerados por mim. Nunca dados reais de terceiros.
- Um commit por sessão de sábado, com mensagem clara
  (ex.: `v1 - mostra logins falhos`).
- Se travar em algo, anoto o erro e a solução aqui — isso mostra método.
