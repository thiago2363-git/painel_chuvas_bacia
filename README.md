# Painel de chuvas nas bacias
Projeto para comparar a chuva observada com o histórico da climatologia da bacia

## Como rodar

### Com Docker
Requisitos: Git, Docker.

1. Baixe o projeto e entre na pasta:
   ```powershell
   git clone https://github.com/thiago2363-git/painel_chuvas_bacia.git
   cd painel_chuvas_bacia
   ```
2. Com o Docker Desktop aberto, executar o comando:
   ```powershell
   docker compose up --build 
   ```
   A ingestão baixa os dados e para de rodar mostrando a mensagem "exited with code 0", e isso é normal e só depois a API liga.
   * É necessário aguardar alguns segundos antes de abrir o endereço.

* Endereço do navegador para visualizar e testar rotas:

http://127.0.0.1:8000/docs

Para desligar o docker apertar ctrl + c e usar o comando:
   ```powershell
   docker compose down
   ```
* Os dados baixados continuam salvos para a próxima vez.
* Com o Docker, os passos abaixo não são necessários.
  
### Sem Docker
Requisitos: Git, Python 3.11 ou versões mais recentes.

1. Baixe o projeto e entre na pasta:

   ```powershell
   git clone https://github.com/thiago2363-git/painel_chuvas_bacia.git
   cd painel_chuvas_bacia
   ```

2. Crie e ative um ambiente virtual:

   ```powershell
   python -m venv venv
   ```
   No Windows:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   No Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

3. Instale as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

### Importar os dados de chuva

Baixa os dados de chuva das bacias do site Open-Meteo e salva no banco `chuva.db`, dentro da pasta `backend/dados`.

```powershell
cd backend
python -m ingestao
```

A primeira execução baixa o histórico completo e pode levar alguns segundos.
Nas seguintes, baixa só os dias novos e atualiza os últimos 8 dias (os dias mais recentes são provisórios e podem ser corrigidos), conforme o site da Open-Meteo atualiza.
Os erros, sucessos e o período de cada bacia ficam registrados em `backend/dados/ingestao_log.log`.

### Rodar API

Liga um servidor local que responde, em JSON, as bacias, data e quantidade de chuva e a anomalia da bacia, mostrando para quem consulta a API.

A partir da pasta backend:

```powershell
uvicorn api:app --reload
```

* Endereço do navegador para visualizar e testar rotas:

http://127.0.0.1:8000/docs

* O terminal fica ocupado enquanto a API está ligada. Para encerrar, apertar Ctrl + C

### Testes

Os testes não precisam de internet.

A partir da pasta backend:
```powershell
python -m pytest
```

## Decisões

### Climatologia zero
- Quando a média histórica do mês for 0 mm (mês que nunca choveu durante 30 anos).
- A conta é feita, mas o percentual_mlt retorna None.
- Decidi retornar None porque não dá para dividir por 0, e retornar 0 seria errado, pois o usuário poderia interpretar "esse mês choveu 0% do normal". O percentual não deve ter valor quando não há como calcular.

### Mês incompleto
- Para o mês atual e meses em que estejam faltando dias no banco de dados.
- Devolve o cálculo normal mais a quantidade de dias (do mês) em que o banco recebeu os dados (`dias_com_dados`), quantos dias tem (ou terá) esse mês (`dias_no_mes`) e também devolve um bool se o mês está completo (`completo`).
- Decidi adicionar esses três dados para informar a quem chamou a situação do mês. Se no mês atual que ainda não fechou eu trato ele como um mês completo, os dados que vão aparecer serão enganosos até o mês fechar.

### Mês sem dados
- Quando é solicitado um mês sem nenhum dia salvo no banco de dados (antes de 1991 ou no futuro).
- Dispara um erro informando a API e a API responde com o erro 404.
- Decidi retornar uma mensagem de erro porque não há como calcular o restante dos dados sem o dado principal. Se retornasse 0, o cálculo seria basicamente os dados da climatologia, o que resultaria em 0% no percentual_mlt, indicando seca total para um mês. Retorna o erro 404 e não o 422 porque o pedido está certo, só não existe o dado.

