<script>
    import { buscar } from "./api.js";
    import { escolherCor } from "./regras.js";
  
    let { bacia, mes } = $props();
  
    /** @param {number} numero */
    function formatar(numero) {
      return numero.toLocaleString("pt-BR", { minimumFractionDigits: 1 });
    }
  </script>
  
  {#await buscar(`/bacias/${bacia.id}/anomalia?mes=${mes}`)}
    <article class="cinza">
      <h2>{bacia.nome}</h2>
      <p>Carregando...</p>
    </article>
  {:then dados}
    <article class={escolherCor(dados.percentual_mlt)}>
      <h2>{bacia.nome}</h2>
      <p>Reservatório: {bacia.reservatorio}</p>
  
      {#if dados.percentual_mlt === null}
        <p class="percentual">Sem média histórica para comparar</p>
      {:else}
        <p class="percentual">{formatar(dados.percentual_mlt)}%</p>
        <p>da média do mês</p>
      {/if}
  
      <p>Choveu: {formatar(dados.total_mm)} mm</p>
      <p>Média: {formatar(dados.climatologia_mm)} mm</p>
  
      {#if !dados.completo}
        <p>Mês incompleto: {dados.dias_com_dados} de {dados.dias_no_mes} dias</p>
      {/if}
    </article>
  {:catch erro}
    <article class="cinza">
      <h2>{bacia.nome}</h2>
      <p>Não foi possível carregar: {erro.message}</p>
    </article>
  {/await}
  
  <style>
    article {
      background: white;
      border-top: 8px solid var(--cor);
      border-radius: 8px;
      padding: 16px;
      box-shadow: 0 1px 4px rgb(0 0 0 / 20%);
    }
  
    h2 {
      margin: 0 0 8px;
      font-size: 1.2rem;
    }
  
    p {
      margin: 4px 0;
    }
  
    .percentual {
      margin-top: 12px;
      font-size: 1.8rem;
      font-weight: bold;
      color: var(--cor);
    }
  
    .azul {
      --cor: #1565c0;
    }
  
    .laranja {
      --cor: #c75b00;
    }
  
    .vermelho {
      --cor: #c62828;
    }
  
    .cinza {
      --cor: #616161;
    }
  </style>
  