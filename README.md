# ChiefGo - Interpretador Gastronomico Incremental 👩‍🍳

Repositorio desenvolvido para a disciplina de Algoritmos e Estruturas de Dados (AED). O **ChiefGo** e uma mini linguagem tematica inspirada em gastronomia, com analisador lexico, base sintatica e interpretador funcional.

## Organizacao do Projeto 🗂️

- **`Parte_1/`**
  - `documentacao.md`: especificacao inicial da linguagem ChiefGo.
  - `tokens.txt`: tabela de tokens (palavras-chave, identificadores e numeros com unidades).
- **`Parte_2/`**
  - `gramatica_glc.txt`: gramatica livre de contexto da linguagem.
  - `exemplos_codigo/`: exemplos de entrada para casos de sucesso e erro.
- **`Parte_3/`**
  - `chiefgo.py`: interpretador completo (analise lexica + sintatica + semantica basica).
  - `receita.go`: exemplo de programa ChiefGo para execucao.

## Sintaxe Basica da Linguagem ⚙️

Comandos principais:

- `ingrediente <id>`: declara um ingrediente (valor inicial `0`).
- `<id> receber <numero>[<unidade>]`: atribui valor ao ingrediente. A unidade e opcional; sem unidade o valor e tratado como adimensional.
- `misturar <destino> <origem1> <origem2>`: soma dois ingredientes em um destino.
- `servir <id>`: exibe o valor final do ingrediente.

Unidades aceitas: `g`, `kg`, `ml`, `L` (com conversao interna para base). `kg` e `L` sao convertidos para `g` e `ml` respectivamente (fator 1000).

> **Regra de identificadores:** IDs devem comecar com uma letra (`a-z`, `A-Z`) e podem conter letras, digitos e `_`.

## Como Executar (Parte_3) 

No terminal, a partir da raiz do projeto:

```bash
python Parte_3/chiefgo.py Parte_3/receita.go
```

Saida esperada para o exemplo:

```text
🥣 ChiefGo - Misturado! ganache = 300g
🍽️ ChiefGo - Prato pronto! ganache = 300g
```

## Observacoes 👀

- Linhas vazias e comentarios iniciados com `#` sao ignorados pelo analisador lexico.
- O interpretador informa erros lexicos, sintaticos e semanticos (ex.: uso de ingrediente nao declarado).
- Ha um aviso semantico quando ocorre mistura entre unidades diferentes.
- Ha um aviso semantico quando um ingrediente e declarado mais de uma vez (redeclaracao nao sobrescreve o valor existente).
- Em caso de erro lexico, sintatico ou semantico fatal, o programa termina com codigo de saida `1`.
