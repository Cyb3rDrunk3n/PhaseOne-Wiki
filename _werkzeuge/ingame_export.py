# -*- coding: utf-8 -*-
"""Wandelt die Wiki-Seiten (Markdown) in Daten fuer das Ingame-Wiki (F7) um.

Aufruf:  python ingame_export.py <Wiki-Ordner> <Client-root-Ordner>
Schreibt <root>/uiphaseonewikidata.py (cp1252, CRLF) fuer Python 2.7 im Client.
Reihenfolge der Seiten = Reihenfolge der Links in README.md.
"""
import os
import re
import sys
import textwrap

WIDTH = 64  # Zeichen pro Zeile im Fenster

LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def clean(text):
	text = LINK.sub(r"\1", text)
	text = text.replace("**", "").replace("`", "").replace("__", "")
	return text.strip()


def wrap(kind, text, indent=""):
	lines = textwrap.wrap(text, WIDTH - len(indent)) or [""]
	out = [(kind, indent + lines[0] if kind != "bullet" else lines[0])]
	for rest in lines[1:]:
		out.append(("cont" if kind == "bullet" else kind, rest))
	return out


def convert(md):
	out = []
	table = []

	def flush_table():
		if not table:
			return
		rows = [[clean(c) for c in r.strip().strip("|").split("|")] for r in table
		        if not re.fullmatch(r"[\s|:\-]+", r)]
		rows = [r for r in rows if any(c for c in r)]
		head = True
		for r in rows:
			if len(r) == 2:
				line = (r[0] + ": " + r[1]) if r[0] else r[1]
			else:
				line = "  |  ".join(r)
			kind = "thead" if head and len(r) > 2 else "row"
			out.extend(wrap(kind, line))
			head = False
		out.append(("space", ""))
		del table[:]

	for raw in md.splitlines():
		line = raw.rstrip()
		if line.startswith("|"):
			table.append(line)
			continue
		flush_table()
		if not line.strip():
			if out and out[-1][0] not in ("space", "h2"):
				out.append(("space", ""))
			continue
		if line.startswith("# "):
			continue  # Seitentitel steht in der Titelleiste
		if line.startswith("## ") or line.startswith("### "):
			if out and out[-1][0] != "space":
				out.append(("space", ""))
			out.append(("h2", clean(line.lstrip("#"))))
			continue
		m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
		if m:
			marker = "-" if m.group(2) in "-*" else m.group(2)
			out.extend(wrap("bullet", marker + " " + clean(m.group(3))))
			continue
		out.extend(wrap("text", clean(line)))
	flush_table()
	while out and out[-1][0] == "space":
		out.pop()
	return out


def main():
	wiki, root = sys.argv[1], sys.argv[2]
	readme = open(os.path.join(wiki, "README.md"), encoding="utf-8").read()
	pages = [("Start", "README.md")]
	for title, target in re.findall(r"^- \[([^\]]+)\]\(([^)]+\.md)\)", readme, re.M):
		pages.append((title, target))

	data = []
	for title, fn in pages:
		md = open(os.path.join(wiki, fn), encoding="utf-8").read()
		if fn == "README.md":
			md = re.sub(r"## Inhalt.*?(?=\n## |\Z)", "", md, flags=re.S)
		data.append((title, convert(md)))

	lines = [
		"# -*- coding: cp1252 -*-",
		"# Automatisch erzeugt aus dem PhaseOne-Wiki (_werkzeuge/ingame_export.py).",
		"# Nicht von Hand bearbeiten, sondern die Wiki-Seite aendern und neu exportieren.",
		"",
		"ONLINE_URL = \"https://cyb3rdrunk3n.github.io/PhaseOne-Wiki/\"",
		"",
		"PAGES = (",
	]
	for title, content in data:
		lines.append("\t(%r, (" % title)
		for kind, text in content:
			lines.append("\t\t(%r, %r)," % (kind, text))
		lines.append("\t)),")
	lines.append(")")
	text = "\r\n".join(lines) + "\r\n"
	path = os.path.join(root, "uiphaseonewikidata.py")
	open(path, "wb").write(text.encode("cp1252"))
	print("%d Seiten -> %s" % (len(data), path))


if __name__ == "__main__":
	main()
