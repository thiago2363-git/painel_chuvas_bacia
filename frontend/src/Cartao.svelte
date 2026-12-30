<script>
    import { descreverSituacao, escolherCor, formatarNumero } from "./regras.js";

    let { bacia, percentual, escolhido, aoClicar, atualizando } = $props();
</script>

<button
    class={[escolherCor(percentual), escolhido && "escolhido"]}
    onclick={aoClicar}
    aria-pressed={escolhido}
>
    <span class="nome">{bacia.reservatorio}</span>
    <span class="percentual">
        {percentual === null ? "–" : `${formatarNumero(percentual)}%`}
    </span>
    <span class="bacia">{bacia.nome}</span>
    <span class="situacao">
        {atualizando ? "Carregando…" : descreverSituacao(percentual)}
    </span>
</button>

<style>
    button {
        display: grid;
        grid-template-columns: 1fr auto;
        align-content: center;
        align-items: baseline;
        gap: 4px 8px;
        padding: 12px 16px;
        border: 1px solid var(--linha);
        border-radius: 10px;
        background: var(--cartao);
        color: var(--texto);
        font: inherit;
        text-align: left;
        cursor: pointer;
    }

    button:hover {
        background: var(--hover);
        border-color: var(--texto-suave);
    }

    .escolhido,
    .escolhido:hover {
        border-color: var(--selecao);
        box-shadow: inset 0 0 0 1px var(--selecao);
    }

    .nome {
        white-space: nowrap;
        font-size: 1.1rem;
        font-weight: bold;
    }

    .percentual {
        color: var(--cor);
        font-size: 1.45rem;
        font-weight: bold;
        text-align: right;
    }

    .bacia {
        color: var(--texto-suave);
        font-size: 1rem;
    }

    .situacao {
        font-size: 0.85rem;
        text-align: right;
    }

    @media (max-width: 1430px) {
        button {
            padding: 8px 12px;
        }

        .nome,
        .percentual {
            align-self: end;
        }
    }
</style>
