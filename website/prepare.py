#!/usr/bin/env python3
"""Monta build/docs, a pasta que o Zensical publica, a partir dos Markdown do repositório.

Os arquivos-fonte continuam onde estão e nunca são alterados: o GitHub segue lendo o
repositório como sempre. Este script existe porque o Zensical não aceita docs_dir = "."
e não roda hooks. Ele copia os arquivos versionados e ajusta o que o GitHub entende e o
Python-Markdown não:

  - listas aninhadas com 2 espaços passam a ter 4;
  - alertas do GitHub (> [!NOTE]) viram admonitions com título em português;
  - <details> recebe o atributo markdown, para o conteúdo ser lido como Markdown;
  - arquivos sem extensão (LICENSE, templates/gitattributes-*) ganham uma página;
  - README.md ganha o layout da página inicial (hero, seções, contagens do catálogo);
  - em recursos/*.md cada referência vira um cartão.

Uso (só biblioteca padrão; Python 3.9+):
  python3 website/prepare.py            monta build/docs
  python3 website/prepare.py --serve    monta, abre a prévia do Zensical e refaz a cada arquivo salvo
"""

from __future__ import annotations

import html
import json
import posixpath
import re
import shutil
import signal
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "docs"
SITE_ASSETS = ROOT / "website" / "assets"
REPO_URL = "https://github.com/rafaelcoelhox/awesome-ai-gamedev"

# O que serve ao repositório e não ao leitor do site.
SKIP_FILES = {"CLAUDE.md", "zensical.toml", ".gitignore"}
SKIP_DIRS = (".github/", "website/", "build/")

# Botões do hero da página inicial. Os destinos são arquivos .md (o Zensical valida e
# reescreve) ou âncoras da própria página.
HERO_ACTIONS = [
    ("Começar a trilha", "trilha/fase-1-fundacao/01-escopo-e-gdd.md", "md-button md-button--primary"),
    ("Explorar o catálogo", "#catalogo-por-assunto", "md-button"),
]
HERO_CARDS = 2  # fichas reais do catálogo mostradas ao lado do título

ALERTS = {
    "NOTE": ("note", "Nota"),
    "TIP": ("tip", "Dica"),
    "IMPORTANT": ("info", "Importante"),
    "WARNING": ("warning", "Atenção"),
    "CAUTION": ("danger", "Cuidado"),
}

FENCE_RE = re.compile(r"^( *)(`{3,}|~{3,})(.*)$")
ALERT_RE = re.compile(r"^( *)> ?\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$")
DETAILS_RE = re.compile(r"<details(?![^>]*\bmarkdown\b)([^>]*)>")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
STATS_RE = re.compile(r"^\*\*(.+?)\*\*\s*(.*)$")
STAT_RE = re.compile(r"^(\d+)\s+(.+?)\.?$")
LINKROW_PART_RE = re.compile(r"^\[[^\]]+\]\([^)]+\)$")
MODULE_LINK_RE = re.compile(r"\[Módulo (\d+) · ([^\]]+)\]")
PHASE_RE = re.compile(r"^(Fase \d+) · (.+)$")


def warn(msg: str) -> None:
    print(f"prepare: aviso: {msg}", file=sys.stderr)


def source_files() -> list[str]:
    """Arquivos versionados e os novos ainda não ignorados pelo .gitignore."""
    try:
        out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                             cwd=ROOT, capture_output=True, check=True)
        files = [f for f in out.stdout.decode("utf-8").split("\0") if f]
    except (OSError, subprocess.CalledProcessError):
        files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                 if p.is_file() and ".git" not in p.parts]
    return sorted(f for f in files
                  if f not in SKIP_FILES and not f.startswith(SKIP_DIRS) and (ROOT / f).is_file())


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


def strip_emoji(text: str) -> str:
    return re.sub(r"^[^\w\[]+\s*", "", text)


# ---------------------------------------------------------------- Markdown do GitHub

def rewrite_links(line: str, src: str, extless: set[str]) -> str:
    """Aponta links para arquivos sem extensão à página gerada para eles."""
    def fix(m: re.Match) -> str:
        target = m.group(1)
        if re.match(r"^[a-z][a-z0-9+.-]*:|^#|^/", target):
            return m.group(0)
        path, _, frag = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(src), path))
        if resolved in extless:
            return f"]({path}.md{'#' + frag if frag else ''})"
        return m.group(0)
    return LINK_RE.sub(fix, line)


