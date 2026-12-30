<div>
    <h2>Percentual da média histórica</h2>
    <p><span class="azul"></span> Na média ou acima: 100% ou mais</p>
    <p><span class="laranja"></span> Abaixo: 50% a menos de 100%</p>
    <p><span class="vermelho"></span> Muito abaixo: menos de 50%</p>
    <p><span class="cinza"></span> Percentual indisponível</p>
    <p class="fonte">Chuva: Open-Meteo. Contorno do Brasil: IBGE.</p>
</div>

<style>
    div {
        padding-top: 12px;
        border-top: 1px solid var(--linha);
    }

    h2 {
        margin: 0 0 8px;
        font-size: 0.95rem;
    }

    p {
        display: flex;
        align-items: center;
        gap: 8px;
        margin: 0 0 6px;
        font-size: 0.85rem;
    }

    span {
        flex-shrink: 0;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: var(--cor);
    }

    .fonte {
        margin: 12px 0 0;
        color: var(--texto-suave);
        font-size: 0.75rem;
    }
</style>