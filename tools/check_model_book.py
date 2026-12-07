from __future__ import annotations

import math
import re
import subprocess
import sys
from pathlib import Path

from build_book import ROOT, assemble, read
from build_model_book import EDITION, MODEL_PDF, WORK, load_json, references_for
from check_labs import durable_lab, lab


WORDS = re.compile(r"\b[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[-'][A-Za-zÀ-ÖØ-öø-ÿ]+)*\b")
PROBLEMS = re.compile(r"(?m)^\*\*(\d+\.[1-3])\.\*\*")


def check_structure() -> None:
    book = load_json(EDITION)
    paths = [item for part in book["parts"] for item in part["chapters"]]
    all_solutions = "\n\n".join(map(read, book["solutions"]))
    content = assemble(book, latex_parts=False)
    expected_ids = [f"{i}.{j}" for i in range(1, 53) for j in (1, 2, 3)]
    assert len(book["parts"]) == 8 and len(paths) == len(set(paths)) == 52
    assert {ROOT / path for path in paths} == set((ROOT / "Chapters" / "Model").glob("*.md"))
    assert PROBLEMS.findall(all_solutions) == expected_ids
    equations, chapter_words = 0, 0
    for i, path in enumerate(paths, 1):
        chapter = read(path)
        basename = Path(path).name
        assert basename.startswith(f"{i:02d}-")
        assert chapter.count("\n## Exercises\n") == 1
        assert PROBLEMS.findall(chapter) == [f"{i}.{j}" for j in (1, 2, 3)]
        assert chapter.count("$$") % 2 == 0 and chapter.count("$$") >= 2, path
        assert chapter.startswith("# ")
        title = chapter.splitlines()[0][2:].split(" {#")[0]
        outline = read(f"Outlines/Model/Chapter_Outlines/{basename}")
        assert outline.splitlines()[0] == f"# {i}. {title}"
        equations += chapter.count("$$") // 2
        chapter_words += len(WORDS.findall(chapter))
    anchors = re.findall(r"\{[^{}\n]*?#([a-z][a-z0-9-]+)\}", content)
    links = set(re.findall(r"\]\(#([a-z][a-z0-9-]+)\)", content))
    assert len(anchors) == len(set(anchors))
    assert links <= set(anchors), links - set(anchors)
    by_slug = {Path(path).stem[3:]: number for number, path in enumerate(paths, 1)}
    for number, slug in re.findall(r"\[(?:Chapter )?(\d+)\]\(#ch-([a-z0-9-]+)\)", content):
        assert int(number) == by_slug[slug], f"Stale chapter number for {slug}"
    figures = re.findall(r"\]\(Figures/([^)]+)\.png\)", content)
    assert len(figures) == len(set(figures)) == 14
    for stem in figures:
        assert (ROOT / "Figures" / f"{stem}.png").is_file()
        assert (ROOT / "Figures" / "print" / f"{stem}.pdf").is_file()
    assert not re.search(r"\[(?:NEED RESEARCH|TBD|TODO)\]|turn\d+(?:search|view)", content)
    assert len(re.findall(r"^## [1-4]\. ", read("Appendices/Model/Review-Problems.md"), re.M)) == 4
    citations = references_for(book)
    print(f"8 parts, 52 chapters, {equations} display equations in chapters, 156 paired exercises, "
          f"4 review problems, 14 figures, {len(citations)} references, about {chapter_words:,} chapter words.")


def equal(calculated, expected, tolerance=0.00001):
    if not math.isclose(calculated, expected, rel_tol=0, abs_tol=tolerance):
        raise AssertionError(f"Calculated {calculated}, expected {expected} +/- {tolerance}.")


def positive(p=.20, benefit=50, cost=12, true_rate=.80, false_rate=.10):
    return p * true_rate * (benefit - cost) - (1 - p) * false_rate * cost


