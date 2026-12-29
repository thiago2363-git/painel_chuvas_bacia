<script>
    import { buscar } from "./api.js";
    import { MESES, escolherCor } from "./regras.js";

    let { bacia, mes } = $props();

    let nomeDoMes = $derived(
        MESES[Number(mes.slice(5)) - 1].nome.toLowerCase(),
    );

    /** @param {number} numero */
    function formatar(numero) {
        return numero.toLocaleString("pt-BR", { minimumFractionDigits: 1 });
    }
</script>

{#await buscar(`/bacias/${bacia.id}/anomalia?mes=${mes}`)}
    <article class="cinza">
        <h2>Reservatório: {bacia.reservatorio}</h2>
        <p>Carregando...</p>
    </article>
{:then dados}
    <article class={escolherCor(dados.percentual_mlt)}>
        <h2>Reservatório: {bacia.reservatorio}</h2>
        <p>Bacia: {bacia.nome}</p>

        {#if dados.percentual_mlt === null}
            <p class="percentual">Sem média histórica para comparar</p>
        {:else}
            <p class="percentual">{formatar(dados.percentual_mlt)}%</p>
            <p>da média histórica de {nomeDoMes}</p>
        {/if}

        <div class="dados">
            <p>
                <span>Chuva em {nomeDoMes} de {mes.slice(0, 4)}</span>
                <strong>{formatar(dados.total_mm)} mm</strong>
            </p>
            <p>
                <span>Média histórica (1991 a 2020)</span>
                <strong>{formatar(dados.climatologia_mm)} mm</strong>
            </p>
            <p>
                <span>Diferença</span>
                <strong>
                    {dados.anomalia_mm > 0 ? "+" : ""}{formatar(
                        dados.anomalia_mm,
                    )} mm
                </strong>
            </p>
        </div>

        {#if !dados.completo}
            <p class="aviso">
                Mês incompleto: {dados.dias_com_dados} de {dados.dias_no_mes} dias
            </p>
        {/if}
    </article>
{:catch erro}
    <article class="cinza">
        <h2>Reservatório: {bacia.reservatorio}</h2>
        <p>Não foi possível carregar: {erro.message}</p>
    </article>
{/await}

<style>
    article {
        background: white;
        border-top: 8px solid var(--cor);
        border-radius: 8px;
        padding: 24px;
        box-shadow: 0 1px 4px rgb(0 0 0 / 20%);
    }

    h2 {
        margin: 0 0 8px;
        font-size: 1.3rem;
    }

    p {
        margin: 4px 0;
    }

    .percentual {
        margin-top: 12px;
        font-size: 2.2rem;
        font-weight: bold;
        color: var(--cor);
    }

    .dados {
        margin-top: 16px;
    }

    .dados p {
        display: flex;
        justify-content: space-between;
        gap: 12px;
        margin: 0;
        padding: 8px 0;
        border-top: 1px solid #e3e7ee;
        font-size: 0.95rem;
    }

    strong {
        white-space: nowrap;
    }

    .aviso {
        margin-top: 8px;
        font-size: 0.9rem;
        font-style: italic;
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
