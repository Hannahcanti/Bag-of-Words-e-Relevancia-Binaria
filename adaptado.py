import os
import re

# Pasta de entrada
entrada_dir = "/home/elisa/bagOfWords"
# Pasta de saída
saida_dir = "/home/elisa/bagOfWords/bagOfWords_revisto"

# Cria a pasta de saída, se não existir
os.makedirs(saida_dir, exist_ok=True)

# Lista de preposições e artigos comuns em português
palavras_remover = [
    # Artigos definidos e indefinidos
    "o", "a", "os", "as", "um", "uma", "uns", "umas",
    # Preposições
    "a", "ante", "apos", "ate", "com", "contra", "de", "desde",
    "em", "entre", "para", "perante", "por", "sem", "sob", "sobre",
    "tras", "durante", "mediante", "conforme", "segundo", "na", "e", "da", "do",
    "no", "que", "pelo", "pela", "comentario", "comentarios", "analise", "analises",
    "pesquisa", "pesquisas", "aquele", "aqueles", "aquela", "aquelas", "este", "esse",
    "esta", "essa", "estes", "esses", "essas", "estas", "nas", "nos", "das", "dos",
    "quando", "como", "sendo", "ele", "ela", "eles", "elas", "era", "eram", "onde",
    "nao", "bom", "se", "tais", "tal", "ser", "estar", "ter", "haver", "fazer", "ir", "vir", "poder",
    "dever", "conseguir", "permitir", "ocorrer", "realizar",
    "efetuar", "possuir", "apresentar", "encontrar", "utilizar",
    "mostrar", "revelar", "indicar", "tratar", "constatar", "ocorrencia", "investigacao",
    "tripulacao", "cenario", "relacao", "dado", "aspecto", 
    "forma", "modo", "momento", "fato", "situacao", "caso",
    "possivel", "respectivo", "respectiva", "referido",
    "respectivos", "respectivo", "mesmo", "propria", 
    "conforme", "acordo", "citado", "mesma", "mencionado", "mesmos", "mesmas", "mencionada",
    "mencionados", "mencionadas", "referida", "referidos", "referidas", "foram", "foi", 
    "feito", "feita", "ter", "local", "poderia", "possuia", "estava", "total", "hora", "horas",
    "bem", "contudo", "utilizada", "utilizado", "utilizacao", "menor", "menores", "maior", "maiores",
    "estavam", "sugere", "possivel", "verificar", "foi", "pois", "momento", "numero", "realizou", 
    "realizar", "realizaram", "realizavam", "apresentado", "apresentadas", "apresentou",        "apresentados", "apresentada",    "qual", "realizou", "realiza", "realizaram", "realizava", "ainda", "decorreu", "ofereceram", "seja", "porque", "necessita", "necessario", "necessaria", "mais", "havia",
    "houve", "houveram", "assim", "cada", "data", "deixar", "fase", "numa", "vide", "feitos", "feitas", "deixar", "porque", "muito",
    "dois", "tres", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "acao", "fosse", "caso", "casos", "nesse", "nesses",
    "nessa", "nessas", "acao", "parte", "pode", "epoca", "qualquer", "cometeu", "duas", "bastante", "pouco", "pouca", "portanto",
    "logo", "entao", "entretanto", "todavia", "entanto", "conseguinte", "consequencia", "antes", "depois", "porventura", "quais",
    "menos", "seria", "tornou", "apesar"
    
]

# Cria padrão regex que remove apenas palavras isoladas
padrao_palavras = r'\b(?:' + '|'.join(palavras_remover) + r')\b'

def limpar_texto(texto):
    # Garante que sempre haja espaço entre letras e números
    texto = re.sub(r'(?<=[a-z])(?=\d)', ' ', texto)
    texto = re.sub(r'(?<=\d)(?=[a-z])', ' ', texto)

    # Remove datas comuns
    texto = re.sub(r'\b\d{1,2}\s*[a-z]{3,9}\s*\d{2,4}\b', ' ', texto)
    texto = re.sub(r'\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b', ' ', texto)
    texto = re.sub(r'\b\d{4}[-/]\d{1,2}[-/]\d{1,2}\b', ' ', texto)

    # Remove números isolados (mas mantém dentro de palavras)
    texto = re.sub(r'\b\d+\b', ' ', texto)

    # Remove preposições e artigos isolados
    texto = re.sub(padrao_palavras, ' ', texto)

    # Remove palavras com menos de 4 letras
    texto = re.sub(r'\b\w{1,3}\b', ' ', texto)

    # Substitui múltiplos espaços por um só
    texto = re.sub(r'\s+', ' ', texto).strip()

    return texto

# Percorre todos os arquivos da pasta de entrada
for nome_arquivo in os.listdir(entrada_dir):
    if nome_arquivo.endswith(".txt"):
        caminho_entrada = os.path.join(entrada_dir, nome_arquivo)
        caminho_saida = os.path.join(saida_dir, nome_arquivo)

        with open(caminho_entrada, "r", encoding="utf-8") as f:
            texto = f.read()

        texto_limpo = limpar_texto(texto)

        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write(texto_limpo)

        print(f"Arquivo limpo salvo em: {caminho_saida}")

print("Limpeza concluída com sucesso!")

