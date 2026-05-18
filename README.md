# 🍳 ChiefGo — Interpretador Gastronômico Incremental

Repositório desenvolvido para a disciplina de Algoritmos e Estruturas de Dados (AED). O **ChiefGo** é um mini-interpretador temático focado na modelagem culinária.

## 🧭 Organização do Projeto
* **`Parte1_Definicao_e_Lexico/`**: Contém a especificação inicial e dicionário de Tokens mapeados por expressões regulares.
* **`Parte2_Sintatico_e_Gramatica/`**: Contem as regras sintáticas em formato BNF/GLC e códigos de exemplo que validam fluxos corretos e de erro.
* **`Parte3_Compilador_Completo/`**: Contém o interpretador funcional construído em Python (`chiefgo.py`) capaz de carregar e processar arquivos `.go`.

## 🚀 Como Executar (Parte 3)
Acesse a pasta correspondente e execute o compilador apontando para um arquivo de receita:
```bash
cd Parte3_Compilador_Completo
python chiefgo.py receita.go