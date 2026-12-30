<script>
    import { buscar } from "./api.js";
    import {
        dataDeDiasAtras,
        escolherCor,
        ultimoDiaDoMes,
        ultimoMesFechado,
    } from "./regras.js";
    import Cartao from "./Cartao.svelte";
    import Detalhes from "./Detalhes.svelte";
    import Grafico from "./Grafico.svelte";
    import Legenda from "./Legenda.svelte";
    import Mapa from "./Mapa.svelte";
    import Periodo from "./Periodo.svelte";
    import SeletorMes from "./SeletorMes.svelte";
    import Tema from "./Tema.svelte";

    let mes = $state(ultimoMesFechado());
    let idEscolhido = $state("");
    let erro = $state("");
    let erroDoMes = $state("");
    let mesCarregado = $state("");
    let atualizando = $derived(mesCarregado !== mes);
    let ultimoPedidoDeMes = 0;
    let mostrarMes = $state(false);
    let periodo = $derived(mostrarMes ? mes : "recente");
    let periodoCarregado = $state("");
    let ultimoPedidoDeChuva = 0;

    /** @type {Record<string, boolean>} */
    let falhaNaChuva = $state({});

    /** @type {any[]} */
    let bacias = $state([]);
    /** @type {Record<string, any>} */
    let anomalias = $state({});
    /** @type {Record<string, any[]>} */
    let chuvas = $state({});

    let escolhida = $derived(bacias.find((bacia) => bacia.id === idEscolhido));

    async function carregarBacias() {
        try {
            const lista = await buscar("/bacias");
            if (lista.length === 0) {
                throw new Error("não há bacias cadastradas");
            }
            bacias = lista;
            idEscolhido = lista[0].id;
        } catch (falha) {
            erro = /** @type {Error} */ (falha).message;
        }
    }

    /**
     * @param {any[]} lista
     * @param {string} periodoPedido "recente" ou um mês, como "1992-11"
     */
    async function carregarChuvas(lista, periodoPedido) {
        ultimoPedidoDeChuva += 1;
        const numero = ultimoPedidoDeChuva;
        const recente = periodoPedido === "recente";
        const inicio = recente ? dataDeDiasAtras(70) : `${periodoPedido}-01`;
        const fim = recente
            ? dataDeDiasAtras(0)
            : ultimoDiaDoMes(periodoPedido);
        const respostas = await Promise.allSettled(
            lista.map((bacia) =>
                buscar(`/bacias/${bacia.id}/chuva?inicio=${inicio}&fim=${fim}`),
            ),
        );
        if (numero !== ultimoPedidoDeChuva) {
            return;
        }
        lista.forEach((bacia, posicao) => {
            const resposta = respostas[posicao];
            falhaNaChuva[bacia.id] = resposta.status === "rejected";
            chuvas[bacia.id] =
                resposta.status === "fulfilled"
                    ? resposta.value.slice(-60)
                    : [];
        });
        periodoCarregado = periodoPedido;
    }

    /**
     * @param {any[]} lista
     * @param {string} mesPedido
     */
    async function carregarAnomalias(lista, mesPedido) {
        ultimoPedidoDeMes += 1;
        const numero = ultimoPedidoDeMes;
        let motivo = "";
        const respostas = await Promise.all(
            lista.map(async (bacia) => {
                try {
                    return await buscar(
                        `/bacias/${bacia.id}/anomalia?mes=${mesPedido}`,
                    );
                } catch (falha) {
                    motivo = /** @type {Error} */ (falha).message;
                    return null;
                }
            }),
        );
        // Se já existe um pedido mais novo, esta resposta não serve mais.
        if (numero !== ultimoPedidoDeMes) {
            return;
        }
        /** @type {Record<string, any>} */
        const novas = {};
        lista.forEach((bacia, posicao) => {
            novas[bacia.id] = respostas[posicao];
        });
        anomalias = novas;
        mesCarregado = mesPedido;
        erroDoMes = motivo;
    }

    /** @param {string} id */
    function percentualDe(id) {
        if (atualizando) {
            return null;
        }
        return anomalias[id]?.percentual_mlt ?? null;
    }

    function resumirMes() {
        const dados = Object.values(anomalias);
        const comDados = dados.filter((dado) => dado !== null);
        if (comDados.length === 0) {
            return `Não foi possível carregar este mês: ${erroDoMes}`;
        }

        const percentuais = dados.map((dado) => dado?.percentual_mlt ?? null);
        const acima = percentuais.filter((p) => p !== null && p > 100).length;
        const naMedia = percentuais.filter((p) => p === 100).length;
        const abaixo = percentuais.filter((p) => p !== null && p < 100).length;
        const semDados = percentuais.filter((p) => p === null).length;

        const partes = [`${acima} acima da média`, `${abaixo} abaixo`];
        if (naMedia > 0) {
            partes.push(`${naMedia} na média`);
        }
        if (semDados > 0) {
            partes.push(`${semDados} sem percentual`);
        }

        const fechado = comDados.every((dado) => dado.completo);
        return `${fechado ? "Mês fechado" : "Mês incompleto"} · ${partes.join(", ")}`;
    }

    carregarBacias();

    $effect(() => {
        if (bacias.length > 0) {
            carregarAnomalias(bacias, mes);
        }
    });

    $effect(() => {
        if (bacias.length > 0) {
            carregarChuvas(bacias, periodo);
        }
    });
