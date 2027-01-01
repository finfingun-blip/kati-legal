"""Builds kati-legal (GitHub Pages) from src/<lang>.md: <lang>/privacy.html, terms.html, delete.html + index.html.
src/<lang>.md holds three parts split by '=== privacy', '=== terms', '=== delete'. Tiny Markdown subset:
#, ##, ###, -, 1., |tables|, **bold**, `code`, [text](link)."""
import html, os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
LANGS = [("en", "English"), ("th", "ไทย"), ("id", "Bahasa Indonesia"), ("vi", "Tiếng Việt"), ("ms", "Bahasa Melayu"),
         ("ar", "العربية"), ("es", "Español"), ("pt-BR", "Português (Brasil)")]
EMAIL = "hello.lingora@gmail.com"
DATE = sys.argv[1] if len(sys.argv) > 1 else "[date of publication]"
TERMS_DATE = sys.argv[2] if len(sys.argv) > 2 else DATE  # the terms keep their own date when only the policy changes

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r'<code dir="ltr">\1</code>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s.replace(EMAIL, f'<a dir="ltr" href="mailto:{EMAIL}">{EMAIL}</a>')

def md(text):
    out, lst, table = [], None, []
    def close():
        nonlocal lst
        if lst: out.append(f"</{lst}>"); lst = None
    def flush_table():
        if table:
            rows = [r for r in table if not re.match(r"^\|[-| ]+\|$", r)]
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cells[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in cells[1:]) + "</tbody></table>")
            table.clear()
    for line in text.split("\n"):
        line = line.rstrip()
        if line.startswith("|"): close(); table.append(line); continue
        flush_table()
        m = re.match(r"^(#{1,3}) (.*)", line)
        if m: close(); n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); continue
        m = re.match(r"^(-|\d+\.) (.*)", line)
        if m:
            kind = "ul" if m.group(1) == "-" else "ol"
            if lst != kind: close(); out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{inline(m.group(2))}</li>"); continue
        close()
        if line: out.append(f"<p>{inline(line)}</p>")
    close(); flush_table()
    return "\n".join(out)

CSS = ("body{font-family:system-ui,-apple-system,'Segoe UI','Noto Sans','Noto Sans Thai','Noto Sans Arabic',sans-serif;"
       "max-width:760px;margin:0 auto;padding:24px 18px 64px;line-height:1.65;color:#222}"
       "h1{font-size:1.6em}h2{font-size:1.25em;margin-top:1.6em}h3{font-size:1.05em}table{border-collapse:collapse;width:100%}"
       "td,th{border:1px solid #ddd;padding:6px 8px;text-align:start;vertical-align:top}nav{font-size:.9em;margin-bottom:18px}"
       "nav a{margin-inline-end:10px}code{background:#f4f4f4;padding:0 3px;border-radius:3px}a{color:#c2185b}")

def page(lang, title, body, rtl):
    nav = " ".join(f'<a href="../{c}/{{name}}" lang="{c}">{n}</a>' for c, n in LANGS)
    return (f'<!DOCTYPE html>\n<html lang="{lang}" dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>'
            f"<style>{CSS}</style></head><body><nav>{nav}</nav>\n{body}\n</body></html>\n")

def main():
    for code, _ in LANGS:
        src = os.path.join(ROOT, "src", f"{code}.md")
        if not os.path.exists(src):
            print("missing", src); continue
        parts = dict(re.findall(r"=== (\w+)\n(.*?)(?=\n=== |\Z)", open(src, encoding="utf-8").read(), re.S))
        os.makedirs(os.path.join(ROOT, code), exist_ok=True)
        for name in ("privacy", "terms", "delete"):
            text = parts[name].replace("{EMAIL}", EMAIL).replace("{DATE}", TERMS_DATE if name == "terms" else DATE)
            title = re.search(r"^# (.*)", text, re.M).group(1)
            p = page(code, title, md(text), code == "ar").replace("{name}", f"{name}.html")
            open(os.path.join(ROOT, code, f"{name}.html"), "w", encoding="utf-8", newline="\n").write(p)
    links = "".join(f'<li lang="{c}">{n}: <a href="{c}/privacy.html">Privacy</a> · <a href="{c}/terms.html">Terms</a> · '
                    f'<a href="{c}/delete.html">Delete data</a></li>' for c, n in LANGS)
    idx = page("en", "Kati legal", f"<h1>Kati</h1><ul>{links}</ul>", False).replace("<nav>", "<nav hidden>")
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8", newline="\n").write(idx)
    for name in ("privacy", "terms", "delete"):  # short links: /privacy.html -> English
        open(os.path.join(ROOT, f"{name}.html"), "w", encoding="utf-8", newline="\n").write(
            f'<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=en/{name}.html">'
            f'<link rel="canonical" href="en/{name}.html"><a href="en/{name}.html">{name}</a>\n')
    print("built")

main()
