from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "Manuscript"
OUTPUT = ROOT / "docs" / "book"
SLUG = "the-theory-of-the-data-driven-organization"

PARTS = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")


def read(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8").strip()


def downshift(text: str, levels: int) -> str:
    return re.sub(r"(?m)^(#{1,4})(?= )", lambda match: "#" * levels + match[1], text)


def assemble(book: dict, *, latex_parts: bool) -> str:
    blocks = [] if latex_parts else [f"# {book['title']}\n\n*{book['subtitle']}*"]
    for front_path in book["frontmatter"]:
        heading, rest = read(front_path).split("\n", 1)
        if latex_parts:
            blocks.extend([heading, r"\markboth{Preface}{Preface}", rest.strip()])
        else:
            blocks.extend([downshift(heading, 1), rest.strip()])
    for number, item in zip(PARTS[:len(book["parts"])], book["parts"], strict=True):
        title, summary = item["title"], item["summary"]
        if latex_parts:
            blocks.append(r"\BookPart{" + title + "}{" + summary + "}")
        else:
            blocks.append(f"## Part {number} · {title}\n\n{summary}")

        for relative_path in item["chapters"]:
            chapter_number = Path(relative_path).name[:2]
            body = read(relative_path)
            if latex_parts:
                heading = rf"\BookExercises{{{chapter_number}}}"
                if book.get("compact_exercises"):
                    prose, exercises = body.split("\n## Exercises\n", 1)
                    body = "\n\n".join((
                        prose.strip(), heading, r"\begingroup\small\interlinepenalty=10000",
                        exercises.strip(), r"\par\endgroup",
                    ))
                else:
                    body = body.replace("\n## Exercises\n", "\n" + heading + "\n")
                if Path(relative_path).stem.endswith("-metrics"):
                    body = body.replace(
                        "\n| Period | Web notices",
                        "\n\\BookTableSpace{6\\baselineskip}\n\n| Period | Web notices",
                    )
            else:
                body = body.replace(
                    "\n## Exercises\n",
                    f"\n## Exercises · [Worked solutions](#solutions-{chapter_number}) {{#exercises-{chapter_number}}}\n",
                )
            blocks.append(body if latex_parts else downshift(body, 2))

    if latex_parts:
        blocks.extend((r"\BookAppendices", r"\appendix"))
    else:
        blocks.append("## Appendices")
    solutions_heading = "# Worked Solutions {#app-solutions}"
    blocks.append(solutions_heading if latex_parts else downshift(solutions_heading, 2))
    for path in book["solutions"]:
        content = read(path)
        blocks.append(content if latex_parts else downshift(content, 2))
    for appendix in book["appendices"]:
        if latex_parts and appendix.endswith("Glossary.md"):
            blocks.append(r"\backmatter")
            heading, rest = read(appendix).split("\n", 1)
            blocks.extend([heading, r"\markboth{Glossary}{Glossary}\begingroup\small",
                           rest.strip(), r"\endgroup"])
        else:
            content = read(appendix)
            if latex_parts and book.get("compact_exercises") and appendix.endswith("Model-Atlas.md"):
                content = content.replace("\n## ", "\n\\BookTableSpace{9\\baselineskip}\n\n## ")
            blocks.append(content if latex_parts else downshift(content, 2))
    blocks.append("# References {.unnumbered #references}" if latex_parts else "## References {#references}")
    if latex_parts:
        blocks.extend([r"\markboth{References}{References}", r"\begingroup\footnotesize"])
    blocks.append("::: {#refs}\n:::")
    if latex_parts:
        blocks.append(r"\endgroup")
    return "\n\n".join(blocks) + "\n"


def require(executable: str) -> str:
    located = shutil.which(executable)
    if located is None:
        raise SystemExit(f"Missing program: {executable}")
    return located


def run_pandoc(pandoc: list[str], args: list[str], path: Path) -> None:
    result = subprocess.run(
        [*pandoc, *args], cwd=MANUSCRIPT, capture_output=True,
        encoding="utf-8", errors="replace", timeout=150,
    )
    path.write_text(result.stdout + result.stderr, encoding="utf-8")
    if result.returncode or "[WARNING]" in result.stderr:
        raise SystemExit(f"Pandoc reported an error or warning. See {path}")


def build(book: dict, *, bibliography: Path, slug: str, manuscript_name: str,
          work: Path) -> None:
    work.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    executable = shutil.which("pandoc")
    pandoc = [executable] if executable else [require("quarto"), "pandoc"]
    figures = re.compile(r"\]\(Figures/([^)]+)\)")
    readable = figures.sub(r"](../Figures/\1)", assemble(book, latex_parts=False))
    combined = MANUSCRIPT / manuscript_name
    markdown_input = work / "readable.md"
    markdown_input.write_text(readable, encoding="utf-8")
    run_pandoc(pandoc, [
        str(markdown_input), "-o", str(combined), "--from=markdown",
        "--to=markdown-citations-simple_tables-multiline_tables-grid_tables+pipe_tables",
        "--wrap=none", "--citeproc",
        f"--bibliography={bibliography}", "--metadata=link-citations:true",
        "--metadata=lang:en-US",
    ], work / "pandoc-markdown.log")

    content = assemble(book, latex_parts=True)
    content = re.sub(r"\]\(Figures/([^)]+)\.png\)", r"](Figures/print/\1.pdf)", content)
    latex_input = work / "book-body.md"
    latex_input.write_text(content, encoding="utf-8")

    tex = work / f"{slug}.tex"
    run_pandoc(pandoc, [
        str(latex_input), "-o", str(tex), "--standalone",
        "--from=markdown", "--to=latex", "--top-level-division=chapter", "--no-highlight",
        "--number-sections", "--toc", "--toc-depth=1", "--citeproc",
        f"--bibliography={bibliography}", f"--include-in-header={MANUSCRIPT / 'book-style.tex'}",
        f"--metadata=title:{book['title']}", f"--metadata=subtitle:{book['subtitle']}",
        f"--metadata=date:{book['date']}", "--metadata=lang:en-US",
        "--metadata=link-citations:true", "--variable=documentclass:book",
        "--variable=classoption:oneside,openany", "--variable=fontsize:11pt",
        "--variable=geometry:paperwidth=178mm,paperheight=254mm,left=22.5mm,right=22.5mm,top=22mm,bottom=21mm,headheight=15pt",
        "--variable=mainfont:Latin Modern Roman", "--variable=sansfont:Latin Modern Sans",
        "--variable=monofont:Latin Modern Mono", "--variable=mathfont:Latin Modern Math",
        "--variable=secnumdepth:0", "--variable=graphics:true",
    ], work / "pandoc.log")

    engine = require("xelatex")
    version = subprocess.run([engine, "--version"], capture_output=True, timeout=30)
    disable_installer = ["--disable-installer"] if b"MiKTeX" in version.stdout else []
    # Compile with the project as the current directory so vector figure paths resolve there.
    for index in range(3):
        build = subprocess.run(
            [engine, *disable_installer, "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={work}", str(tex)],
            cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace", timeout=180,
        )
        log = work / f"xelatex-{index + 1}.txt"
        log.write_text(build.stdout + build.stderr, encoding="utf-8")
        if build.returncode:
            raise SystemExit(f"XeLaTeX run {index + 1} failed. See {log}")
    destination = OUTPUT / f"{slug}.pdf"
    shutil.copyfile(work / f"{slug}.pdf", destination)
    print(destination)
