# Painel de chuvas nas bacias
Projeto para comparar a chuva observada com o histórico da climatologia da bacia

## Como rodar

### Instalação
Requisitos: Git, Python 3.11 ou versões mais recentes.

1. Baixe o projeto e entre na pasta:

   ```powershell
   git clone https://github.com/thiago2363-git/painel_chuvas_bacia.git
   cd painel_chuvas_bacia
   ```

2. Crie e ative um ambiente virtual:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Instale as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

### Importar os dados de chuva

Baixa os dados de chuva das bacias do site Open-Meteo e salva no banco `chuva.db`, dentro da pasta `backend`.

```powershell
cd backend
python -m ingestao
```

A primeira execução baixa o histórico completo e pode levar alguns segundos.
Nas seguintes, baixa só os dias novos e atualiza os últimos 8 dias (os dias mais recentes são provisórios e podem ser corrigidos), conforme o site da Open-Meteo atualiza.
Os erros, sucessos e o período de cada bacia ficam registrados em `backend/ingestao_log.log`.

### Testes

Os testes não precisam de internet.

A partir da pasta backend:
```powershell
python -m pytest
```

## Decisões

### Climatologia zero
- Quando a média histórica do mês for 0mm (mês que nunca choveu durante 30 anos).
- A conta é feita, mas o percentual_mlt retorna None.
- Decidi retornar None porque não dá para dividir por 0, e retornar 0 seria errado pois o usuário poderia interpretar "esse mês choveu 0% do normal", o percentual não deve ter valor quando não há como calcular.

### Mês sem dados
- Quando é solicitado um mês sem nenhum dia salvo no banco de dados (antes de 1991 ou no futuro).
- Dispara um erro informando para quem chamou a função.
- Decidi retornar uma mensagem de erro porque não há como calcular o restante dos dados sem o dado principal. Se retornasse 0 o calculo seria basicamente os dados da climatologia, o que resultaria em 0% no percentual_mlt indicando seca total para um mês.

### Mês incompleto
- Para o mês atual e meses em que estejam faltando dias no banco de dados.
- Devolve o cálculo normal mais a quantidade de dias (do mês) em que o banco recebeu os dados (`dias_com_dados`), quantos dias tem (ou terão) esse mês (`dias_no_mes`) e também devolve um bool se o mês está completo (`completo`).
- Decidi adicionar esses três dados para informar a quem chamou a situação do mês. Se no mês atual que ainda não fechou eu trato ele como um mês completo os dados que vão aparecer serão enganosos até o mês fechar.

## Possíveis Melhorias
- Para o mês atual (ou incompleto), calcular a média referente ao total de dias com dados no banco com a climatologia do mesmo prazo de dias do mês atual (ex.: 1 a 7 de dezembro de 2026 contra a média de 1 a 7 de dezembro de 1991 a 2020).