def adapt_markdown(text: str, src: str, extless: set[str]) -> str:
    lines = text.split("\n")
    out: list[str] = []
    fence = None  # (caractere, comprimento, recuo)
    i = 0
    while i < len(lines):
        line = lines[i]
        m = FENCE_RE.match(line)
        if fence:
            out.append(" " * fence[2] + line if fence[2] and line.strip() else line)
            if m and m.group(2)[0] == fence[0] and len(m.group(2)) >= fence[1] and not m.group(3).strip():
                fence = None
            i += 1
            continue
        if m:
            fence = (m.group(2)[0], len(m.group(2)), len(m.group(1)))
            out.append(" " * len(m.group(1)) + line)
            i += 1
            continue
        alert = ALERT_RE.match(line)
        if alert:
            kind, title = ALERTS[alert.group(2)]
            pad = " " * (2 * len(alert.group(1)))
            if out and out[-1].strip():
                out.append("")
            out.append(f'{pad}!!! {kind} "{title}"')
            i += 1
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                body = re.sub(r"^\s*> ?", "", lines[i])
                out.append(rewrite_links(pad + "    " + body, src, extless) if body.strip() else "")
                i += 1
            out.append("")
            continue
        line = DETAILS_RE.sub(r"<details markdown\1>", line)
        indent = len(line) - len(line.lstrip(" "))
        if indent:
            line = " " * indent + line  # 2 espaços por nível (GitHub) -> 4 (Python-Markdown)
        out.append(rewrite_links(line, src, extless))
        i += 1
    return "\n".join(out)


def text_file_page(path: str, content: str) -> str:
    name = posixpath.basename(path)
    source = f"{REPO_URL}/blob/main/{path}"
    front = f"---\nedit_url: {REPO_URL}/edit/main/{path}\n---\n\n"  # o botão Editar abre o arquivo real
    if path == "LICENSE":
        return (f"{front}# Licença\n\nTexto integral do arquivo [`LICENSE`]({source}) do repositório.\n\n"
                f'<pre class="raw-text">{html.escape(content.rstrip())}</pre>\n')
    intro = f"Arquivo [`{path}`]({source}) do repositório."
    if name.startswith("gitattributes-"):
        intro += " Copie o conteúdo para um arquivo `.gitattributes` na raiz do seu projeto."
    return f"{front}# {name}\n\n{intro}\n\n```text\n{content.rstrip()}\n```\n"


# ---------------------------------------------------------------- seções

def split_sections(lines: list[str], level: int):
    prefix = "#" * level + " "
    head: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    in_fence = False
    for line in lines:
        if FENCE_RE.match(line):
            in_fence = not in_fence
        if not in_fence and line.startswith(prefix):
            sections.append((line[len(prefix):].strip(), []))
            continue
        (sections[-1][1] if sections else head).append(line)
    return head, sections


def blocks(lines: list[str]) -> list[list[str]]:
    out, cur = [], []
    for line in lines:
        if line.strip():
            cur.append(line)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def trim(lines: list[str]) -> list[str]:
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def wrap(tag: str, cls: str, body: list[str]) -> list[str]:
    return [f'<{tag} class="{cls}" markdown>', "", *trim(body), "", f"</{tag}>", ""]


# ---------------------------------------------------------------- recursos/*.md

def wrap_references(text: str) -> str:
    head, sections = split_sections(text.split("\n"), 2)
    out = trim(head) + [""]
    for title, body in sections:
        out += wrap("article", "ref", [f"## {title}", "", *body])
    return "\n".join(out)


# ---------------------------------------------------------------- página inicial

def hero_cards(catalog: list[dict]) -> str:
    """As fichas mais bem verificadas do catálogo, uma por categoria."""
    picked, seen = [], set()
    for r in catalog:
        cat = r["categorias"][0]
        if r["verificacao"].startswith("Localizado") and cat not in seen:
            picked.append(r)
            seen.add(cat)
        if len(picked) == HERO_CARDS:
            break
    cards = []
    for r in picked:
        e = html.escape
        cat = r["categorias"][0]
        href = f"recursos/{cat}/#{slugify(r['titulo'])}"
        status = r["verificacao"].split(";")[0]
        cards.append(
            f'<a class="ref-card" href="{href}">'
            f'<span class="ref-card__meta">{e(r["formato"])} · {e(r["idioma"])}</span>'
            f'<span class="ref-card__title">{e(r["titulo"])}</span>'
            f'<span class="ref-card__note">{e(r["nota"])}</span>'
            f'<span class="ref-card__facts">'
            f'<span><span class="ref-card__label">Recência</span>{e(r["recencia"])}</span>'
            f'<span><span class="ref-card__label">Licença</span>{e(r["acesso_licenca"])}</span>'
            f'</span>'
            f'<span class="ref-card__status">{e(status)}</span>'
            f'</a>')
    return '<div class="home-hero__visual">' + "".join(cards) + "</div>"


