<script>
    import { MESES } from "./regras.js";

    let { mes, mostrarMes = $bindable() } = $props();

    let nomeDoMes = $derived(MESES[Number(mes.slice(5)) - 1].nome);
</script>

<div class="linha">
    <h3>Chuva diária (mm)</h3>
    <div class="opcoes" role="group" aria-label="Período do gráfico">
        <button aria-pressed={!mostrarMes} onclick={() => (mostrarMes = false)}>
            Últimos 60 dias
        </button>
        <button aria-pressed={mostrarMes} onclick={() => (mostrarMes = true)}>
            {nomeDoMes} de {mes.slice(0, 4)}
        </button>
    </div>
</div>

<style>
    .linha {
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: center;
        gap: 8px 16px;
    }

    h3 {
        margin: 0;
        font-size: 1.1rem;
    }

    .opcoes {
        display: flex;
        padding: 3px;
        border: 1px solid var(--linha);
        border-radius: 9px;
        background: var(--fundo);
    }

    button {
        padding: 5px 12px;
        border: none;
        border-radius: 6px;
        background: transparent;
        color: var(--texto-suave);
        font: inherit;
        font-size: 0.9rem;
        cursor: pointer;
    }

    button:hover {
        color: var(--texto);
    }

    button[aria-pressed="true"] {
        background: var(--selecao);
        color: var(--cartao);
        font-weight: 600;
    }
</style>