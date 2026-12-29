const API = "http://localhost:8000";

/** @param {string} caminho */
export async function buscar(caminho) {
    let resposta;
    try {
        resposta = await fetch(API + caminho);
    } catch {
        throw new Error("verifique se a API está ligada");
    }
    if (!resposta.ok) {
        throw new Error(`a API respondeu com erro ${resposta.status}`);
    }
    return resposta.json();
}