# readwright (directory edition)

The skill text and its references only. The command-line tool the skill drives
(`scripts/rw.py` with its `rw.sh` and `rw.ps1` launchers), tests and evals live
in the full repository: https://github.com/m4bwav/readwright. The skill needs
that tool to read a file, so clone the repository (or install the plugin from
it) and run `rw.py` from there.

# readwright

![A girl reading at a lamp-lit desk while pages float up out of the book, a magnifying glass beside her](https://raw.githubusercontent.com/m4bwav/readwright/main/.github/images/banner.jpg)

An agent skill and a small command-line tool for reading text out of ebooks and documents a section at a time. The agent asks for an outline first, then only the chapters it needs, then searches, and the whole book never lands in its context.

A novel runs to 150,000 to 300,000 tokens. Converters that turn a book into text in one go are built for people or pipelines, so an agent that uses them loads the entire book to answer a question about two chapters. readwright answers the same question with a table of contents, two sections and a search.

## What it reads

With nothing but [Python 3.10 or newer](https://github.com/m4bwav/readwright/wiki/Install-Python): EPUB 2 and 3, FB2, DOCX, ODT, ODS, ODP, PPTX, XLSX, HTML and XHTML, plain text, Markdown, reStructuredText, RTF, CSV, TSV, JSON, EML, and zip archives of any of these.

With an external tool, when it is installed (readwright never installs anything; see [Optional tools](https://github.com/m4bwav/readwright/wiki/Optional-Tools)):

- PDF: `pdftotext` from poppler, or `mutool` from MuPDF. With mutool the sections follow the PDF's own outline. Agents whose Read tool takes PDF page ranges can often skip this.
- MOBI, AZW, AZW3, PRC, PDB, LIT, DjVu, CHM and other ebook formats: calibre's `ebook-convert`. KFX also needs the third-party KFX Input plugin for calibre.
- Legacy DOC, XLS and PPT: LibreOffice (`soffice`), or `antiword` for DOC.
- Anything pandoc or markitdown reads, through `--via pandoc` or `--via markitdown`. markitdown needs its extras for most formats (`markitdown[all]`).

The tools are found on PATH, and also where their installers put them when PATH doesn't say so: calibre's and LibreOffice's program folders, pandoc's and poppler's winget folders, pip's user scripts folder, Git for Windows' `mingw64\bin`, and on Windows the PATH the registry holds now, which covers a tool installed after the agent's shell started. `RW_HIDE_TOOLS=soffice,pdftotext` makes readwright ignore the named tools, to force a fallback route such as antiword for DOC.

Every route above was run on a real book (a public-domain novel converted to each format with calibre and LibreOffice) before release 0.2.0; the table is in [TESTS.md](skills/readwright/TESTS.md) and `tests/real_files.py` repeats it.

Formats are detected from the file's bytes, not its extension. DRM-protected books (Adobe ADEPT, Readium LCP, Apple FairPlay, Mobipocket, Kindle KFX) and password-protected Office files are reported as such and left alone. Nothing in a document is executed. [skills/readwright/references/formats.md](skills/readwright/references/formats.md) has the details per format.

## Commands

```
python skills/readwright/scripts/rw.py info  book.epub
python skills/readwright/scripts/rw.py toc   book.epub
python skills/readwright/scripts/rw.py read  book.epub --section 43-44
python skills/readwright/scripts/rw.py read  book.epub --title "siege" --max-chars 2000
python skills/readwright/scripts/rw.py grep  book.epub "Ravenmoor" -C 1 --max 3
python skills/readwright/scripts/rw.py rank  book.epub "frozen cable" --paras --top 3
python skills/readwright/scripts/rw.py quotes book.epub "the words you mean to quote"
python skills/readwright/scripts/rw.py facts check notes.jsonl --book book.epub
python skills/readwright/scripts/rw.py dump  book.epub --out scratch/book.txt
python skills/readwright/scripts/rw.py ocr   scan.pdf
python skills/readwright/scripts/rw.py page  book.pdf 40-42 --out-dir scratch
python skills/readwright/scripts/rw.py formats
```

- `info`: format, size, title, author, language, section count, words and approximate tokens.
- `toc`: numbered sections with titles and word counts, indented by level (`--ids` adds each section's id; `--depth 1` lists only parts and chapters with rolled-up word counts, and a bare chapter-number section is merged into the title as `Ch. N: Title`; `--group` folds the pages of a PDF with no outline into ranges by running head). EPUB titles come from the book's own navigation, DOCX and ODT titles from heading styles, HTML titles from h1 to h3, and text files from their headings or CHAPTER lines. When a converter has lost the outline (calibre's FB2 output keeps chapter titles as plain paragraphs), long or untitled sections are split at their CHAPTER lines.
- `read`: the chosen sections (`--section N`, `N-M`, `N,M`, a mix such as `61,80,189-190`, or `--title REGEX`), each under a header line with its position in the book. When a title match is a chapter's short title page, the next section comes with it; `--with-next` asks for that on any selection. Output stops at `--max-chars` (25,000 by default, under the 30,000 characters Claude Code shows of a command's output) and says how to continue. With no selector and a text over the limit, `read` refuses, exits with code 2 and prints the table of contents instead.
- `grep`: matching paragraphs with section and paragraph numbers, trimmed around the match, with `-C` paragraphs of context, `--after N` paragraphs after each hit (the code under the sentence that names it), `-i`, `-F`, `--max` and `--count`.
- `rank`: the sections, or with `--paras` the paragraphs, that fit a few topic words best. A short hit such as a heading prints the text below it too.
- `quotes`: whether each quote stands in the book, and the closest paragraph when it does not.
- `facts`: a findings file for a long read. Each finding cites a section and paragraph, a correction supersedes it, and `facts check` holds the quotes against the book (exit 3 when one is wrong).
- `note`, `terms`, `image`: the endnote behind a marker, the words of a glossary, and a picture written to a file.
- `dump`: the whole text to a file with section markers, so an agent can use its own search tools on it. Dump writes to stdout only for texts under 25,000 characters.
- `ocr`: a scan read once, so that the other commands have text. It takes Unlimited-OCR-2 or PaddleOCR when you set them up, else the OCR of Windows, or tesseract.
- `page`: PDF pages rendered to PNG files with mutool or pdftoppm (`--dpi`, default 60), to look at plates, tables or a doubtful text layer.
- `formats`: what is built in and which external tools this machine has.

`info`, `toc`, `grep`, `rank`, `quotes`, `facts` and `formats` also take `--json`. The wiki page [Reading a book](https://github.com/m4bwav/readwright/wiki/Reading-a-Book) runs them on a small book. Output is UTF-8 with LF line endings on every platform, including Windows consoles. `scripts/rw.sh` and `scripts/rw.ps1` are launchers for macOS/Linux and Windows. Conversions through external tools are cached in the system temp folder, so a second command on the same MOBI or PDF is fast.

On a 1.3 MB EPUB novel (80 sections, 202,000 words) each command takes about 0.3 seconds on a 2026 Windows desktop. A MOBI or AZW3 takes 1.4 to 2.8 seconds the first time (calibre converts it) and 0.23 seconds after that.

## What it saves

Measured with `tests/measure_tokens.py` on Moby-Dick (Project Gutenberg EPUB, 215,845 words, about 309,000 tokens), for the question "what happens in chapters 16 and 17". Tokens are the characters each route prints, divided by 4.

| Route | Commands | Tokens into the context |
|---|---:|---:|
| readwright: info, toc, read the two chapters, grep | 4 | 12,551 |
| Whole book printed (`epr -d`, `pandoc -t plain` or `markitdown`) | 1 | 310,000 to 317,000 |
| Whole book to a file, grep for the headings, print the range | 3 | 12,100 to 13,300 |
| By hand: list the zip, print the NCX, print the raw XHTML | 4 | 39,868 |

The saving is against printing the book (25 times less) and against reading raw XHTML (3 times less). An agent that writes the dump to a file and greps it does as well, once it gets past the contents list at the front of the book, where every chapter heading appears a first time. In the eval (TESTS.md, T-20260929-4) the default model without the skill did that kind of thing on its own: it wrote a zipfile-and-regex extractor and answered correctly for the same cost. What readwright adds there is one tested route instead of new code per book, chapter numbers mapped to sections, a refusal instead of a whole-book dump, and formats a zip trick can't open (MOBI, AZW3, KFX, PDF, DOC).

## The skill

[skills/readwright/SKILL.md](skills/readwright/SKILL.md) tells the agent when to use the tool and in what order: size the file up, read the outline, read only the needed sections, search for names, dump long books to a scratch file, and quote briefly. It triggers on requests to read, quote, summarise, search or extract text from those formats ("read chapter 14 of this book", "what does this document say about"). It stays out of images, notebooks, PDFs the agent reads well already, and writing Office files.

## Install

New to this? Start with [Getting started](https://github.com/m4bwav/readwright/wiki/Getting-Started): it walks through installing Python and the plugin, step by step per OS.

Claude Code, from a clone:

```
git clone https://github.com/m4bwav/readwright
claude plugin marketplace add ./readwright
claude plugin install readwright@readwright
```

Google Antigravity: `agy plugin install https://github.com/m4bwav/readwright`.

Other agents that read Agent Skills (`SKILL.md`): link or copy `skills/readwright` into their skills folder (`~/.claude/skills/`, `~/.agents/skills/`). The tool alone needs only Python: `python skills/readwright/scripts/rw.py --help`.

## Works with

- **[everscout](https://github.com/m4bwav/everscout)**: beats read books with readwright: the outline becomes `toc.txt`, the sections become learnings.
- **[editwright](https://github.com/m4bwav/editwright)**: editwright cannot read PDFs or EPUBs itself. It tells you to extract the text with `rw.py read FILE --out text.md` first, then suggests edits on that.
- **[tokenwright](https://github.com/m4bwav/tokenwright)**: tokenwright's rule for big documents is to read the outline first, use readwright for books and PDFs, then read only the part that fits.
- **[cinewright](https://github.com/m4bwav/cinewright)**: cinewright reads source books and long scripts through readwright before planning shots.
- **[fractalwright](https://github.com/m4bwav/fractalwright)**: fractalwright reads fractal books and papers through readwright, a section at a time.

## Tests

`python tests/test_rw.py` runs the unit tests. They build every fixture (EPUB, DOCX, ODT, FB2, RTF, HTML, EML, zip and more) from invented text at test time, so no book or document is stored in the repository. The route tests convert those fixtures with each external tool that is installed and skip the rest; the CI job `routes` installs the free tools on Linux and runs them all. `python tests/real_files.py` downloads Pride and Prejudice from Project Gutenberg, builds every format with calibre and LibreOffice, and checks each route on it; `python tests/measure_tokens.py` makes the table above. The eval suite in `evals/` (trigger prompts, decoys, and cases proven by the `rw.py` calls in the trace) runs with `claude plugin eval`; the latest results are in [TESTS.md](skills/readwright/TESTS.md).

## Privacy

readwright runs on your machine and sends nothing anywhere. `rw.py` uses only the Python standard library and makes no network connections. It reads the file you name, prints text to the agent, and writes a file only when asked to (`dump`, `--out`). For PDF, MOBI, AZW3, KFX and old Office files it runs converters you installed yourself (poppler, MuPDF, calibre, LibreOffice, antiword, pandoc, markitdown, and for scans an OCR engine) as local programs and gives them the file path. Their output is cached under the system temp folder so the next command is fast; OCR text is kept in `.readwright/ocr` in your home folder. It reads no credentials. The environment variables it reads are its own settings (`RW_MAX_MB`, `RW_PATH_ONLY`, `RW_HIDE_TOOLS`, `RW_KEEP_FOOTERS`, `READWRIGHT_OCR_DIR` and the three that name an OCR engine, `READWRIGHT_PADDLE_PYTHON`, `READWRIGHT_UNLIMITED_PYTHON`, `READWRIGHT_UNLIMITED_MODEL`) and the standard install folders it searches for those converters.

The only network use is in the developer tests, never in the skill: `tests/real_files.py`, `tests/measure_tokens.py` and the `action-2` eval fixture download public-domain books from Project Gutenberg when you run them. What you read with readwright goes into your agent's context, so it reaches whatever model provider your agent already uses, as any file the agent opens would.

## Credits

[epr](https://github.com/wustho/epr) by wustho (MIT) is a good terminal EPUB reader for people, and `epr -d` dumps a whole book as text. That dump, sent into an agent's context, is the problem readwright was written to avoid. Its successor is [epy](https://github.com/wustho/epy). readwright shares no code with either.

## Evergreen

The skill keeps its research current on a schedule (tier moderate, every 30 days to start): the EPUB specs, the converters it calls (calibre, poppler, MuPDF, LibreOffice, pandoc, markitdown), DRM markers and other tools for agents are re-checked from primary sources. Every change is logged with its reason in [CHANGELOG.md](skills/readwright/CHANGELOG.md). The research is in [RESEARCH.md](skills/readwright/RESEARCH.md) and the lessons from real use in [LEARNINGS.md](skills/readwright/LEARNINGS.md).

## Licence

MIT, see [LICENSE](LICENSE). Semantic versions; tags `vX.Y.Z`.
