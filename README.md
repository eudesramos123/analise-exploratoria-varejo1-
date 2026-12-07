# Análise exploratória de dados — varejo on-line

## Integrantes
- EUDES RAMOS DOS SANTOS
- RICARDO HENRIQUE DOS SANTOS RIBEIRO

## Tema e objetivo
Analisar o comportamento de vendas de uma loja de varejo on-line, investigando a variação da receita, os produtos com maior volume de unidades vendidas e a diferença no valor dos pedidos conforme o dia da semana.

## Base de dados
Foi utilizada a base **Online Retail**, disponibilizada pelo UCI Machine Learning Repository. Ela reúne transações de uma empresa britânica de varejo on-line entre dezembro de 2010 e dezembro de 2011, com **541.909 registros e 8 variáveis**.

O arquivo original `dados/Online Retail.xlsx` acompanha este repositório e foi preservado sem alterações. As operações de limpeza são realizadas em cópias em memória. Referência: Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. DOI: 10.24432/C5BW33. Licença: CC BY 4.0.

## Perguntas investigadas
1. Como a receita registrada varia ao longo dos meses e dos dias da semana?
2. Quais produtos apresentam maior volume de unidades vendidas?
3. O valor médio por pedido difere entre pedidos realizados em dias úteis e fins de semana?

## Preparação dos dados
O notebook verifica dimensões, tipos, valores ausentes e duplicidades. Foram removidas duplicidades exatas, notas de cancelamento (InvoiceNo iniciado por “C”), os pedidos **581483 e 541431** (excluídos adicionalmente conforme a orientação recebida para esta análise), linhas com quantidade ou preço não positivos e registros sem campos essenciais. Registros sem `CustomerID` foram mantidos, pois essa variável não é necessária às perguntas.

A base de vendas final contém **524.876 linhas**. A receita por item é calculada como `Quantity × UnitPrice`, em libras esterlinas (GBP). O valor do pedido corresponde à soma das receitas dos itens de uma mesma nota fiscal.

## Principais resultados
- Registros originais: **541.909**.
- Duplicidades exatas identificadas: **5.268**.
- Linhas válidas para análise após os filtros: **524.876**.
- Pedidos analisados: **19.958**.
- Receita bruta analisada: **£ 10.396.457,60**.
- Mês com maior receita: **novembro de 2011** (£ 1.503.866,78).
- Dia com maior receita acumulada: **quinta-feira** (£ 2.199.292,57).
- Produto com maior quantidade após os filtros: **WORLD WAR 2 GLIDERS ASSTD DESIGNS** (54.951 unidades).
- Valor médio por pedido: **£ 540,14** em dias úteis e **£ 366,06** aos domingos.
- Mediana por pedido: **£ 305,51** em dias úteis e **£ 262,78** aos domingos.

## Testes de hipótese
A unidade de análise é o pedido, não cada linha de produto. Foram comparados 17.754 pedidos em dias úteis e 2.204 pedidos em fins de semana. Não há pedidos aos sábados após os filtros; portanto, o grupo de fim de semana corresponde somente a domingos.

- **H0:** a média do valor por pedido é igual nos dias úteis e nos fins de semana.
- **H1:** os grupos diferem.
- **Nível de significância:** 5% (α = 0,05).

Foram aplicados dois testes complementares:
- **Teste t de Welch:** t = **11,6803**; p = **3,52706 × 10⁻³¹**.
- **Teste U de Mann–Whitney:** U = **21.084.167**; p = **2,59696 × 10⁻⁹**.

Como ambos os valores-p são menores que 0,05, rejeita-se H0. Em termos simples, se não houvesse diferença entre os grupos, seria muito improvável obter resultados tão extremos quanto os observados. O valor-p não é a probabilidade de H0 ser verdadeira e não mede a importância prática da diferença. Os testes indicam evidência de diferença, mas não demonstram causalidade.

## Como reproduzir
1. Instale as dependências: `pip install -r requirements.txt`.
2. Abra o repositório como diretório de trabalho no Jupyter.
3. Abra `notebooks/analise_exploratoria.ipynb`.
4. Selecione **Reiniciar e executar tudo**. O notebook lê a base pelo caminho relativo `dados/Online Retail.xlsx`.

A base já está incluída em `dados/Online Retail.xlsx`; não é necessário executar o script de download. O arquivo `baixar_base.py` permanece como alternativa caso a base seja removida localmente.

## Limitações
A base é histórica (2010–2011), refere-se a uma única loja britânica e não representa necessariamente o varejo atual ou outros mercados. A receita é bruta, não lucro. Dezembro de 2010 e dezembro de 2011 são períodos parciais. Não há pedidos aos sábados após os filtros, o que limita a interpretação da comparação de fim de semana. Os testes identificam evidência estatística de diferença, mas não explicam sua causa.

## Reflexão e divisão do trabalho
O Python permitiu processar mais de meio milhão de registros, verificar a qualidade da base, realizar filtros reproduzíveis, criar variáveis, calcular indicadores e construir gráficos. A combinação dos testes de Welch e Mann–Whitney permitiu examinar a diferença entre os grupos por métodos complementares. A análise também mostrou a importância de documentar exclusões e limitações para evitar interpretações equivocadas.

**O projeto foi desenvolvido em conjunto por Eudes Ramos dos Santos e Ricardo Henrique dos Santos Ribeiro.** As etapas de definição das perguntas, preparação dos dados, programação, análise estatística, interpretação dos resultados e elaboração da documentação foram realizadas colaborativamente, sem uma divisão individual rígida de tarefas.

## Organização
- `dados/`: base original da UCI e instruções.
- `notebooks/`: notebook executado, com código, tabelas, gráficos e conclusões.
- `README.md`: descrição do projeto, metodologia e resultados.
