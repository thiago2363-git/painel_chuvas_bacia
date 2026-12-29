<script>
    import { MESES, anosDisponiveis, mesAtual } from "./regras.js";

    let { mes = $bindable() } = $props();

    let aberto = $state(false);
    let ano = $state("");
    let nomeDoMes = $derived(MESES[Number(mes.slice(5)) - 1].nome);

    function abrir() {
        ano = mes.slice(0, 4);
        aberto = true;
    }

    function fechar() {
        aberto = false;
    }

    /** @param {string} numero */
    function escolher(numero) {
        mes = `${ano}-${numero}`;
        fechar();
    }
</script>

<svelte:window
    onkeydown={(evento) => {
        if (evento.key === "Escape") fechar();
    }}
/>

<div class="seletor">
    <button
        class="campo"
        title="Escolher o mês"
        onclick={abrir}
        aria-expanded={aberto}
    >
        {nomeDoMes} de {mes.slice(0, 4)} ▾
    </button>

    {#if aberto}
        <button class="fundo" onclick={fechar} aria-label="Fechar"></button>

        <div class="caixa">
            <label>
                Ano:
                <select bind:value={ano}>
                    {#each anosDisponiveis() as opcao}
                        <option value={opcao}>{opcao}</option>
                    {/each}
                </select>
            </label>

            <div class="meses">
                {#each MESES as opcao}
                    <button
                        class={{ escolhido: `${ano}-${opcao.numero}` === mes }}
                        disabled={`${ano}-${opcao.numero}` > mesAtual()}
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
        font-size: 1.1rem;
        margin-bottom: 24px;
        color: #0d2b52;
    }

    label {
        font-weight: bold;
    }

    button,
    select {
        padding: 10px 14px;
        border: 1px solid #b8c4d6;
        border-radius: 8px;
        background: white;
        color: #0d2b52;
        font: inherit;
        font-weight: normal;
        cursor: pointer;
    }

    button:hover,
    select:hover {
        border-color: #0d2b52;
    }

    select {
        margin-left: 8px;
    }

    .campo {
        border: 2px solid #0d2b52;
        font-weight: bold;
    }

    .campo:hover {
        background: #e3ebf7;
    }

    .fundo {
        position: fixed;
        inset: 0;
        z-index: 1;
        border: none;
        background: transparent;
        cursor: default;
    }

    .caixa {
        position: absolute;
        top: 100%;
        left: 0;
        z-index: 2;
        width: 290px;
        margin-top: 8px;
        padding: 16px;
        border-radius: 8px;
        background: white;
        box-shadow: 0 4px 16px rgb(0 0 0 / 25%);
    }

    .meses {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 8px;
        margin-top: 16px;
    }

    .meses button {
        padding: 10px 0;
    }

    .meses button.escolhido {
        border-color: #0d2b52;
        background: #0d2b52;
        color: white;
    }

    .meses button:disabled {
        border-color: #e3e7ee;
        color: #a3abb8;
        cursor: not-allowed;
    }
</style>
