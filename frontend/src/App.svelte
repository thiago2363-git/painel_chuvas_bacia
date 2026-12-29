<script>
    import { buscar } from "./api.js";
    import { ultimoMesFechado } from "./regras.js";
    import Cartao from "./Cartao.svelte";
    import SeletorMes from "./SeletorMes.svelte";

    let mes = $state(ultimoMesFechado());
</script>

<main>
    <h1>Painel de chuvas nas bacias</h1>

    <SeletorMes bind:mes />

    {#await buscar("/bacias")}
        <p>Carregando...</p>
    {:then bacias}
        <div class="cartoes">
            {#each bacias as bacia}
                <Cartao {bacia} {mes} />
            {/each}
        </div>
    {:catch erro}
        <p>Não foi possível carregar os dados: {erro.message}</p>
    {/await}
</main>

<style>
    h1 {
        text-align: center;
        color: #0d2b52;
    }

    main {
        max-width: 1100px;
        margin: 0 auto;
        padding: 24px;
    }

    .cartoes {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 24px;
    }

    @media (max-width: 900px) {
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
