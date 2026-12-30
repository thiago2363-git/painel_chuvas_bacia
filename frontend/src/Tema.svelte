<script>
    let escuro = $state(document.documentElement.dataset.tema === "escuro");

    /** @param {boolean} ativarEscuro */
    function escolherTema(ativarEscuro) {
        escuro = ativarEscuro;
        const tema = escuro ? "escuro" : "claro";
        document.documentElement.dataset.tema = tema;
        try {
            localStorage.setItem("chuvas-tema", tema);
        } catch {
            // A troca continua funcionando se o navegador bloquear o armazenamento.
        }
    }
</script>

<div class="temas" role="group" aria-label="Tema do painel">
    <button aria-pressed={!escuro} onclick={() => escolherTema(false)}>
        <svg viewBox="0 0 24 24" aria-hidden="true">
            <circle cx="12" cy="12" r="4" />
            <path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5" />
        </svg>
        Claro
    </button>
    <button aria-pressed={escuro} onclick={() => escolherTema(true)}>
        <svg viewBox="0 0 24 24" aria-hidden="true">
            <path d="M20.8 14.5A9.1 9.1 0 0 1 9.5 3.2 9.1 9.1 0 1 0 20.8 14.5Z" />
        </svg>
        Escuro
    </button>
</div>

<style>
    .temas {
        display: flex;
        justify-self: end;
        padding: 3px;
        border: 1px solid #486177;
        background: #0a17264d;
        border-radius: 10px;
    }

    button {
        display: flex;
        align-items: center;
        gap: 7px;
        background: transparent;
        border: 0;
        font: inherit;
        font-size: 0.9rem;
        font-weight: 550;
        padding: 8px 12px;
        border-radius: 7px;
        color: #c2d3e6;
        cursor: pointer;
    }

    button:hover {
        color: white;
    }

    button[aria-pressed="true"] {
        color: #fff;
        background: #365572;
    }

    button:focus-visible {
        outline-color: #9ed1ff;
    }

    svg {
        width: 1.1rem;
        fill: none;
        stroke: currentColor;
        stroke-width: 1.8;
        stroke-linecap: round;
    }
</style>