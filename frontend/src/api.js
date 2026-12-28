const API = "http://localhost:8000";

/** @param {string} caminho */
export async function buscar(caminho) {
  const resposta = await fetch(API + caminho);
  if (!resposta.ok) {
    throw new Error(`a API respondeu com erro ${resposta.status}`);
  }
  return resposta.json();
}