### Bacia inexistente
- Quando é solicitada uma bacia que não está cadastrada na lista bacias em backend/bacias.py.
- Dispara um erro 404 informando para quem chamou junto com uma mensagem.
- A lista retornaria vazia e não o erro 404. Coloquei o erro para informar quem chamou que existe algo de errado.

### Data em formato errado
- Quando é solicitada uma informação e passada uma data com formato inválido.
- Dispara um erro 422 e uma mensagem informando quem chamou.
- O banco compara as datas como texto: se alguém digitasse 2026-10-1 a 2026-10-5 sem o zero, devolvia 22 dias errados sem aviso nenhum. O formato certo é AAAA-MM-DD quando é para chuva e AAAA-MM para anomalia. Também dispara para anomalia se alguém digitasse 2026-1, por exemplo, porque, sem a checagem, chegava no banco e voltava 404 "sem histórico", que enganava sobre o motivo.

### Período invertido
- Quando é solicitada uma informação e passada a data invertida (inicio: 2026-12-10 / fim: 2026-12-01).
- Dispara um erro 422 e uma mensagem informando quem chamou.
- Retorna um erro ao invés de corrigir automaticamente, pois estaria mascarando um bug no painel.

### Climatologia com anos incompletos (1991-2020)
- Quando algum dos 30 anos (1991-2020) tem o mês pedido com dias faltando.
- O ano com mês faltando fica de fora da média e a resposta informa quantos anos entraram na conta (anos_climatologia).
- Incluir esse ano com mês faltando na média puxaria a média para baixo, dando uma falsa informação, e se eu recusasse a requisição, eu estaria recusando 29 anos bons por causa de 1 ano.

### API sem a ingestão
- Quando a API é ligada antes de rodar a ingestão.
- Dispara um erro 503 e uma mensagem pedindo para rodar python -m ingestao.
- Dispara um erro ao invés de criar uma tabela vazia, porque criando uma tabela vazia mascara um erro e quem rodar vai pensar que o projeto não está puxando os dados certos.

### Dia vazio não apaga
- Quando a Open-Meteo devolve um dia sem valor.
- O banco mantém o valor que já tinha.
- Mantém o valor ao invés de substituir pelo novo valor, porque trocaria, por exemplo, 5 por None: um dia que tinha um valor medido viraria "sem dado", e o banco perderia uma informação boa por causa de uma falha ou de uma resposta incompleta da Open-Meteo.

### Ingestão no compose
- Quem ligasse o projeto pela primeira vez teria que executar ingestão à parte
- A ingestão roda primeiro, e a API liga quando ela termina.
- Se a ingestão não rodasse no Docker, a API daria erro 503 e o usuário teria que rodar a ingestão à parte. E mesmo assim não fica pesado rodar a ingestão toda vez, porque a partir da segunda execução ela vai baixar somente os últimos 8 dias. A ingestão roda antes da API porque, se as duas ligassem ao mesmo tempo, quem abrisse nos primeiros segundos veria erro, com os dados ainda baixando.

### Dados fora do container
- Quando o docker compose down apaga o container.
- Os dados do banco e do log são armazenados em `backend/dados`, que fica em um volume do Docker, e não são apagados quando o container é apagado.
- Os dados se mantêm porque o container pode ser apagado a qualquer momento, e fazendo isso evita ter que baixar os dados de 36 anos a cada novo container.

### CORS
- O painel vai rodar em localhost:5173 e a API em localhost:8000.
- Adicionei na API uma autorização para o endereço do painel e só para GET.
- Para o navegador, porta diferente é outro site, ele não deixa ler dados de outro site sem autorização, então adicionei uma autorização para que o painel consiga ler os dados da API.

### Horário do Brasil na Ingestão
- Quando a ingestão roda no Docker depois das 21h, porque o relógio do container está 3 horas à frente do Brasil e lá já é o dia seguinte.
- Adicionei no compose a configuração TZ: America/Sao_Paulo, que coloca o container de ingestão no horário do Brasil.
- Sem isso, o "ontem" do container seria o nosso hoje, e ela baixaria um dia que ainda não terminou.
  
## Possíveis Melhorias
- Para o mês atual (ou incompleto), calcular a média referente ao total de dias com dados no banco com a climatologia do mesmo prazo de dias do mês atual (ex.: 1 a 7 de dezembro de 2026 contra a média de 1 a 7 de dezembro de 1991 a 2020).
