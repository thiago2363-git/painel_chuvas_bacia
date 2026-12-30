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

/** @param {number | null} percentual */
export function descreverSituacao(percentual) {
    if (percentual === null) {
        return "Indisponível"
    }
    if (percentual === 100) {
        return "Na média";
    }
    if (percentual > 100) {
        return "Acima da média";
    }
    if (percentual >= 50) {
        return "Abaixo da média";
    }
    else {
        return "Muito abaixo da média"
    }
}

/** @param {number} numero */
export function formatarNumero(numero) {
    return numero.toLocaleString("pt-BR", {
        minimumFractionDigits: 1,
        maximumFractionDigits: 1,
    });
}

/** @param {string} data */
export function formatarData(data) {
    return `${data.slice(8)}/${data.slice(5, 7)}/${data.slice(0, 4)}`;
}

/** @param {string} mes */
export function ultimoDiaDoMes(mes) {
    const [ano, numero] = mes.split("-").map(Number);
    return `${mes}-${new Date(ano, numero, 0).getDate()}`;
}

/** @param {number} maiorChuva */
export function escolherPasso(maiorChuva) {
    for (const passo of [1, 2, 5, 10, 20, 50]) {
        if (maiorChuva <= passo * 6) {
            return passo;
        }
    }
    return 100;
}

export function mesAtual() {
    const hoje = new Date();
    const ano = hoje.getFullYear();
    const mes = String(hoje.getMonth() + 1).padStart(2, "0");
    return `${ano}-${mes}`;
}

export const MESES = [
    { numero: "01", nome: "Janeiro" },
    { numero: "02", nome: "Fevereiro" },
    { numero: "03", nome: "Março" },
    { numero: "04", nome: "Abril" },
    { numero: "05", nome: "Maio" },
    { numero: "06", nome: "Junho" },
    { numero: "07", nome: "Julho" },
    { numero: "08", nome: "Agosto" },
    { numero: "09", nome: "Setembro" },
    { numero: "10", nome: "Outubro" },
    { numero: "11", nome: "Novembro" },
    { numero: "12", nome: "Dezembro" },
];

export function anosDisponiveis() {
    const anoAtual = new Date().getFullYear();
    const anos = [];
    for (let ano = anoAtual; ano >= 1991; ano--) {
        anos.push(String(ano));
    }
    return anos;
}

/** @param {number} dias */
export function dataDeDiasAtras(dias) {
    const data = new Date();
    data.setDate(data.getDate() - dias);
    const ano = data.getFullYear();
    const mes = String(data.getMonth() + 1).padStart(2, "0");
    const dia = String(data.getDate()).padStart(2, "0");
    return `${ano}-${mes}-${dia}`;
}

