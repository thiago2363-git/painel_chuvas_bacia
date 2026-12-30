<script>
    import { MESES, anosDisponiveis, mesAtual } from "./regras.js";

    let { mes = $bindable() } = $props();

    let aberto = $state(false);
    let ano = $state("");
    let nomeDoMes = $derived(MESES[Number(mes.slice(5)) - 1].nome);

    const primeiro = "1991-01";
    const ultimo = mesAtual();

    /** @type {HTMLDivElement} */
    let seletor;
    /** @type {HTMLButtonElement} */
    let campo;

    function alternar() {
        ano = mes.slice(0, 4);
        aberto = !aberto;
    }

    function fechar() {
        aberto = false;
        campo.focus();
    }

    /** @param {Event} evento */
    function fecharSeFora(evento) {
        if (aberto && !evento.composedPath().includes(seletor)) {
            aberto = false;
        }
    }

    /** @param {string} numero */
    function escolher(numero) {
        mes = `${ano}-${numero}`;
        fechar();
    }

    /** @param {number} passo */
    function mudarMes(passo) {
        const [anoAtual, numero] = mes.split("-").map(Number);
        const data = new Date(anoAtual, numero - 1 + passo, 1);
        const novoMes = String(data.getMonth() + 1).padStart(2, "0");
        mes = `${data.getFullYear()}-${novoMes}`;
        aberto = false;
    }
</script>

<svelte:window
    onpointerdown={fecharSeFora}
    onfocusin={fecharSeFora}
    onkeydown={(evento) => {
        if (aberto && evento.key === "Escape") fechar();
    }}
/>

<div class="seletor" bind:this={seletor}>
    <div class="periodo" role="group" aria-label="Mês de referência">
        <button
            class="seta"
            title="Mês anterior"
            aria-label="Mês anterior"
            disabled={mes <= primeiro}
            onclick={() => mudarMes(-1)}
        >
            <svg viewBox="0 0 24 24" aria-hidden="true">
                <path d="m15 6-6 6 6 6" />
            </svg>
        </button>

        <button
            class="campo"
            bind:this={campo}
            onclick={alternar}
            aria-expanded={aberto}
        >
            <svg viewBox="0 0 24 24" aria-hidden="true">
                <rect x="3" y="5" width="18" height="16" rx="3" />
                <path d="M7 3v4m10-4v4M3 10h18M8 14h1m3 0h1m3 0h1M8 17h1m3 0h1" />
            </svg>
            <span>
                <small>Mês de referência</small>
                <strong>{nomeDoMes} de {mes.slice(0, 4)}</strong>
            </span>
            <svg class="abrir" viewBox="0 0 24 24" aria-hidden="true">
                <path d="m6 9 6 6 6-6" />
            </svg>
        </button>

        <button
            class="seta"
            title="Próximo mês"
            aria-label="Próximo mês"
            disabled={mes >= ultimo}
            onclick={() => mudarMes(1)}
        >
            <svg viewBox="0 0 24 24" aria-hidden="true">
                <path d="m9 6 6 6-6 6" />
            </svg>
        </button>
    </div>

    {#if aberto}
        <div class="caixa">
            <label>
                Ano
                <select bind:value={ano}>
                    {#each anosDisponiveis() as opcao}
                        <option value={opcao}>{opcao}</option>
                    {/each}
                </select>
            </label>

            <div class="meses">
                {#each MESES as opcao}
                    <button
                        aria-pressed={`${ano}-${opcao.numero}` === mes}
                        disabled={`${ano}-${opcao.numero}` > ultimo}
                        onclick={() => escolher(opcao.numero)}
                    >
                        {opcao.nome.slice(0, 3)}
                    </button>
                {/each}
            </div>
        </div>
    {/if}
</div>

<style>
    .seletor {
        position: relative;
        color: var(--texto);
    }

    button,
    select {
        color: inherit;
        font: inherit;
        cursor: pointer;
    }

    button {
        border: none;
        background: transparent;
    }

    button:disabled {
        opacity: 0.4;
        cursor: default;
    }

    .periodo {
        display: flex;
        border: 1px solid var(--borda-calendario);
        border-radius: 11px;
        background: var(--calendario);
        color: var(--tinta-calendario);
    }

    .periodo button {
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 10px;
    }

    .periodo button:enabled:hover {
        background: var(--calendario-hover);
    }

    .periodo button:focus-visible {
        outline-color: #94ceff;
    }

    .seta {
        width: 3rem;
    }

    .periodo .campo {
        justify-content: space-between;
        gap: 12px;
        padding: 5px 14px;
        border-inline: 1px solid var(--borda-calendario);
        border-radius: 0;
        text-align: left;
    }

    .campo span {
        min-width: 10.6rem;
    }

    .campo small {
        display: block;
        font-size: 0.76rem;
        opacity: 0.85;
    }

    .campo strong {
        font-size: 1.08rem;
        white-space: nowrap;
    }

    svg {
        width: 1.35rem;
        fill: none;
        stroke: currentColor;
        stroke-width: 1.9;
        stroke-linecap: round;
        stroke-linejoin: round;
    }

    .abrir {
        width: 1.1rem;
    }

    .campo[aria-expanded="true"] .abrir {
        transform: rotate(180deg);
    }

    .caixa {
        position: absolute;
        top: calc(100% + 10px);
        right: 0;
        left: 0;
        z-index: 5;
        padding: 16px;
        border: 1px solid var(--linha);
        border-radius: 12px;
        background: var(--cartao);
        box-shadow: 0 12px 32px #0003;
    }

    label {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 600;
    }

    select,
    .meses button {
        padding: 9px;
        border: 1px solid var(--linha);
        border-radius: 7px;
        background: var(--fundo);
    }

    .meses {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 8px;
        margin-top: 14px;
    }

    .meses button:enabled:hover {
        border-color: var(--selecao);
    }

    .meses button[aria-pressed="true"] {
        background: var(--selecao);
        color: var(--cartao);
        font-weight: 650;
    }
</style>