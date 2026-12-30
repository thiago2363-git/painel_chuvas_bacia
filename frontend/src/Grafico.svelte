<script>
    import { escolherPasso, formatarData, formatarNumero } from "./regras.js";

    let { dias } = $props();

    let diaEscolhido = $state(-1);
    let x = $state(0);
    let y = $state(0);

    let maiorChuva = $derived(
        Math.max(0, ...dias.map((/** @type {any} */ dia) => dia.chuva_mm ?? 0)),
    );
    let passo = $derived(escolherPasso(maiorChuva));
    // A escala vai pelo menos até 5 mm, para uma garoa não parecer chuva forte.
    let topo = $derived(Math.max(5, Math.ceil(maiorChuva / passo) * passo));
    let marcas = $derived(
        Array.from({ length: topo / passo + 1 }, (_, i) => topo - i * passo),
    );

    // Um dia sem medição não concorre ao pico, mesmo quando só há zeros.
    let diaDoPico = $derived.by(() => {
        let pico = -1;
        for (let i = 0; i < dias.length; i++) {
            if (dias[i].chuva_mm === null) continue;
            if (pico < 0 || dias[i].chuva_mm > dias[pico].chuva_mm) pico = i;
        }
        return pico;
    });
    let destaque = $derived(diaEscolhido >= 0 ? diaEscolhido : diaDoPico);
    let faltaDado = $derived(
        dias.some((/** @type {any} */ dia) => dia.chuva_mm === null),
    );

    /**
     * @param {PointerEvent & { currentTarget: HTMLElement }} evento
     * @param {number} posicao
     */
    function mostrarBalao(evento, posicao) {
        const barras = /** @type {HTMLElement} */ (
            evento.currentTarget.parentElement
        );
        const area = barras.getBoundingClientRect();
        diaEscolhido = posicao;
        x = Math.min(Math.max(evento.clientX - area.left, 50), area.width - 50);
        y = Math.max(evento.clientY - area.top, 60);
    }

    /** @param {number | null} chuva */
    function formatarChuva(chuva) {
        return chuva === null ? "sem dado" : `${formatarNumero(chuva)} mm`;
    }
</script>

{#if diaDoPico < 0}
    <p>Não há dados de chuva neste período.</p>
{:else}
    <div class="titulo">
        <p>
            {formatarData(dias[0].data)} a {formatarData(
                dias[dias.length - 1].data,
            )}
        </p>
        <p>
            {#if diaEscolhido < 0 && dias[diaDoPico].chuva_mm === 0}
                {faltaDado
                    ? "Não houve chuva registrada nos dias com medição"
                    : "Não choveu neste período"}
            {:else}
                {diaEscolhido >= 0 ? "Dia" : "Maior chuva:"}
                {formatarData(dias[destaque].data)}
                <strong>{formatarChuva(dias[destaque].chuva_mm)}</strong>
            {/if}
        </p>
    </div>

    <div class="grafico">
        <div class="escala">
            {#each marcas as marca}
                <span>{marca} <small>mm</small></span>
            {/each}
        </div>

        <div
            class="barras"
            role="img"
            aria-label="Gráfico de barras com a chuva de cada dia"
            onpointerleave={() => (diaEscolhido = -1)}
        >
            <div class="linhas">
                {#each marcas as marca (marca)}
                    <span></span>
                {/each}
            </div>

            {#each dias as dia, posicao}
                <div
                    class={["dia", dia.chuva_mm === null && "sem-dado"]}
                    role="presentation"
                    onpointerenter={(evento) => mostrarBalao(evento, posicao)}
                    onpointermove={(evento) => mostrarBalao(evento, posicao)}
                >
                    <div
                        class={["barra", posicao === destaque && "destacada"]}
                        style:height="{((dia.chuva_mm ?? 0) / topo) * 100}%"
                    ></div>
                </div>
            {/each}

            {#if diaEscolhido >= 0}
                <div class="balao" style:left="{x}px" style:top="{y}px">
                    {formatarData(dias[diaEscolhido].data)}
                    <strong>{formatarChuva(dias[diaEscolhido].chuva_mm)}</strong>
                </div>
            {/if}
        </div>

        <div class="datas">
            {#each dias as dia, posicao}
                <span class={posicao % 10 === 4 && "marcada"}>
                    {posicao % 10 === 4 ? formatarData(dia.data).slice(0, 5) : ""}
                </span>
            {/each}
        </div>
    </div>

    <p class="nota">
        A escala se ajusta à chuva de cada reservatório.
        {#if faltaDado}
            Faixa cinza: dia sem dado.
        {/if}
    </p>
{/if}

<style>
    .titulo {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        flex-wrap: wrap;
        gap: 0 16px;
        margin-bottom: 16px;
    }

    p {
        margin: 4px 0 0;
        color: var(--texto-suave);
        font-size: 0.9rem;
    }

    .titulo strong {
        margin-left: 4px;
        color: var(--texto);
        font-size: 1.1rem;
    }

    .grafico {
        display: grid;
        grid-template-columns: auto 1fr;
        column-gap: 10px;
        color: var(--texto-suave);
        font-size: 0.85rem;
    }

    .escala,
    .barras {
        height: max(180px, calc(100vh - 28rem));
    }

    .escala,
    .linhas {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        text-align: right;
    }

    .escala {
        min-width: 5ch;
        white-space: nowrap;
    }

    .escala small {
        font-size: 0.65em;
    }

    .escala span {
        height: 0;
        line-height: 0;
    }

    .barras {
        position: relative;
        display: flex;
    }

    .linhas {
        position: absolute;
        inset: 0;
        pointer-events: none;
    }

    .linhas span {
        height: 0;
        border-top: 1px solid var(--linha);
    }

    .linhas span:last-child {
        border-color: var(--texto-suave);
    }

    .dia {
        position: relative;
        display: flex;
        flex: 1;
        align-items: flex-end;
        padding: 0 1px;
    }

    .sem-dado {
        background: var(--linha);
    }

    .barra {
        width: 100%;
        border-radius: 3px 3px 0 0;
        background: var(--barra);
    }

    .destacada {
        background: var(--barra-destaque);
    }

    .balao {
        position: absolute;
        padding: 6px 10px;
        border-radius: 8px;
        background: var(--texto);
        color: var(--cartao);
        text-align: center;
        white-space: nowrap;
        pointer-events: none;
        transform: translate(-50%, calc(-100% - 10px));
    }

    .balao strong {
        display: block;
    }

    .datas {
        display: flex;
        grid-column: 2;
    }

    .datas span {
        position: relative;
        display: flex;
        flex: 1;
        justify-content: center;
        width: 0;
        min-width: 0;
        height: 1.4em;
        padding-top: 8px;
        white-space: nowrap;
    }

    .marcada::before {
        position: absolute;
        top: 0;
        left: 50%;
        height: 6px;
        border-left: 1px solid var(--texto-suave);
        content: "";
    }

    .nota {
        margin-top: 8px;
        font-size: 0.8rem;
    }

    @media (max-width: 1200px) {
        .escala,
        .barras {
            height: 280px;
        }
    }
</style>
