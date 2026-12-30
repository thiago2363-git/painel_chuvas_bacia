<script>
    import { MESES, formatarNumero } from "./regras.js";

    let { bacia, anomalia, mes, atualizando } = $props();

    let nomeDoMes = $derived(
        MESES[Number(mes.slice(5)) - 1].nome.toLowerCase(),
    );

    /** @param {number} valor */
    function mostrarMm(valor) {
        return atualizando ? "…" : `${formatarNumero(valor)} mm`;
    }
</script>

<div class="titulo">
    <div>
        <h2>{bacia.reservatorio}</h2>
        <p>Bacia: {bacia.nome}</p>
    </div>
    {#if !atualizando && anomalia && !anomalia.completo}
        <p class="aviso">
            Mês incompleto: {anomalia.dias_com_dados} de {anomalia.dias_no_mes} dias
        </p>
    {/if}
</div>

{#if anomalia}
    <dl>
        <div>
            <dt>Chuva em {nomeDoMes} de {mes.slice(0, 4)}</dt>
            <dd>{mostrarMm(anomalia.total_mm)}</dd>
        </div>
        <div>
            <dt>Média histórica (1991 a 2020)</dt>
            <dd>{mostrarMm(anomalia.climatologia_mm)}</dd>
        </div>
        <div>
            <dt>Diferença</dt>
            <dd>
                {!atualizando && anomalia.anomalia_mm > 0 ? "+" : ""}{mostrarMm(
                    anomalia.anomalia_mm,
                )}
            </dd>
        </div>
    </dl>
{:else}
    <p class="sem-dados">Não foi possível carregar este reservatório no mês escolhido.</p>
{/if}

<style>
    .titulo {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 16px;
    }

    h2 {
        margin: 0;
        font-size: 1.4rem;
    }

    p {
        margin: 4px 0 0;
        color: var(--texto-suave);
    }

    .aviso {
        margin: 0;
        padding: 6px 12px;
        border: 1px solid var(--borda-aviso);
        border-radius: 8px;
        background: var(--aviso);
        color: var(--texto);
        font-weight: bold;
    }

    dl,
    .sem-dados {
        margin: 16px 0;
        padding-bottom: 16px;
        border-bottom: 1px solid var(--linha);
    }

    dl {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 16px;
    }

    dt {
        color: var(--texto-suave);
        font-size: 0.85rem;
    }

    dd {
        margin: 4px 0 0;
        font-size: 1.5rem;
        font-weight: bold;
    }

    @media (max-width: 600px) {
        .titulo {
            flex-wrap: wrap;
        }

        dl {
            grid-template-columns: 1fr;
            gap: 8px;
        }

        dl div {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
        }
    }
</style>