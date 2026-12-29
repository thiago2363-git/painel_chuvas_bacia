<script>
    import { tick } from "svelte";
    import { buscar } from "./api.js";
    import { ultimoMesFechado } from "./regras.js";
    import Cartao from "./Cartao.svelte";
    import SeletorMes from "./SeletorMes.svelte";

    let mes = $state(ultimoMesFechado());
    let idAberto = $state("");

    /** @param {string} id */
    async function abrirOuFechar(id) {
        if (idAberto === id) {
            idAberto = "";
        } else {
            idAberto = id;
        }
        await tick();
        document.getElementById(id)?.scrollIntoView({ block: "center" });
    }

    /** @param {string} id */
    function deslizar(id) {
        if (document.startViewTransition) {
            document.startViewTransition(() => abrirOuFechar(id));
        } else {
            abrirOuFechar(id);
        }
    }
</script>

<main>
    <div class="topo">
        <h1>Painel de chuvas nas bacias</h1>
        <SeletorMes bind:mes />
    </div>

    {#await buscar("/bacias")}
        <p>Carregando...</p>
    {:then bacias}
        <div class="cartoes">
            {#each bacias as bacia}
                <div
                    id={bacia.id}
                    class={["lugar", bacia.id === idAberto && "linha-inteira"]}
                    style:view-transition-name="cartao-{bacia.id}"
                >
                    <Cartao
                        {bacia}
                        {mes}
                        aberto={bacia.id === idAberto}
                        aoClicar={() => deslizar(bacia.id)}
                    />
                </div>
            {/each}
        </div>
    {:catch erro}
        <p class="erro">
            Não foi possível carregar os dados: {erro.message}.
        </p>
    {/await}
</main>

<style>
    .topo {
        display: grid;
        grid-template-columns: 1fr auto 1fr;
        align-items: center;
        gap: 16px;
        margin-bottom: 24px;
    }

    h1 {
        grid-row: 1;
        grid-column: 2;
        margin: 0;
        font-size: clamp(2rem, 5vw, 2.4rem);
        text-align: center;
        color: #0d2b52;
    }

    main {
        max-width: 1100px;
        margin: 0 auto;
        padding: 24px;
    }

    .erro {
        padding: 24px;
        border-top: 8px solid #c62828;
        border-radius: 8px;
        background: white;
        font-size: 1.4rem;
        font-weight: bold;
        text-align: center;
    }

    .cartoes {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 24px;
    }

    .lugar {
        display: grid;
    }

    .linha-inteira {
        grid-column: 1 / -1;
    }

    .cartoes:has(.linha-inteira) {
        margin-bottom: 30vh;
    }

    @media (max-width: 900px) {
        .topo {
            display: block;
        }

        h1 {
            margin-bottom: 24px;
        }

        .cartoes {
            grid-template-columns: repeat(2, 1fr);
        }
    }
    
    @media (max-width: 600px) {
        .cartoes {
            grid-template-columns: 1fr;
        }
    }
</style>