</script>

<header>
    <div>
        <h1>Chuva nas bacias</h1>
        <p aria-live="polite">
            {erro
                ? "Dados indisponíveis"
                : atualizando
                  ? "Carregando o mês…"
                  : resumirMes()}
        </p>
    </div>
    <SeletorMes bind:mes />
    <Tema />
</header>

{#if erro}
    <p class="mensagem">Não foi possível carregar os dados: {erro}.</p>
{:else if !escolhida || !mesCarregado || !periodoCarregado}
    <p class="mensagem">Carregando...</p>
{:else}
    <main>
        <div class="lista">
            {#each bacias as bacia}
                <Cartao
                    {bacia}
                    {atualizando}
                    percentual={percentualDe(bacia.id)}
                    escolhido={bacia.id === idEscolhido}
                    aoClicar={() => (idEscolhido = bacia.id)}
                />
            {/each}
        </div>

        <section class="centro">
            <Detalhes
                bacia={escolhida}
                anomalia={anomalias[idEscolhido]}
                {mes}
                {atualizando}
            />
            <Periodo {mes} bind:mostrarMes />
            <div class={periodoCarregado !== periodo && "carregando"}>
                {#if falhaNaChuva[idEscolhido]}
                    <p role="alert">
                        Não foi possível carregar a chuva diária de {escolhida.reservatorio}.
                        Tente recarregar a página.
                    </p>
                {:else}
                    {#key chuvas[idEscolhido]}
                        <Grafico dias={chuvas[idEscolhido]} />
                    {/key}
                {/if}
            </div>
        </section>

        <aside>
            <Mapa
                pontos={bacias.map((bacia) => ({
                    ...bacia,
                    cor: escolherCor(percentualDe(bacia.id)),
                }))}
                {idEscolhido}
                aoEscolher={(/** @type {string} */ id) => (idEscolhido = id)}
            />
            <Legenda />
        </aside>
    </main>
{/if}

<style>
    header {
        display: grid;
        grid-template-columns: 1fr auto 1fr;
        align-items: center;
        gap: 16px;
        border-bottom: 1px solid var(--linha);
        padding: 10px 24px;
        background: var(--topo);
        color: white;
    }

    h1 {
        margin: 0;
        font-size: 1.5rem;
    }

    header p {
        margin: 4px 0 0;
        color: #c9d6e0;
    }

    main {
        display: grid;
        grid-template-columns: 22fr 53fr 25fr;
        gap: 16px;
        padding: 16px 24px;
    }

    .lista {
        display: grid;
        grid-auto-rows: 1fr;
        gap: 12px;
    }

    .centro,
    aside {
        min-width: 0;
        padding: 16px 20px;
        border: 1px solid var(--linha);
        border-radius: 10px;
        background: var(--cartao);
    }

    .carregando {
        opacity: 0.4;
    }

    aside {
        display: flex;
        flex-direction: column;
        gap: 20px;
    }

    .mensagem {
        margin: 24px;
        padding: 24px;
        border: 1px solid var(--linha);
        border-radius: 10px;
        background: var(--cartao);
        font-size: 1.3rem;
        font-weight: bold;
        text-align: center;
    }

    @media (max-width: 1200px) {
        header {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            padding: 12px 16px;
        }

        main {
            grid-template-columns: 1fr;
            padding: 16px;
        }
    }
</style>