def linkrows(body: list[str]) -> list[str]:
    """Um parágrafo de links separados por ' · ' vira uma fileira de links."""
    out = []
    for line in body:
        parts = [p.strip().rstrip(".") for p in line.strip().split(" · ")]
        if len(parts) > 1 and all(LINKROW_PART_RE.match(p) for p in parts):
            out += wrap("div", "home-linkrow", [f"- {p}" for p in parts])
        else:
            out.append(line)
    return out


def build_home(text: str, catalog: list[dict], counts: dict[str, int]) -> str:
    head, sections = split_sections(text.split("\n"), 2)
    h1 = lead = quote = stats = None
    rest: list[list[str]] = []
    for b in blocks(head):
        first = b[0]
        if first.startswith("# ") and h1 is None:
            h1 = first[2:].strip()
        elif first.startswith(">") and quote is None:
            quote = " ".join(re.sub(r"^>\s?", "", line) for line in b).strip()
        elif STATS_RE.match(first) and re.search(r"\d", first) and stats is None:
            stats = first
        elif lead is None and not first.startswith(("#", ">", "-", "<")):
            lead = " ".join(b)
        else:
            rest.append(b)

    # hero: título, texto de abertura, botões, números do catálogo e fichas reais
    name, _, sub = (h1 or "Awesome AI GameDev").partition(" · ")
    title = name if not sub else (
        f'{name}<span class="md-visually-hidden"> · </span>'
        f' <span class="home-hero__sub">{sub}</span>')
    copy = [f"# {title}", "", lead or "", ""]
    copy += ["<p class=\"home-hero__actions\" markdown>",
             " ".join(f"[{label}]({href}){{ .{cls.replace(' ', ' .')} }}" for label, href, cls in HERO_ACTIONS),
             "</p>", ""]
    if stats:
        m = STATS_RE.match(stats)
        items = [STAT_RE.match(p.strip()) for p in m.group(1).split(" · ")]
        if all(items):
            copy.append('<dl class="home-stats">' + "".join(
                f"<div><dt>{i.group(1)}</dt><dd>{html.escape(i.group(2))}</dd></div>" for i in items) + "</dl>")
            if m.group(2):
                copy += ["", f'<p class="home-hero__edition">{html.escape(m.group(2))}</p>']
            check_stats(items, catalog, counts)
        else:
            copy += ["", stats]
    out = ['<section class="home-hero" markdown>',
           *wrap("div", "home-hero__copy", copy),
           hero_cards(catalog), "", "</section>", ""]
    if quote:
        first, sep, rest_of_quote = quote.partition(". ")
        statement = html.escape(first + sep.strip())
        if rest_of_quote:
            statement += f" <span>{html.escape(rest_of_quote)}</span>"
        out += [f'<p class="home-statement">{statement}</p>', ""]
    for b in rest:
        out += b + [""]

    # seções do README, na ordem em que aparecem
    for heading, body in sections:
        heading = strip_emoji(heading)
        body = [line for line in body if line.strip() not in ("---", "***", "___")]
        body = linkrows(body)
        body = [add_count(line, counts) for line in body]
        body = [re.sub(r"^- \*\*(.+?):\*\*", r"- **\1**", line) for line in body]  # rótulo do cartão
        sub_head, phases = split_sections(body, 3)
        if phases:
            grid: list[str] = []
            for phase, items in phases:
                pm = PHASE_RE.match(phase)
                phase_title = (f'<span class="home-phase__n">{pm.group(1)}</span> {pm.group(2)}'
                               if pm else phase)
                items = [MODULE_LINK_RE.sub(r'[<span class="home-num">\1</span> \2]', line) for line in items]
                grid += wrap("div", "home-phase", [f"### {phase_title}", "", *items])
            body = sub_head + [""] + wrap("div", "home-phases", grid)
        out += wrap("section", f"home-section home-section--{slugify(heading)}",
                    [f"## {heading}", "", *body])
    front = "---\ntemplate: home.html\nhide:\n  - navigation\n  - toc\n  - path\n  - footer\n---\n\n"
    return front + "\n".join(out)


