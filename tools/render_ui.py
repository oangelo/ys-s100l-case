#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_ui.py — página local com checkboxes para gerar STL e render das peças.

Servidor HTTP só com a biblioteca padrão (o trabalho pesado usa
render_pecas.py e conferir_pecas.py, que rodam com o Python do venv `cad`):

    env -u PYTHONPATH /opt/data/.venvs/cad/bin/python tools/render_ui.py
    -> http://<ip>:8097/    (porta via YS100_UI_PORT)

O que a página faz:
- checkboxes para base, lado esquerdo, lado direito, traseira, tampa de cima e
  tampa frontal (todas desmarcadas no início; "Marcar todas" marca 6);
- opções "STL" (arquivo para fatiar) e "imagem" (render 3/4, 1400 x 1000);
- botão "Gerar selecionadas": exporta do OpenSCAD em paralelo e renderiza só o
  que foi marcado; os arquivos ficam em renders/selecao/ e aparecem na página;
- a tampa frontal sai em STL na orientação de impressão (deitada, como
  modelada) e no render na orientação montada, para comparar com as outras.

O servidor é local; não expõe nada além de renders/selecao/ e não aceita
nomes de peça fora da lista fixa.
"""

from __future__ import annotations

import io
import json
import os
import shutil
import sys
import threading
import time
import traceback
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from urllib.parse import urlparse, parse_qs

TOOLS = Path(__file__).resolve().parent
REPO = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import render_pecas as rp          # noqa: E402
import conferir_pecas as cp        # noqa: E402

OUT = REPO / "renders" / "selecao"
PORT = int(os.environ.get("YS100_UI_PORT", "8097"))
HOST = os.environ.get("YS100_UI_HOST", "0.0.0.0")

# chave (arquivo/nome) -> (rótulo, descrição, arquivo .stl)
PECAS = [
    ("base",       "Base",          "piso com as 4 colunas da placa"),
    ("lado_esq",   "Lado esquerdo", "parede da ponta esquerda"),
    ("lado_dir",   "Lado direito",  "parede da ponta direita"),
    ("traseira",   "Traseira",      "painel com os recortes dos conectores"),
    ("tampa_topo", "Tampa de cima", "anel superior com 4 furos M3"),
    ("tampa",      "Tampa frontal", "frente com 5 furos dos knobs e 4 M3"),
]
NOMES = [p[0] for p in PECAS]
TRABALHO = threading.Lock()

HTML = r"""<!doctype html>
<html lang="pt-BR">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>YS-S100L — gerar peças</title>
<style>
  :root { color-scheme: light; }
  * { box-sizing: border-box; }
  body { margin: 0; font: 16px/1.4 -apple-system, Segoe UI, Roboto, sans-serif;
         background: #f4f4f2; color: #1c1d20; }
  main { max-width: 760px; margin: 0 auto; padding: 18px 14px 40px; }
  h1 { font-size: 19px; margin: 0 0 2px; }
  .sub { color: #63666c; font-size: 13px; margin-bottom: 16px; }
  .cartao { background: #fff; border: 1px solid #ddd; border-radius: 10px;
            padding: 14px; margin-bottom: 14px; }
  .pecas { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  @media (max-width: 520px) { .pecas { grid-template-columns: 1fr; } }
  label.peca { display: flex; gap: 10px; align-items: flex-start;
               border: 1px solid #e2e2e2; border-radius: 8px; padding: 10px;
               cursor: pointer; }
  label.peca:has(input:checked) { border-color: #1c7ed6; background: #eef6fd; }
  label.peca input { width: 20px; height: 20px; margin-top: 1px; accent-color: #1c7ed6; }
  .nome { font-weight: 600; }
  .desc { font-size: 12.5px; color: #63666c; }
  .linha { display: flex; gap: 18px; flex-wrap: wrap; align-items: center; margin: 12px 0 4px; }
  .linha label { display: flex; gap: 6px; align-items: center; font-size: 14px; }
  .linha input { width: 18px; height: 18px; accent-color: #1c7ed6; }
  button { font: inherit; font-weight: 600; border: 0; border-radius: 8px;
           padding: 11px 18px; cursor: pointer; background: #1c7ed6; color: #fff; }
  button.sec { background: #e7e7e7; color: #1c1d20; font-weight: 500; padding: 8px 12px; }
  button:disabled { opacity: .55; cursor: default; }
  #estado { font-size: 14px; margin-top: 10px; min-height: 20px; }
  #estado.erro { color: #c92a2a; }
  .grade { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  @media (max-width: 520px) { .grade { grid-template-columns: 1fr; } }
  .card { background: #fff; border: 1px solid #ddd; border-radius: 10px; overflow: hidden; }
  .card img { display: block; width: 100%; background: #efefef; }
  .card .rodape { padding: 8px 10px; display: flex; justify-content: space-between;
                  align-items: center; gap: 8px; font-size: 14px; }
  .card a { color: #1c7ed6; text-decoration: none; font-weight: 600; }
  .vazio { color: #63666c; font-size: 14px; }
</style>
<main>
  <h1>YS-S100L v2 — gerar peças</h1>
  <div class="sub">Marque as peças e o que gerar. STL sai de <code>openscad/</code>;
  render é a vista 3/4 (1400 × 1000). Arquivos em <code>renders/selecao/</code>.</div>

  <form class="cartao" id="form">
    <div class="pecas" id="pecas"></div>
    <div class="linha">
      <label><input type="checkbox" id="op_stl" checked> STL</label>
      <label><input type="checkbox" id="op_png" checked> imagem (render)</label>
    </div>
    <div class="linha">
      <button type="submit" id="bt">Gerar selecionadas</button>
      <button type="button" class="sec" id="bt_todas">Marcar todas</button>
      <button type="button" class="sec" id="bt_nenhuma">Limpar</button>
    </div>
    <div id="estado"></div>
  </form>

  <div class="cartao">
    <div class="linha" style="margin-top:0">
      <strong style="font-size:15px">Geradas</strong>
      <a id="zip" href="/zip" style="margin-left:auto;font-size:14px">baixar tudo (.zip)</a>
    </div>
    <div id="grade" class="grade"></div>
  </div>
</main>
<script>
const PECAS = __PECAS__;
const elPecas = document.getElementById('pecas');
for (const [chave, nome, desc] of PECAS) {
  const l = document.createElement('label');
  l.className = 'peca';
  l.innerHTML = `<input type="checkbox" name="parte" value="${chave}">
    <span><div class="nome">${nome}</div><div class="desc">${desc}</div></span>`;
  elPecas.appendChild(l);
}
const cx = () => [...document.querySelectorAll('input[name=parte]:checked')].map(e => e.value);
document.getElementById('bt_todas').onclick = () => document.querySelectorAll('input[name=parte]').forEach(e => e.checked = true);
document.getElementById('bt_nenhuma').onclick = () => document.querySelectorAll('input[name=parte]').forEach(e => e.checked = false);

const estado = (t, erro) => { const e = document.getElementById('estado'); e.textContent = t; e.className = erro ? 'erro' : ''; };

async function atualizar() {
  const r = await fetch('/estado');
  const d = await r.json();
  const g = document.getElementById('grade');
  g.innerHTML = '';
  for (const [chave, nome] of Object.entries(d.pecas || {})) {
    const c = document.createElement('div');
    c.className = 'card';
    c.innerHTML = `${d.png[chave] ? `<img src="/arquivo/${chave}.png?t=${d.ts}" alt="${nome}" loading="lazy">` : ''}
      <div class="rodape"><span>${nome}</span><span>
        ${d.png[chave] ? `<a href="/arquivo/${chave}.png" download>imagem</a> ` : ''}
        ${d.stl[chave] ? `<a href="/arquivo/${chave}.stl" download>STL</a>` : ''}</span></div>`;
    g.appendChild(c);
  }
  if (!g.children.length) g.innerHTML = '<div class="vazio">Nada gerado ainda.</div>';
}

document.getElementById('form').onsubmit = async (ev) => {
  ev.preventDefault();
  const partes = cx();
  const stl = document.getElementById('op_stl').checked;
  const png = document.getElementById('op_png').checked;
  if (!partes.length) return estado('Marque pelo menos uma peça.', true);
  if (!stl && !png) return estado('Marque STL, imagem ou os dois.', true);
  const bt = document.getElementById('bt');
  bt.disabled = true;
  estado('Gerando ' + partes.length + ' peça(s)… pode levar até ~1 min.');
  try {
    const r = await fetch('/gerar', { method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({partes, stl, png}) });
    const d = await r.json();
    if (!r.ok || !d.ok) throw new Error(d.erro || ('HTTP ' + r.status));
    estado('Pronto: ' + d.resumo + ' (' + d.segundos.toFixed(1) + ' s).');
    await atualizar();
  } catch (e) {
    estado('Erro: ' + e.message, true);
  } finally { bt.disabled = false; }
};
atualizar();
</script>
</html>
"""


def lista_estado():
    OUT.mkdir(parents=True, exist_ok=True)
    stl, png = {}, {}
    nomes = {}
    for chave, nome, _ in PECAS:
        if (OUT / f"{chave}.stl").exists():
            stl[chave] = True
        if (OUT / f"{chave}.png").exists():
            png[chave] = True
        if chave in stl or chave in png:
            nomes[chave] = nome
    return dict(pecas=nomes, stl=stl, png=png,
                ts=int(time.time()),
                quando=datetime.fromtimestamp(
                    max([p.stat().st_mtime for p in OUT.glob("*")], default=0)
                ).strftime("%d/%m %H:%M"))


def gerar(partes, quer_stl, quer_png):
    """Exporta (OpenSCAD) e/ou renderiza só as peças pedidas. Devolve a lista
    de arquivos gravados em OUT."""
    import shutil
    import tempfile

    partes = [p for p in NOMES if p in partes]
    if not partes:
        raise ValueError("nenhuma peça válida")
    if not quer_stl and not quer_png:
        raise ValueError("marque STL, imagem ou os dois")
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="ys100-ui-"))
    try:
        jobs = []
        for p in partes:
            scad = cp.SCAD / ("tampa-v2.scad" if p == "tampa" else "case-v2.scad")
            args = [] if p == "tampa" else ["-D", f'parte="{p}"']
            jobs.append((p, scad, args, tmp / f"{p}.stl"))
        cp._rodar_openscad(jobs, paralelo=min(6, len(jobs)))

        feito = []
        for p in partes:
            if quer_stl:
                shutil.copyfile(tmp / f"{p}.stl", OUT / f"{p}.stl")
                feito.append(f"{p}.stl")
            if quer_png:
                if p == "tampa":
                    V, F = rp.tampa_montada(str(tmp / f"{p}.stl"))
                    cor = rp.COR_TAMPA
                else:
                    V, F = rp.carrega(str(tmp / f"{p}.stl"))
                    cor = rp.COR_PECA
                rp.render([(V, F, cor)], -35, 22, str(OUT / f"{p}.png"), ss=2)
                feito.append(f"{p}.png")
        return feito
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class Handler(BaseHTTPRequestHandler):
    server_version = "ys100-ui/1"

    def log_message(self, format, *args):
        sys.stderr.write("%s %s\n" % (self.address_string(), format % args))

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode()
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            html = HTML.replace("__PECAS__", json.dumps(PECAS, ensure_ascii=False))
            return self._send(200, html, "text/html; charset=utf-8")
        if u.path == "/estado":
            return self._send(200, lista_estado())
        if u.path.startswith("/arquivo/"):
            nome = os.path.basename(u.path[len("/arquivo/"):])
            if nome not in {f"{p}{(s)}" for p in NOMES for s in (".stl", ".png")}:
                return self._send(404, {"erro": "arquivo não existe"})
            arq = OUT / nome
            if not arq.exists():
                return self._send(404, {"erro": "arquivo não existe"})
            ctype = "model/stl" if nome.endswith(".stl") else "image/png"
            return self._send(200, arq.read_bytes(), ctype)
        if u.path == "/zip":
            import zipfile
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                for p, nome, _ in PECAS:
                    for ext in (".stl", ".png"):
                        arq = OUT / f"{p}{ext}"
                        if arq.exists():
                            z.write(arq, f"{nome.replace(' ', '_').lower()}{ext}")
            self.send_response(200)
            self.send_header("Content-Type", "application/zip")
            self.send_header("Content-Disposition", 'attachment; filename="ys100l-pecas.zip"')
            self.send_header("Content-Length", str(len(buf.getvalue())))
            self.end_headers()
            self.wfile.write(buf.getvalue())
            return
        return self._send(404, {"erro": "rota desconhecida"})

    def do_POST(self):
        if urlparse(self.path).path != "/gerar":
            return self._send(404, {"erro": "rota desconhecida"})
        try:
            n = int(self.headers.get("Content-Length", "0"))
            dados = json.loads(self.rfile.read(n) or b"{}")
            partes = dados.get("partes") or []
            if not isinstance(partes, list):
                raise ValueError("partes invalidas")
        except Exception as e:
            return self._send(400, {"ok": False, "erro": f"pedido inválido: {e}"})
        if not TRABALHO.acquire(timeout=1.0):
            return self._send(409, {"ok": False, "erro": "já há um trabalho em andamento"})
        try:
            t0 = time.time()
            feito = gerar(partes, bool(dados.get("stl", True)), bool(dados.get("png", True)))
            dt = time.time() - t0
            return self._send(200, {"ok": True, "arquivos": feito, "segundos": dt,
                                    "resumo": f"{len(feito)} arquivo(s)"})
        except SystemExit as e:
            return self._send(500, {"ok": False, "erro": str(e)})
        except Exception as e:
            traceback.print_exc()
            return self._send(500, {"ok": False, "erro": str(e)})
        finally:
            TRABALHO.release()


def main():
    srv = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"ys100 ui em http://{HOST}:{PORT}/  (out: {OUT})", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
