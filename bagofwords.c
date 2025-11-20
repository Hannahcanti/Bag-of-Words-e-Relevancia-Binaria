#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>
#include <unistd.h>
#include <sys/stat.h>

#ifdef _WIN32
#include <direct.h>
#define mkdir(path, mode) _mkdir(path)
#define access _access
#define F_OK 0
#endif

#define MAX_PALAVRAS 20000
#define MAX_DOCS 5000
#define TAM_MAX_PALAVRA 50
#define TAM_MAX_LINHA 1024

char vocabulario[MAX_PALAVRAS][TAM_MAX_PALAVRA];
int vocab_tamanho = 0;
int contagens[MAX_DOCS][MAX_PALAVRAS];

void limpar_palavra(char *palavra) {
    int i, j = 0;
    for (i = 0; palavra[i] != '\0'; i++) {
        if (isalpha(palavra[i]) || palavra[i] == '-')
            palavra[j++] = tolower(palavra[i]);
    }
    palavra[j] = '\0';
}

int encontrar_palavra(const char *palavra) {
    for (int i = 0; i < vocab_tamanho; i++) {
        if (strcmp(vocabulario[i], palavra) == 0)
            return i;
    }
    return -1;
}

int adicionar_palavra(const char *palavra) {
    if (vocab_tamanho >= MAX_PALAVRAS)
        return -1;
    strcpy(vocabulario[vocab_tamanho], palavra);
    vocab_tamanho++;
    return vocab_tamanho - 1;
}

void processar_arquivo(const char *nome_arquivo, int doc_index) {
    FILE *fp = fopen(nome_arquivo, "r");
    if (!fp) {
        printf(" Erro ao abrir %s\n", nome_arquivo);
        return;
    }

    char palavra[TAM_MAX_PALAVRA];
    while (fscanf(fp, "%49s", palavra) == 1) {
        limpar_palavra(palavra);
        if (strlen(palavra) == 0) continue;

        int idx = encontrar_palavra(palavra);
        if (idx == -1)
            idx = adicionar_palavra(palavra);

        contagens[doc_index][idx]++;
    }

    fclose(fp);
    printf(" Processado: %s\n", nome_arquivo);
}

void gerar_csv(char *nomes_docs[], int n_docs) {
    mkdir("saida", 0777);
    FILE *out = fopen("saida/saida.csv", "w");
    if (!out) {
        printf(" Erro ao criar saida/saida.csv\n");
        return;
    }

    fprintf(out, "documento");
    for (int i = 0; i < vocab_tamanho; i++)
        fprintf(out, ",%s", vocabulario[i]);
    fprintf(out, "\n");

    for (int d = 0; d < n_docs; d++) {
        fprintf(out, "%s", nomes_docs[d]);
        for (int w = 0; w < vocab_tamanho; w++)
            fprintf(out, ",%d", contagens[d][w]);
        fprintf(out, "\n");
    }

    fclose(out);
    printf("\n Arquivo 'saida/saida.csv' gerado com sucesso!\n");
}

int main(int argc, char *argv[]) {
    if (argc < 2) {
        printf("Uso:\n");
        printf("  %s arquivo1.txt arquivo2.txt ...\n", argv[0]);
        printf("  %s --from-file lista_500.txt\n", argv[0]);
        return 1;
    }

    char *nomes_docs[MAX_DOCS];
    int n_docs = 0;

    //  NOVO: modo leitura a partir de arquivo
    if (strcmp(argv[1], "--from-file") == 0) {
        if (argc < 3) {
            printf(" Uso incorreto: requer o nome do arquivo.\n");
            return 1;
        }

        FILE *lista = fopen(argv[2], "r");
        if (!lista) {
            printf(" Erro ao abrir lista: %s\n", argv[2]);
            return 1;
        }

        char linha[TAM_MAX_LINHA];
        while (fgets(linha, sizeof(linha), lista)) {
            linha[strcspn(linha, "\r\n")] = 0;
            if (strlen(linha) == 0) continue;
            nomes_docs[n_docs] = strdup(linha);
            n_docs++;
            if (n_docs >= MAX_DOCS) break;
        }
        fclose(lista);
        printf(" %d arquivos lidos da lista.\n", n_docs);
    } else {
        for (int i = 1; i < argc; i++) {
            nomes_docs[n_docs++] = argv[i];
        }
    }

    for (int i = 0; i < n_docs; i++) {
        processar_arquivo(nomes_docs[i], i);
    }

    gerar_csv(nomes_docs, n_docs);
    printf("\nProcessamento concluído.\n");
    return 0;
}
