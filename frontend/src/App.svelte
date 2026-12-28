<script>
  const API = "http://localhost:8000";

  async function buscarBacias() {
    const resposta = await fetch(`${API}/bacias`);
    if (!resposta.ok) {
      throw new Error(`a API respondeu com erro ${resposta.status}`);
    }
    return resposta.json();
  }
</script>

<main>
  <h1>Painel de chuvas nas bacias</h1>

  {#await buscarBacias()}
    <p>Carregando...</p>
  {:then bacias}
    {#each bacias as bacia}
      <p>{bacia.nome} ({bacia.reservatorio})</p>
    {/each}
  {:catch erro}
    <p>Não foi possível carregar os dados: {erro.message}</p>
  {/await}
</main>