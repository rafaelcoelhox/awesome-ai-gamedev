// A entrada do hero roda uma vez por visita. A navegação instantânea troca só o
// conteúdo da página e mantém o <html>, então esta classe vale até o próximo recarregamento.
setTimeout(() => document.documentElement.classList.add("home-seen"), 1200);
