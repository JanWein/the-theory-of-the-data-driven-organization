# The Theory of the Data-Driven Organization

*How Data Creates Value Across Decisions, Domains, and Technical Layers*

**Jan-Hendrik Weinert** · Model-based edition, December 2026

This English-language textbook develops a common economic model of information, authority, incentives, and costs across 52 chapters. Its recurring Ufer Mutual example connects individual decisions to data management, shared services, Data Mesh, and AI. The book contains 156 chapter exercises with solutions and four worked review problems.

## Read and explore

- [Companion site and interactive model](https://janwein.github.io/the-theory-of-the-data-driven-organization/)
- [The 168-page book PDF](docs/book/the-theory-of-the-data-driven-organization-model.pdf)
- [Editable manuscript](Manuscript/Model_Manuscript.md) and [individual chapters](Chapters/Model/)
- [Common notation and assumptions](Outlines/Model/Model_Contract.md) and [chapter outline](Outlines/Model/Master_Outline.md)
- [Worked solutions and review problems](Appendices/Model/) and [offline labs](Lab/)
- [Editorial design audit](Research/Model/Design_Audit.md) and [verification](Research/Model/Verification.md)

## Rebuild and check

Run `python -B tools/build_model_book.py` from the repository root to assemble the editable manuscript and the site’s PDF. The build uses Pandoc or Quarto, XeLaTeX, and Latin Modern fonts. The vector figures are included. Run `python -B tools/check_model_book.py --pdf` to check the book and its numerical and offline examples. The PDF checks also use Poppler.

The companion site is served from `docs/`. To preview it locally, run `python -m http.server 8000 --directory docs` and open [localhost:8000](http://localhost:8000). The site needs no dependencies or API keys. Run `node --test tests/model.test.mjs` to check the calculator.

[Jan-Hendrik Weinert](https://janweinert.com/#buecher) · [The Theory of Insurance](https://theory-of-insurance.janweinert.com/)