def test_values() -> None:
    # Benchmark and evidence, Chapters 1–8.
    equal(positive(), 5.12)
    equal(positive(true_rate=.65, false_rate=.15), 3.50)
    equal(.096 * 38 - .064 * 12 + .08 * 38 - .16 * 12, 4)
    equal(20000 + 9000 - 23000 - 2000, 4000)
    equal(1200 * 28 + 600 * (50 * (8 / 15) - 12), 42400)
    equal(.8 * (.16 * 28 - .24 * 12) - 1.10, .18)
    equal((.30 - .15) / (.75 - .15) * .75 * 50 - .30 * 12, 5.775)
    equal((.76 - .52) / (1 - .52), .5)
    equal(.24 * ((.40 - .28) * 200 - 12) - .8, 2.08)
    equal(.12 / (.8 - .1), .1714285714)
    equal(.7 * .4 * (.14 * 200 - 12), 4.48)
    volumes = (5000, 10000, 10000)
    discounted_cases = sum(n / 1.08**t for t, n in enumerate(volumes, 1))
    annuity = sum(1 / 1.08**t for t in (1, 2, 3))
    equal((30000 + .8 * discounted_cases + 12000 * annuity) / (5.12 * discounted_cases),
          .71910202)
    equal((.8 * 5.12 - .8) * discounted_cases - 12000 * annuity - 30000, 8756.694, .001)

    # Organization and the producer, Chapters 9–16.
    equal(.9 * 5.12 - .7 - .7 * 5.12, .324)
    equal((math.exp(-1) - math.exp(-2)) * 51200 - 10000, 1906.262, .03)
    equal(.2 * .08 + .8 * .30 - (.9 * .10 + .1 * .40), .126)
    equal(.7 * (3000 / (.7 - .3)), 5250)
    equal(10000 * (.8 - .6) * (5.60 - 5.12), 960)
    equal((.03 + .97 * .05**2 - (.03 + .97 * .05)**2) * 60000 - 1200, 375.765)
    equal(10000 * .8 * 12 * (.16 - .10) - 1000 + 3500 - 6000, 2260)
    equal(.8 * 5.12 + .2 * .24 * (50 * .2 - 12), 4.00)

    # Data management and engineering, Chapters 17–27.
    equal(10000 * (.8 - .6) * .8 * .9 * 5.12 - 6000, 1372.8)
    equal(11000 / (.20 * 5.12), 10742.1875)
    equal((.20 * 5.12 - 5000 / 8000) / 7.12, .05604)
    equal(10000 * .25 * 5.12 - 2800 + 1000 - 8000 - 4000, -1000)
    equal(5 * (5000 * .05 * 5.12 + 14000 - 5000) - 50000, 1400)
    equal(2600 / (1000 * (60 - 64 / 3)), .067241379)
    equal((80 + 120) * 3, 600)
    equal(10000 * (.8 * 5.12 - .95 * 4.2) - 2000, -940)
    dates = (.72, .9, .96)
    benefit_at_date = [positive(benefit=b) for b in (50, 44, 34)]
    equal(sum((q - prior) * g for q, prior, g in
              zip(dates, (0, *dates[:-1]), benefit_at_date, strict=True)), 4.5888)
    equal(.9 * .95 * 8000 - .10 * .2 * 40000 - 1200, 4840)
    equal(12000 / (.18 * 5.12 + .45 - .30), 11198.2083, .0001)

    # Institution, authority and AI, Chapters 28–42.
    equal(6 * (5000 * (.85 * positive(false_rate=.08) - .7 * positive()) / 1000
               + 14 - 13) + 15 * (1.4 - .8) - (80 - 45), 7.936)
    equal(800 / 1800, 4 / 9)
    equal((.8 - .8 * (1 - .125)) * 51200, 5120)
    group_a = 50 * (.25 * .70) / (.25 * .70 + .75 * .20) - 12
    group_b = 50 * (.10 * .70) / (.10 * .70 + .90 * .20) - 12
    equal(600 * group_a + 400 * group_b, 9753.846, .001)
    equal(positive(true_rate=.8 * .8 + .2 * .2, false_rate=.8 * .1 + .2 * .9), 2.672)
    equal(4 * 80 * (3 - 1) * 5.12 - 2600, 676.8)
    equal(.08 * .75 * (650000 - 120000) / 1.05 - 30000, 285.7143, .0001)
    equal(sum(max(0, p * 50 - 12) for p in (.10, .20, .30, .55)) / 4, 4.625)
    equal(positive(p=.10) - 2, -.04)
    equal(.7 * 5.12 - 2.9, .684)
    equal(.9 * (.85 - .8) * 51200, 2304)
    disagreements = [38] * 6 + [-12] * 12 + [-38] * 2 + [12] * 2 + [0] * 178
    equal(sum(disagreements) / len(disagreements), .16)
    equal(sum((v - .16)**2 for v in disagreements) / 199, 68.155176, .0001)
    equal(2000 * (.75 - .3) * 5.12 - 3800, 808)
    equal(2400 * .05 * (.6 - .01) * (12 + 30) - 2200 - 500, 273.6)
    equal(.7 * 12 * .5 - .3 * 38 * .05 - 2, 1.63)

    # Applications and return to the common model, Chapters 43–52 and review.
    equal(.5 * (.65 * 24 - 10) - (.45 * 24 - 10), 2)
    equal(3000 * .70 * .40 * ((40 + 15) * .4 - 15), 5880)
    equal(.75 * (.5 * (.5 * 40000 - 8000) - (.3 * 40000 - 8000)) - 1100, 400)
    equal((184 - 156) * 25 - 900, -200)
    equal(300 * (.05 * 100 - 3) + 700 * (.15 * 100 - 3), 9000)
    equal(positive(p=.4, benefit=1080, cost=250) - (.4 * 1080 - 250), 68.6)
    equal(.5 * 1200 * 2 * .50 - .5 * 100 * 4 * 1.10 - 200, 180)
    equal(sum(x * w for x, w in zip((130, 180, 310), (.45, .35, .2), strict=True)), 183.5)
    equal((.20 - .06) * 150000 - 2 * (7000 + 2000), 3000)
    model_mesh = 10000 * .92 * positive(benefit=36, false_rate=.08) - 22000
    model_ai = positive(benefit=36, true_rate=.9, false_rate=.08) / (.2 * .9 + .8 * .08)
    equal(model_mesh, 6262.4)
    equal(2100 * model_ai - 25500, 5070.491803)
    equal((model_mesh + 25500) / model_ai, 2181.876577)
    equal(2200 * model_ai - 25500, 6526.229508)
    equal((.20 * 51200 - 1800 - 4000) - 2000, 2440)
    equal((.032425 - .0785**2) * 60000 - 1400, 175.765)
    equal((300 - 2000 * .55 * .24) * (5.12 / .24) - 1700, -932)
    equal((2200 * model_ai - 25500 - model_mesh) * (1 / 1.08 + 1 / 1.08**2) - 400,
          70.477, .02)
    print("Independently recomputed at least one result in each chapter and all four review problems.")


def inspect_pdf():
    result = subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(MODEL_PDF), "-"],
        capture_output=True, check=True, encoding="utf-8", timeout=60,
    )
    pages = result.stdout.split("\f")
    if not pages[-1].strip():
        pages.pop()
    assert all(page.strip() for page in pages)
    openings = re.findall(r"(?m)^\s*CHAPTER\s+(\d+)\s*$", result.stdout, flags=re.IGNORECASE)
    assert list(map(int, openings)) == list(range(1, 53)), openings
    assert len(re.findall(r"(?m)^\s*Figure \d+(?:[.:]|\s)", result.stdout)) == 14
    assert "Review Problems and Worked Comparisons" in " ".join(result.stdout.split())
    log_path = WORK / "xelatex-3.txt"
    if log_path.is_file():
        log = log_path.read_text(encoding="utf-8")
        faults = re.findall(r"(?im)^.*(?:Overfull|Missing character|undefined|destination with the same).*$", log)
        assert not faults, faults
    print(f"PDF text: {len(pages)} populated pages, 52 chapter openings and 14 figure captions.")


if __name__ == "__main__":
    check_structure()
    test_values()
    lab()
    durable_lab()
    if "--pdf" in sys.argv:
        inspect_pdf()