def add_count(line: str, counts: dict[str, int]) -> str:
    m = re.match(r"^- \[[^\]]+\]\(recursos/([\w-]+)\.md\)\s*$", line)
    if not m or m.group(1) not in counts:
        return line
    n = counts[m.group(1)]
    return f'{line} <span class="home-count">{n} {"referência" if n == 1 else "referências"}</span>'


def check_stats(items, catalog, counts) -> None:
    said = {i.group(2).split()[0]: int(i.group(1)) for i in items}
    if "referências" in said and said["referências"] != len(catalog):
        warn(f"README diz {said['referências']} referências; catalogo.json tem {len(catalog)}")
    if "categorias" in said and said["categorias"] != len(counts):
        warn(f"README diz {said['categorias']} categorias; catalogo.json tem {len(counts)}")


# ---------------------------------------------------------------- montagem

def build() -> dict[str, bytes]:
    """Tudo o que vai para build/docs, como {caminho relativo: conteúdo}."""
    files = source_files()
    catalog = json.loads((ROOT / "catalogo.json").read_text(encoding="utf-8"))
    counts: dict[str, int] = {}
    for r in catalog:
        for c in r["categorias"]:
            counts[c] = counts.get(c, 0) + 1
    snapshot = ROOT / "skills/gamedev-tutor/assets/catalogo.snapshot.json"
    if snapshot.exists() and snapshot.read_bytes() != (ROOT / "catalogo.json").read_bytes():
        warn("skills/gamedev-tutor/assets/catalogo.snapshot.json difere de catalogo.json")

    extless = {f for f in files if "." not in posixpath.basename(f)}
    outputs: dict[str, bytes] = {}
    for f in files:
        src = ROOT / f
        if f in extless:
            outputs[f"{f}.md"] = text_file_page(f, src.read_text(encoding="utf-8")).encode("utf-8")
        elif f.endswith(".md"):
            text = adapt_markdown(src.read_text(encoding="utf-8"), f, extless)
            if f == "README.md":
                text = build_home(text, catalog, counts)
            elif f.startswith("recursos/"):
                text = wrap_references(text)
            outputs[f] = text.encode("utf-8")
        else:
            outputs[f] = src.read_bytes()
    for p in SITE_ASSETS.rglob("*"):
        if p.is_file():
            outputs[f"assets/site/{p.relative_to(SITE_ASSETS).as_posix()}"] = p.read_bytes()
    return outputs


def sync(outputs: dict[str, bytes]) -> int:
    """Grava só o que mudou e apaga o que sobrou: a prévia do Zensical nunca vê a pasta vazia."""
    changed = 0
    for rel, data in outputs.items():
        dst = OUT / rel
        if dst.is_file() and dst.read_bytes() == data:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        changed += 1
    for p in sorted(OUT.rglob("*"), reverse=True):
        if p.is_file() and p.relative_to(OUT).as_posix() not in outputs:
            p.unlink()
            changed += 1
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    return changed


def stamps() -> dict[str, int]:
    paths = [ROOT / f for f in source_files()] + [p for p in SITE_ASSETS.rglob("*") if p.is_file()]
    return {str(p): p.stat().st_mtime_ns for p in paths if p.exists()}


def serve(args: list[str]) -> int:
    """Prévia local: roda `zensical serve` e refaz build/docs a cada arquivo salvo."""
    exe = shutil.which("zensical")
    if not exe:
        print("prepare: zensical não encontrado; instale com pip install -r website/requirements.txt",
              file=sys.stderr)
        return 1
    def stop(*_):
        raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, stop)  # encerrar o script encerra a prévia junto
    sync(build())
    proc = subprocess.Popen([exe, "serve", *args], cwd=ROOT)
    seen = stamps()
    try:
        while proc.poll() is None:
            time.sleep(1)
            now = stamps()
            if now != seen:
                seen = now
                n = sync(build())
                if n:
                    print(f"prepare: {n} arquivo(s) atualizado(s) em build/docs/", flush=True)
    except KeyboardInterrupt:
        pass
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait()
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["--serve"]:
        return serve(argv[1:])
    if argv:
        print(__doc__, file=sys.stderr)
        return 2
    outputs = build()
    sync(outputs)
    pages = sum(1 for rel in outputs if rel.endswith(".md"))
    print(f"prepare: {pages} páginas em {OUT.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
