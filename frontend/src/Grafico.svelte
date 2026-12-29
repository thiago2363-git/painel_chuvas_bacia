<script>
    import { buscar } from "./api.js";
    import { dataDeDiasAtras } from "./regras.js";

    let { bacia } = $props();

    let diaEscolhido = $state(-1);
    let x = $state(0);
    let y = $state(0);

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
        x = Math.min(evento.clientX - area.left, area.width - 40);
        y = evento.clientY - area.top;
    }

    /** @param {PointerEvent} evento */
    function esconderBalao(evento) {
        if (evento.pointerType === "mouse") {
            diaEscolhido = -1;
        }
    }

    async function buscarDias() {
        const inicio = dataDeDiasAtras(70);
        const fim = dataDeDiasAtras(0);
        const resposta = await buscar(
            `/bacias/${bacia.id}/chuva?inicio=${inicio}&fim=${fim}`,
        );
        return resposta.slice(-60);
    }

    /** @param {{ chuva_mm: number | null }[]} dias */
    function topoDaEscala(dias) {
        const maior = Math.max(...dias.map((dia) => dia.chuva_mm ?? 0));
        return Math.max(10, Math.ceil(maior / 10) * 10);
    }
    
    /** @param {string} data */
    function formatarData(data) {
        return `${data.slice(8)}/${data.slice(5, 7)}`;
    }

    /** @param {string} data */
    function formatarDataComAno(data) {
        return `${formatarData(data)}/${data.slice(0, 4)}`;
    }

    /** @param {number | null} chuva */
    function formatarChuva(chuva) {
        if (chuva === null) {
            return "sem dado";
        }
        return `${chuva.toLocaleString("pt-BR", { minimumFractionDigits: 1 })} mm`;
    }
</script>

<section>
    <h2>Chuva recente: últimos 60 dias</h2>
    {#await buscarDias()}
        <p>Carregando...</p>
    {:then dias}
        {#if dias.length === 0}
            <p>Não há dados de chuva nos últimos 60 dias.</p>
        {:else}
            <p>
                {#if diaEscolhido >= 0}
                    Dia {formatarDataComAno(dias[diaEscolhido].data)}:
                    <strong>
                        {formatarChuva(dias[diaEscolhido].chuva_mm)}
                    </strong>
                {:else}
                    De {formatarDataComAno(dias[0].data)} a {formatarDataComAno(
                        dias[dias.length - 1].data,
                    )}
                {/if}
            </p>
            <div class="grafico">
                <div class="escala">
                    <span>{topoDaEscala(dias)} mm</span>
                    <span>{topoDaEscala(dias) / 2} mm</span>
                    <span>0 mm</span>
                </div>

                <div
                    class="barras"
                    role="img"
                    aria-label="Gráfico de barras com a chuva de cada dia"
                    onpointerleave={esconderBalao}
                >
                    {#each dias as dia, posicao}
                        <div
                            class="dia"
                            role="presentation"
                            onpointerenter={(evento) =>
                                mostrarBalao(evento, posicao)}
                            onpointermove={(evento) =>
                                mostrarBalao(evento, posicao)}
                        >
                            <div
                                class="barra"
                                style:height="{((dia.chuva_mm ?? 0) /
                                    topoDaEscala(dias)) *
                                    100}%"
                            ></div>
                        </div>
                    {/each}

                    {#if diaEscolhido >= 0}
                        <div class="balao" style:left="{x}px" style:top="{y}px">
                            {formatarData(dias[diaEscolhido].data)}
                            <strong>
                                {formatarChuva(dias[diaEscolhido].chuva_mm)}
                            </strong>
                        </div>
                    {/if}
                </div>

                <div class="datas">
                    {#each dias as dia, posicao}
                        <span>
                            {#if (dias.length - 1 - posicao) % 10 === 0}
                                {formatarData(dia.data)}
                            {/if}
                        </span>
                    {/each}
                </div>
            </div>
        {/if}
    {:catch erro}
        <p>Não foi possível carregar o gráfico: {erro.message}</p>
    {/await}
</section>

<style>
    section {
        position: relative;
        z-index: 1;
        min-height: 430px;
    }

    h2 {
        margin: 0 0 8px;
        font-size: 1.1rem;
    }

    p {
        margin: 0 0 16px;
    }

    .grafico {
        display: grid;
        grid-template-columns: auto 1fr;
        gap: 8px;
        color: #5a6472;
        font-size: 0.8rem;
    }

    .escala {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        height: 320px;
        text-align: right;
    }

    .barras {
        position: relative;
        display: flex;
        height: 320px;
        border-bottom: 1px solid #b8c4d6;
        background: linear-gradient(#e3e7ee 1px, transparent 1px) 0 0 / 100% 50%;
    }

    .dia {
        display: flex;
        flex: 1;
        align-items: flex-end;
        padding: 0 1px;
    }

    .dia:hover {
        background: #e3ebf7;
    }

    .barra {
        width: 100%;
        border-radius: 3px 3px 0 0;
        background: #1565c0;
    }

    .balao {
        position: absolute;
        padding: 6px 10px;
        border-radius: 6px;
        background: #0d2b52;
        color: white;
        font-size: 0.9rem;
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
        height: 1.2em;
    }

    .datas span {
        display: flex;
        flex: 1;
        justify-content: center;
        width: 0;
        min-width: 0;
        white-space: nowrap;
    }
</style>
