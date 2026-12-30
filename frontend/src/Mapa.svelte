<script>
    import contornos from "./brasil.json";

    let { pontos, idEscolhido, aoEscolher } = $props();

    /** @param {number} longitude */
    function ladoDoNome(longitude) {
        return longitude > -46 ? "end" : "start";
    }
</script>

<div>
    <h2>Onde ficam os reservatórios</h2>
    <svg viewBox="-76 -6 44 42">
        {#each contornos as contorno}
            <polygon
                points={contorno.map(([x, y]) => `${x},${-y}`).join(" ")}
            />
        {/each}

        {#each pontos as ponto}
            <g
                class={ponto.cor}
                role="button"
                tabindex="0"
                aria-pressed={ponto.id === idEscolhido}
                aria-label="Escolher {ponto.reservatorio}"
                onclick={() => aoEscolher(ponto.id)}
                onkeydown={(evento) => {
                    if (evento.key === "Enter" || evento.key === " ") {
                        evento.preventDefault();
                        aoEscolher(ponto.id);
                    }
                }}
            >
                {#if ponto.id === idEscolhido}
                    <circle
                        class="anel"
                        cx={ponto.longitude}
                        cy={-ponto.latitude}
                        r="1.7"
                    />
                {/if}
                <circle cx={ponto.longitude} cy={-ponto.latitude} r="1" />
                <text
                    class={ponto.id === idEscolhido && "forte"}
                    x={ponto.longitude +
                        (ladoDoNome(ponto.longitude) === "end" ? -2.2 : 2.2)}
                    y={-ponto.latitude + 0.65}
                    text-anchor={ladoDoNome(ponto.longitude)}
                >
                    {ponto.reservatorio}
                </text>
            </g>
        {/each}
    </svg>
</div>

<style>
    div {
        flex: 1;
        display: flex;
        flex-direction: column;
    }

    h2 {
        margin: 0 0 12px;
        font-size: 1.1rem;
    }

    svg {
        display: block;
        width: 100%;
        max-height: calc(100vh - 25rem);
        margin-block: auto;
    }

    polygon {
        fill: var(--terra);
        stroke: var(--contorno);
        stroke-width: 0.2;
    }

    g {
        outline: none;
        cursor: pointer;
    }

    circle {
        fill: var(--cor);
    }

    .anel,
    g:focus-visible circle {
        stroke: var(--texto);
        stroke-width: 0.3;
    }

    .anel {
        fill: var(--cartao);
    }

    text {
        fill: var(--texto);
        stroke: var(--terra);
        stroke-width: 0.6;
        paint-order: stroke;
        font-size: 1.9px;
    }

    .forte {
        font-weight: bold;
    }

    @media (max-width: 1200px) {
        svg {
            max-height: 28rem;
        }
    }
</style>