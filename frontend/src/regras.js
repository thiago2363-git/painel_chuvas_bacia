export function ultimoMesFechado(hoje = new Date()) {
    const anterior = new Date(hoje.getFullYear(), hoje.getMonth() - 1, 1);
    const ano = anterior.getFullYear();
    const mes = String(anterior.getMonth() + 1).padStart(2, "0");
    return `${ano}-${mes}`;
}

/** @param {number | null} percentual */
export function escolherCor(percentual) {
    if (percentual === null) {
        return "cinza"
    }
    if (percentual >= 100) {
        return "azul";
    }
    if (percentual >= 50) {
        return "laranja";
    }
    else {
        return "vermelho"
    }
}