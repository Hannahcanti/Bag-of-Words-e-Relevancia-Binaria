#  Bag of Words e Relevância Binária
Este repositório reúne os códigos e arquivos utilizados para construir um pipeline de classificação multi-rótulo de fatores contribuintes de acidentes aéreos a partir de Relatórios Aeronáuticos do CENIPA.  
O fluxo geral do projeto é:

1. Ler relatórios em TXT
2. Gerar uma matriz Bag-of-Words (documento × palavras)
3. Preparar um dataset em formato CSV com `X_features` e `y_labels`
4. Treinar e avaliar modelos de classificação usando **Relevância Binária**

---

##  Estrutura do projeto
Alguns arquivos importantes:

- `adaptado.py` – script de processamento/extração/adaptação dos textos
- bagofwords.c - implementação do bag of words
- `implementacao03.py` – implementação principal dos modelos de classificação
- `prepara_dataset.py` – preparação do dataset (features e rótulos)
- `X_features.csv` – matriz de atributos (características dos textos)
- `y_labels.csv` – rótulos (categorias/fatores para cada texto)
- `fator_contribuinte.csv` – mapeamento/apoio para os fatores
- `saida.csv` – exemplos de saídas/execuções


##  Objetivo do projeto
Explorar o uso de:

Bag of Words para representar textos aeronáuticos como vetores numéricos
Relevância Binária para problemas de classificação multi-rótulo
Estudar métricas como precisão, revocação, F1 por rótulo e global

Este repositório faz parte de um estudo acadêmico sobre classificação de fatores contribuintes em ocorrências aeronáuticas e foi desenvolvido para a disciplina de Mineração de Dados e Machine Learning na UNESP. 

##  Autoras

Hannah Caroline Cavalcanti Santos Andrade
Graduanda em Ciência da Computação – UNESP

Elisa Yamashita
Graduanda em Ciência da Computação – UNESP
