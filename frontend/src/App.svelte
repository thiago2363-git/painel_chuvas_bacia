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
        grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
        gap: 16px;
    }
</style>