// Cloudflare Pages: mantém os endereços com ".html" como estão no Google (sitemap e canonical).
// Sem isto, a Cloudflare redireciona /pagina.html para /pagina, e cada link do Google viraria um desvio.
// O GitHub Pages servia /pagina.html direto; aqui fazemos o mesmo.
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const p = url.pathname;
    if (p.endsWith(".html")) {
      const alvo = new URL(url);
      let caminho = p.endsWith("/index.html") ? p.slice(0, -"index.html".length) : p.slice(0, -".html".length);
      alvo.pathname = caminho || "/";
      return env.ASSETS.fetch(new Request(alvo.toString(), req));
    }
    return env.ASSETS.fetch(req);
  },
};
