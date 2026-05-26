import sys
import re

class Token:
    def __init__(self, type, value, line):
        self.type  = type
        self.value = value
        self.line  = line
    def __repr__(self):
        return f"Token({self.type}, \"{self.value}\")"

UNIDADES = {"g": 1, "ml": 1, "kg": 1000, "L": 1000}
PADRAO_NUM = re.compile(r'^(\d+(?:\.\d+)?)(g|kg|ml|L)?$')

def analisador_lexico(codigo_fonte):
    tokens = []
    linhas = codigo_fonte.split('\n')
    for num_linha, linha in enumerate(linhas, start=1):
        linha_limpa = linha.strip()
        if not linha_limpa or linha_limpa.startswith("#"):
            continue
        palavras = linha_limpa.split()
        for palavra in palavras:
            if palavra == "ingrediente":
                tokens.append(Token("INGREDIENTE", "ingrediente", num_linha))
            elif palavra == "receber":
                tokens.append(Token("RECEBER", "receber", num_linha))
            elif palavra == "servir":
                tokens.append(Token("SERVIR", "servir", num_linha))
            elif palavra == "misturar":
                tokens.append(Token("MISTURAR", "misturar", num_linha))
            elif PADRAO_NUM.match(palavra):
                m = PADRAO_NUM.match(palavra)
                valor_num  = float(m.group(1))
                unidade    = m.group(2) or "u"
                fator      = UNIDADES.get(unidade, 1)
                valor_base = valor_num * fator
                tokens.append(Token("NUM", (valor_base, unidade), num_linha))
            elif re.match(r'^[a-zA-Z][a-zA-Z0-9_]*$', palavra):
                tokens.append(Token("ID", palavra, num_linha))
            else:
                print(f"⚠️ [ChiefGo Erro Léxico] Linha {num_linha}: símbolo '{palavra}' inválido.")
                return None
        tokens.append(Token("NOVA_LINHA", "\\n", num_linha))
    return tokens

class InterpretadorChiefGo:
    def __init__(self, tokens):
        self.tokens       = tokens
        self.pos          = 0
        self.ingredientes = {}

    def pegar_token_atual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consumir(self, tipo_esperado):
        token = self.pegar_token_atual()
        if token and token.type == tipo_esperado:
            self.pos += 1
            return token
        errado = token.value if token else "FIM DO ARQUIVO"
        linha  = token.line  if token else "final"
        raise SyntaxError(f"⚠️ [ChiefGo Erro Sintático] Linha {linha}: esperado '{tipo_esperado}', mas encontrado '{errado}'")

    def checar_declarado(self, nome, linha):
        if nome not in self.ingredientes:
            raise NameError(f"⚠️ [ChiefGo Erro Semântico] Linha {linha}: Ingrediente '{nome}' não foi declarado.")

    def formatar_saida(self, nome):
        valor, unidade = self.ingredientes[nome]
        if unidade == "u":
            return f"{int(valor) if valor.is_integer() else valor}"
        fator = UNIDADES[unidade]
        v_original = valor / fator
        v_original = int(v_original) if v_original.is_integer() else v_original
        return f"{v_original}{unidade}"

    def executar(self):
        try:
            while self.pos < len(self.tokens):
                token = self.pegar_token_atual()
                if token.type == "NOVA_LINHA":
                    self.pos += 1
                    continue

                if token.type == "INGREDIENTE":
                    self.consumir("INGREDIENTE")
                    id_tok = self.consumir("ID")
                    if id_tok.value not in self.ingredientes:
                        self.ingredientes[id_tok.value] = (0.0, "u")
                    else:
                        print(f"⚠️ [ChiefGo Aviso Semântico] Linha {id_tok.line}: Ingrediente '{id_tok.value}' já foi declarado.")
                    self.consumir("NOVA_LINHA")

                elif token.type == "ID":
                    id_tok = self.consumir("ID")
                    self.checar_declarado(id_tok.value, id_tok.line)
                    self.consumir("RECEBER")
                    num_tok = self.consumir("NUM")
                    valor_base, unidade = num_tok.value
                    self.ingredientes[id_tok.value] = (valor_base, unidade)
                    self.consumir("NOVA_LINHA")

                elif token.type == "SERVIR":
                    self.consumir("SERVIR")
                    id_tok = self.consumir("ID")
                    self.checar_declarado(id_tok.value, id_tok.line)
                    print(f"🍽️ ChiefGo - Prato pronto! {id_tok.value} = {self.formatar_saida(id_tok.value)}")
                    self.consumir("NOVA_LINHA")

                elif token.type == "MISTURAR":
                    self.consumir("MISTURAR")
                    dest_tok = self.consumir("ID")
                    srcA_tok = self.consumir("ID")
                    srcB_tok = self.consumir("ID")

                    self.checar_declarado(dest_tok.value, dest_tok.line)
                    self.checar_declarado(srcA_tok.value, srcA_tok.line)
                    self.checar_declarado(srcB_tok.value, srcB_tok.line)

                    valA, uA = self.ingredientes[srcA_tok.value]
                    valB, uB = self.ingredientes[srcB_tok.value]

                    if uA != uB and uA != "u" and uB != "u":
                        print(f"⚠️ [ChiefGo Aviso Semântico] Linha {srcB_tok.line}: Unidades diferentes ({uA} + {uB}).")

                    # DEFINE A UNIDADE DO RESULTADO DA MISTURA
                    unidade_final = uA if uA != "u" else uB
                    
                    # LINHA CORRIGIDA: Salva a soma das quantidades na memória do interpretador
                    self.ingredientes[dest_tok.value] = (valA + valB, unidade_final)
                    
                    print(f"🥣 ChiefGo - Misturado! {dest_tok.value} = {self.formatar_saida(dest_tok.value)}")
                    self.consumir("NOVA_LINHA")
                else:
                    raise SyntaxError(f"⚠️ [ChiefGo Erro Sintático] Linha {token.line}: Comando inválido '{token.value}'")
        except (SyntaxError, NameError) as erro:
            print(erro)
            sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], 'r', encoding='utf-8') as f:
                tokens = analisador_lexico(f.read())
            if tokens:
                InterpretadorChiefGo(tokens).executar()
        except FileNotFoundError:
            print(f"Erro: Arquivo '{sys.argv[1]}' não encontrado.")
    else:
        print("Uso: python chiefgo.py <arquivo>.chief")