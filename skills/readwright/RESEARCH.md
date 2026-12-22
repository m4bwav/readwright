# Research: readwright

Findings that back [SKILL.md](SKILL.md), [references/formats.md](references/formats.md) and `scripts/rw.py`. Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: [MAINTENANCE.md](MAINTENANCE.md).

Topic: Reading text from ebook and document formats for AI agents: EPUB (W3C spec), MOBI/AZW/KFX, FB2, OOXML, ODF, RTF, HTML, EML, PDF text extraction; the converters readwright shells out to (calibre, poppler, MuPDF, LibreOffice, pandoc, markitdown); DRM markers; agent tools for sectioned document reading. Tier `moderate`. Last refresh 2026-09-29; next due 2026-10-29.

## Current understanding

- **Outline first, then sections, is the right shape for agents.** One outline level is enough: arXiv 2607.17598 finds one level of disclosure beats raw navigation while a second routing level never helps (R-20261103-2). Anthropic's context-engineering guidance recommends just-in-time retrieval: keep light references (here, a toc with word counts) and let the agent fetch what it needs, over loading whole documents. Whole-book dumps (`epr -d`, `pandoc -t plain`) cost 150k to 300k tokens for a novel. Confident (R-20260929-4).
- **EPUB is stable underneath.** EPUB 3.3 is a W3C Recommendation (the edition dated 13 January 2026); EPUB 3.4 is a Candidate Recommendation Draft (republished 2 November 2026 after the comment period; not yet Proposed Recommendation; charter runs to 5 February 2027) whose changes are media types (JPEG XL, AVIF, Opus), not the container. `META-INF/container.xml` names the package document; `mimetype` is the first, stored entry; the nav document has `properties="nav"`; the NCX is a legacy feature kept for EPUB 2 readers, and many books in the wild still rely on it (the smoke-test book does). Confident (R-20260929-1, R-20261103-1).
- **DRM markers are well known and cheap to check.** EPUB: `encryption.xml` entries other than font obfuscation (`http://www.idpf.org/2008/embedding`, `http://ns.adobe.com/pdf/enc#RC`), plus `rights.xml` (Adobe ADEPT) or `license.lcpl` (Readium LCP). MOBI: record 0 offset 12, encryption type 1 or 2. KFX: the `\xeaDRMION\xee` signature. Treating font obfuscation as DRM is a known bug in other tools. Confident for EPUB and MOBI. The KFX container starts `CONT` then a two-byte little-endian version, checked on a real file (R-20260929-7); KFX DRM detection is still by the `DRMION` signature alone, never seen on a real file here (R-20260929-1, R-20260929-2, R-20260929-7).
- **Converters are current and maintained** (checked 2026-12-18): calibre 9.20 (2026-12-04; 9.18 and 9.19 add editor accessibility and grammar tools, no input-format change), pandoc 3.15 (2026-12-17; 3.14 and 3.15 fix DOCX reader content loss: `customXml`, bidi and ruby runs; and an RTF `\sbasedon` infinite loop), markitdown 0.1.9 (2026-10-21, reads EPUB), poppler 26.10.0 (2026-10-04, no pdftotext change), MuPDF 1.28.5 (distro packages, 2026-10), LibreOffice 26.8 (2026-08-26, point releases unchecked). Behaviour runs below were on the 2026-09-29 versions. calibre reads KFX only with the third-party KFX Input plugin (2.34.2 works with calibre 9.15; 9.17 unchecked). winget's poppler (25.07) and mutool (1.23.0) packages lag those releases. Every route was run on real files with the versions in R-20260929-8. Confident (R-20260929-3, R-20260929-7, R-20260929-8, R-20261103-1).
- **What each converter does on real files differs from its feature list.** pandoc reads EPUB, DOCX, ODT, FB2 and RTF, and refuses PDF and the legacy Office formats. markitdown needs extras for most formats, returns RTF unchanged and takes 26 s on a 371-page PDF. calibre's FB2 and PDB writers drop the chapter outline. `mutool show outline` nests with tabs. Confident for the versions tested (R-20260929-9).
- **Tooling landscape.** Whole-file converters dominate (markitdown, docling, pandoc). Section-aware readers exist mostly as EPUB-only MCP servers (onebirdrocks/ebook-mcp, kajuberdut/epub-mcp, joshstrange/bookorbit-mcp) and an epub skill. None found covers EPUB, Office, ODF, FB2, RTF and email behind one outline-read-search interface with no dependencies, which is readwright's niche. epr (MIT) and its successor epy (GPL-3.0) are dormant human readers. Fairly confident; the tooling track should re-check each refresh (R-20260929-5).
- **The formats readwright parses itself are frozen or slow.** RTF 1.9.1 (2008, no further updates planned), FB2 2.x, ODF 1.4 (OASIS Standard 2025-12-03), OOXML. Their risk is odd files in the wild, not spec change. Confident (R-20260929-6).

## Open questions

- 2026-12-03 (harvest alla-mm-rag, awesome-llm-apps multimodal_agentic_rag, Apache-2.0): should `rw.py read` and `rw.py quotes` read cue times in `.srt`/`.vtt` subtitle files and give `hh:mm:ss` locations? Today a quote from a local transcript is placed by paragraph only; fetchwright already links YouTube transcript paragraphs by `&t=`. Build it when someone brings a local transcript.
- 2026-12-03 (harvest alla-typed-rag, awesome-llm-apps agentic_typed_rag_pydanticai, Apache-2.0): that source turns a whole answer into a refusal when any cited quote is not found verbatim. Adopted as one SKILL.md rule: a MISSING quote means the claim it backed is removed, re-supported, or stated as not in the book.

- `mutool show FILE outline` output on MuPDF 1.24 to 1.28 (1.28.5 is current): checked on 1.23.0 and 1.23.10 only (L-005).
- Whether pdftotext's new `-remove-hyphens` (poppler 26.05) should be used by default for PDFs of prose; the winget poppler (25.07) does not have it yet.
- What a DRM-protected KFX looks like on disk: the `DRMION` check has only been read in source code, never matched on a file.
- Whether KFX Input 2.34.2 still works on calibre 9.17 to 9.20.
- What the EPUB 3.4 CRD of 2026-11-02 changed, and when Proposed Recommendation is planned (still a CRD on 2026-12-18).
- Whether rw.py's RTF parser handles `\uN` followed by the `\ucN` skip count the way pandoc 3.13 now does.

## Search plan

Four tracks; every refresh runs at least one query on each (scope each to the period since the last refresh; add the year). Protocol §4 explains the tracks and how tooling, practice and testing findings are judged.

Subject (the goal and the latest thinking on reaching it):

- `site:w3.org epub 3.4` (CR to Recommendation; any change to OCF, nav or encryption); `https://www.w3.org/TR/epub-34/`
- calibre `https://calibre-ebook.com/whats-new` (input formats, ebook-convert options); `https://github.com/jgm/pandoc/releases`; `https://pypi.org/project/markitdown/`; `https://poppler.freedesktop.org/releases.html` (pdftotext options); MuPDF version from https://archlinux.org/packages/extra-staging/x86_64/mupdf/ or ArtifexSoftware/mupdf GitHub tags (no clean release-notes page); LibreOffice https://www.libreoffice.org/download/release-notes/ (`--convert-to`, headless)
- Forums: MobileRead forums (KFX Input plugin thread, https://www.mobileread.com/forums/), calibre bug tracker https://bugs.launchpad.net/calibre and GitHub kovidgoyal/calibre; staff posts are primary
- `new ebook format <year>` and `kindle kfx format change <year>` (new Kindle formats, DRM changes)
- `https://api.github.com/repos/wustho/epr` and `/wustho/epy` (archived? new release?)

Tooling (skills, plugins, MCP servers, scripts built for this subject):

- `path:SKILL.md epub OR ebook OR "read document"` on GitHub code search, sorted by recently updated; `npx skills find "epub"` and skills.sh for install counts
- `https://registry.modelcontextprotocol.io/v0/servers?search=epub` and `?search=document`; `"ebook" OR "epub" mcp server site:github.com <year>`
- Supersession sweep: does markitdown, docling or Claude Code's Read tool gain outline or section reading for EPUB or DOCX? (`markitdown epub chapters`, Claude Code changelog "Read tool" formats)
- Practitioner test on every candidate: commit in the last 90 days, issues answered, author has other work in the area, ships tests

Practice (how others use AI agents on this goal):

- `"claude code" OR codex OR cursor epub OR ebook "read" chapter <year>` on r/ClaudeAI, r/ClaudeCode, hn.algolia.com
- `site:arxiv.org long document agent progressive disclosure OR "table of contents" navigation <year>`
- `site:anthropic.com/engineering context <year>`

Testing (how work on this subject is verified, and how skills for it are tuned):

- `document text extraction benchmark <year>` (OmniDocBench, olmOCR-Bench style unit-test facts: known strings present, order kept, no header or footer junk)
- EPUBCheck releases (https://github.com/w3c/epubcheck/releases) as the fixture validator
- `path:SKILL.md epub eval OR evals` on GitHub; `claude plugin eval` docs for trigger and tool-use graders

Best sources (primary first): the W3C EPUB specs, the MobileRead wiki for MOBI and FB2, the Microsoft RTF 1.9.1 spec, OASIS ODF, the release pages of calibre, pandoc, markitdown, poppler, MuPDF and LibreOffice, the GitHub API for repository status. Noisy: SEO "best ebook converter" lists, DRM-removal forums (used only to learn what DRM looks like, never how to remove it).

## Findings log

### R-20261218-1 · 2026-12-18 · Converter point releases; EPUB 3.4 still a CRD; tooling, practice, testing quiet
- Summary: calibre 9.18 (6 Nov), 9.19 (21 Nov) and 9.20 (4 Dec): editor accessibility tool, grammar checking, KOReader sync and OPDS 2.0 in the content server, page-turn animation; no input-format change. pandoc 3.14 (12 Nov) and 3.15 (17 Dec): DOCX reader keeps `customXml`, `w:dir`/`w:bdo`/`w:ruby` content and reports skipped content; RTF reader no longer loops on cyclic `\sbasedon`; ODT `styles` extension. EPUB 3.4 has no Proposed Recommendation yet. Tooling: more EPUB-only MCP readers (mcp-ebook-read for Codex and Claude Code, donghch/mcp-epub-reader, the Rust `ebook` crate's MCP server); none spans Office, ODF, FB2, RTF and email, so the niche holds (note). Practice and testing: nothing new.
- Track: subject, tooling, practice, testing
- Sources: https://calibre-ebook.com/whats-new ; https://github.com/jgm/pandoc/releases ; https://www.w3.org/TR/epub-34/ ; https://pypi.org/project/mcp-ebook-read/ ; https://glama.ai/mcp/servers/donghch/mcp-epub-reader
- Magnitude: 0.15 (version facts in Current understanding)
- Applied: C-20261218-1

### R-20261216-1 · 2026-12-16 · Question-driven second pass over parts (arXiv:2609.06702, PARSER)
- Summary: PARSER reads a long document as parts and sends the same question to every part, then a lead reads what came back and asks follow-up questions instead of merging summaries. In the paper's frozen-reader ablation, reading 4K chunks one by one beat both 128K windows and a single reader over the whole document. Its trained lead does not carry over; the training-free half does. For readwright this fits quote hunts: after the outline-then-section pass, a second pass can put one focused question to each part and have the caller ask the next one, with no reduce step. No code now. The local route for that pass is local-delegate's `delegate.py extract` (one query per chunk, evidence lines or NONE; m4bwav/local-delegate PR #41, #42).
- Track: practice
- Sources: https://arxiv.org/abs/2609.06702, https://github.com/m4bwav/local-delegate/pull/41
- Magnitude: 0.1
- applied: note (RESEARCH.md only)

### R-20261103-2 · 2026-11-03 · Progressive disclosure: one level helps, a second does not; tooling quiet
- Summary: arXiv 2607.17598 (InfiniteBench, three harnesses, three model families): one level of disclosure beats raw navigation across many books and helps little when the harness already retrieves well; a second routing level never helps and can hurt ("buys context, not intelligence"). Supports readwright's flat toc-then-section shape. Tooling: ebook-rs (Rust crate 0.16.4) ships an EPUB-only MCP server with get_toc and validate_epub; the MCP registry adds EPUBCheck and EPUB lint/translate servers, none for sectioned multi-format reading; onebirdrocks/ebook-mcp inactive. Testing: nothing new (olmOCR-Bench still PDF-only); EPUBCheck added to the plan as a fixture validator.
- Track: practice, tooling, testing
- Sources: https://arxiv.org/abs/2607.17598, https://docs.rs/crate/ebook-rs/latest/source/docs/MCP_SERVER.md, https://registry.modelcontextprotocol.io/v0/servers?search=epub
- Magnitude: 0.3
- applied: note (RESEARCH.md only; the main file already uses one level)

### R-20261103-1 · 2026-11-03 · Converter releases and EPUB 3.4 status
- Summary: EPUB 3.4 republished as CRD 2026-11-02, not PR. calibre 9.16 (AVIF input, RTL and multi-column PDF input) and 9.17 (JPEG XL input, ODT list numbering, fixes for a PDF Input regression and invalid EPUB3 nav); no KFX mention. pandoc 3.12.1 (FODT reader, ODT fixes, RTF surrogate pairs) and 3.13 (RTF `\uNNNN` letter-drop fix, DOCX field fixes); still no PDF reader. markitdown 0.1.9 (CLI fix when stdout encoding is None; no format changes). poppler 26.10.0 (no pdftotext change). MuPDF 1.28.x (1.28.5 in Arch staging; CVEs on 1.28 line). LibreOffice not checked.
- Track: subject
- Sources: https://www.w3.org/TR/epub-34/, https://calibre-ebook.com/whats-new, https://github.com/jgm/pandoc/releases, https://pypi.org/project/markitdown/, https://poppler.freedesktop.org/releases.html, https://archlinux.org/packages/extra-staging/x86_64/mupdf/
- Magnitude: 0.2
- applied: Current understanding edited in place (no main-file change)

Newest first. One entry per material finding; a quiet refresh gets one entry saying so. `Track` is subject, tooling, practice, or testing. R-20260929-1 to R-20260929-6 came from one research pass on 2026-09-29 (about 30 searches and fetches, run by a research subagent) plus the author's reading of the specs while writing the parsers; R-20260929-7 to R-20260929-9 from running the tools on real files the same day.

### R-20260929-9 · 2026-09-29 · Converter behaviour on real files
- Summary: run on Pride and Prejudice in every format (T-20260929-3). pandoc 3.12 reads EPUB, DOCX, ODT, FB2 and RTF, and stops with "Unknown input format" on PDF, XLS and PPT (no reader for them). markitdown 0.1.8 without extras fails on DOCX, PDF and XLS with MissingDependencyException (`markitdown[docx]` and so on); with `[docx,pdf,pptx,xlsx,xls]` it reads EPUB, DOCX, PDF, XLSX and XLS, raises UnsupportedFormatException on ODT and PPT, and passes RTF through as raw RTF text. Its CLI encodes stdout with `sys.stdout.encoding` (the console code page on Windows) but writes `-o FILE` as UTF-8 (source: `markitdown/__main__.py`, `_handle_output`). On the 371-page calibre PDF it took 26 s, pdftotext 0.84 s. calibre 9.15's FB2 writer keeps one `<title>` for a whole novel; its PDB (eReader) round trip leaves four toc entries. MuPDF 1.23 prints the outline as a marker, one tab per level, the quoted title, a tab and `#page=N&zoom=...`, with CRLF on Windows. LibreOffice writes a CSV date into XLS as a date-formatted serial. antiword 0.37 refuses a document whose text stream is too small. LibreOffice's Windows `soffice.com` waits for the conversion; its bundled Python prints "Could not find platform independent libraries" on every run, harmlessly.
- Track: testing
- Sources: the tools' own output on the test files; https://github.com/microsoft/markitdown (`__main__.py`)
- Magnitude: minor (behaviour of tools already used; fixes in rw.py, no change to the approach)
- Applied: C-20260929-4 (tool_error, load_via, parse_outline, refine, xlsx_date_styles), references/formats.md (external tools)

### R-20260929-8 · 2026-09-29 · Installing the tools: package ids, versions, where they land
- Summary: Windows 11 with winget: `calibre.calibre` 9.15.0 (MSI, adds `C:\Program Files\Calibre2\` to the machine PATH), `TheDocumentFoundation.LibreOffice` 26.8.0.3 (MSI, nothing on PATH; `soffice.com` and `soffice.exe` in `Program Files\LibreOffice\program`), `oschwartz10612.Poppler` 25.07.0 (portable zip under `%LOCALAPPDATA%\Microsoft\WinGet\Packages\oschwartz10612.Poppler_...\poppler-25.07.0\Library\bin`, added to the user PATH), `ArtifexSoftware.mutool` 1.23.0 (portable, same Packages folder), `JohnMacFarlane.Pandoc` 3.12 (per-user MSI, `%LOCALAPPDATA%\Pandoc`), `Amazon.KindlePreviewer` 3.107.0 (for KFX output only). markitdown 0.1.8 by `pip install --user "markitdown[docx,pdf,pptx,xlsx,xls]"` lands in `%APPDATA%\Python\Python314\Scripts`, off PATH. Git for Windows already ships pdftotext, pdfinfo and antiword in `mingw64\bin`. MuPDF has no newer winget package than 1.23.0. Ubuntu 24.04 (CI) apt: calibre 7.6.0, libreoffice 24.2.7, mupdf-tools 1.23.10, poppler-utils 24.02.0, pandoc 3.1.3, antiword 0.37; markitdown 0.1.8 from pip. calibre's plugin index at code.calibre-ebook.com failed certificate verification with Windows schannel; calibre's own `get_https_resource_securely` (run with `calibre-debug`) fetched it.
- Track: tooling
- Sources: `winget search` and `winget install` output; `apt-get` log of CI run 36641739649; `pip show markitdown`
- Magnitude: minor
- Applied: C-20260929-4 (tool_dirs, windows_path_dirs), references/formats.md (install lines), .github/workflows/tests.yml (routes job)

### R-20260929-7 · 2026-09-29 · KFX container signature verified
- Summary: Kindle Previewer 3.107.0 with calibre's KFX Output plugin 2.21.0 (by jhowell, from calibre's plugin index, updated 2026-09-28) converted the public-domain Pride and Prejudice EPUB to a 1.2 MB KFX in 52 s. Its first bytes are `43 4F 4E 54 02 00` (`CONT`, version 2 little-endian). calibre 9.15 with KFX Input 2.34.2 (updated 2026-08-27) converts it back to EPUB; readwright reads 67 sections and 130,184 words from it. Both plugins are free and neither handles DRM. The `DRMION` signature of an encrypted KFX was not seen on a file.
- Track: subject
- Sources: the file itself; `calibre-customize -l`; https://code.calibre-ebook.com/plugins/plugins.json.bz2 (KFX Input 291290, KFX Output 272407)
- Magnitude: minor (confirms an unverified claim)
- Applied: C-20260929-4 (detect: `CONT` plus version, any extension), references/formats.md (Detection, KFX install)

### R-20260929-6 · 2026-09-29 · Frozen formats: RTF, FB2, ODF
- Summary: RTF 1.9.1 is dated 19 March 2008 and Microsoft plans no further updates. `\uN` is a signed 16-bit code unit (negative values plus 65536; surrogate pairs as two escapes), `\ucN` sets how many fallback characters follow, `\'hh` is a byte in the `\ansicpg` code page, and a `{\*\word` group whose word is unknown must be skipped whole. FB2: root `FictionBook` in namespace `http://www.gribuser.ru/xml/fictionbook/2.0`, with `description`, `body` (nested `section` with `title`, `p`, `poem`, `cite`) and base64 `binary`; often shipped as `.fb2.zip`; notes bodies as `body name="notes"` unverified. ODF 1.4 became an OASIS Standard on 2025-12-03; `text:h`/`text:outline-level` and the mimetype-first rule were not re-fetched.
- Track: subject
- Sources: https://en.wikipedia.org/wiki/Rich_Text_Format, https://www.biblioscape.com/rtf15_spec.htm, https://wiki.mobileread.com/wiki/FB2, https://github.com/gribuser/fb2, https://www.oasis-open.org/2025/12/03/oasis-approves-open-document-format-odf-v1-4-standard-marking-20-years-of-interoperable-document-innovation/
- Magnitude: n/a (initial)
- Applied: C-20260929-1 (rtf_to_text, load_fb2, load_odf)

### R-20260929-5 · 2026-09-29 · Tooling: whole-file converters dominate; section readers are EPUB-only
- Summary: markitdown (MIT, very widely starred, 0.1.8) and docling (MIT, active) convert whole files to Markdown with no outline-then-section reading. Section-aware tools found: onebirdrocks/ebook-mcp (Apache-2.0, EPUB and PDF, toc and per-chapter tools, last push 2026-01-10), kajuberdut/epub-mcp (toc then chapter), joshstrange/bookorbit-mcp (sections sliced by anchor range), and an epub skill listed on claudemarketplaces.com (metadata, toc, chapter reading, dump, search). None covers Office, ODF, FB2, RTF and email with no dependencies. epr (MIT, last push 2023-02-08, 1,411 stars, `-d` dumps each paragraph as one line) and epy (GPL-3.0, last push 2024-03-17) are dormant; readwright borrows no code from either. Decision: build on the standard library and point at markitdown and pandoc through `--via` rather than re-implement them.
- Track: tooling
- Sources: https://github.com/microsoft/markitdown, https://api.github.com/repos/docling-project/docling, https://github.com/onebirdrocks/ebook-mcp, https://github.com/kajuberdut/epub-mcp, https://github.com/joshstrange/bookorbit-mcp, https://api.github.com/repos/wustho/epr, https://github.com/wustho/epy
- Magnitude: n/a (initial)
- Applied: C-20260929-1 (`--via`, README credits)

### R-20260929-4 · 2026-09-29 · Practice and testing: just-in-time retrieval; unit-test facts for extraction
- Summary: Anthropic's "Effective context engineering for AI agents" recommends light references plus tools to fetch on demand, and its long-context tips put long documents first and ask for quotes before answering. For verifying extraction, olmOCR-Bench checks machine-checkable facts per page (a string present, order kept, no junk) instead of edit distance; OmniDocBench uses edit distance against ground truth. readwright's tests use the first style on generated fixtures. arXiv 2607.17598 ("Is Progressive Disclosure All You Need for Long-Context Agents?") is directly relevant and not yet read.
- Track: practice, testing
- Sources: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, https://docs.anthropic.com/en/docs/long-context-window-tips, https://huggingface.co/papers/2412.07626, https://github.com/opendatalab/OmniDocBench, https://arxiv.org/html/2607.17598v1
- Magnitude: n/a (initial)
- Applied: C-20260929-1 (SKILL.md Steps 1 to 5; tests/test_rw.py)

### R-20260929-3 · 2026-09-29 · Converter versions and command lines
- Summary: calibre 9.15 (2026-09-18); `ebook-convert input output [options]` reads AZW4, CHM, comics, DJVU, DOCX, EPUB, FB2, HTML, LIT, LRF, MOBI (also AZW and AZW3), ODT, PDB, PDF, PML, RB, RTF, SNB, TCR, TXT; KFX needs the third-party KFX Input plugin. pandoc 3.12 (2026-09-29). markitdown 0.1.8 (2026-09-21): `markitdown FILE` prints Markdown, EPUB supported, optional extras per format. poppler 26.09.0 (2026-09-03) added pdftotext `-urls`; 26.05.0 added `-remove-hyphens`. MuPDF 1.27.2 (2026-02-18); the `mutool draw -F txt` flag text was not quoted and is partly unverified. LibreOffice 26.8 (2026-08-26). pandoc `-t plain`/`-t markdown` usage not re-fetched.
- Track: subject
- Sources: https://calibre-ebook.com/whats-new, https://manual.calibre-ebook.com/generated/en/ebook-convert.html, https://github.com/jgm/pandoc/releases, https://pypi.org/project/markitdown/, https://poppler.freedesktop.org/releases.html, https://mupdf.readthedocs.io/en/latest/tools/mutool-draw.html
- Magnitude: n/a (initial)
- Applied: C-20260929-1 (load_pdf, load_via_calibre, load_via_office, load_via, references/formats.md)

### R-20260929-2 · 2026-09-29 · MOBI, AZW and KFX signatures
- Summary: PDB header type `BOOK` at offset 60 and creator `MOBI` at 64 (`BOOKMOBI`); `TEXtREAd` is plain PalmDOC. Record 0 (its offset is the first entry of the record list at byte 78): compression at 0, encryption type at 12 (0 none, 1 old Mobipocket, 2 Mobipocket), `MOBI` at 16. KFX DRM: DeDRM's source checks `\xeaDRMION\xee` for encrypted blocks. The `CONT` container signature is widely cited but unverified.
- Track: subject
- Sources: https://wiki.mobileread.com/wiki/MOBI, https://raw.githubusercontent.com/noDRM/DeDRM_tools/master/DeDRM_plugin/kfxdedrm.py (read to learn the signature only)
- Magnitude: n/a (initial)
- Applied: C-20260929-1 (detect, mobi_drm)

### R-20260929-1 · 2026-09-29 · EPUB container, navigation and encryption
- Summary: EPUB 3.3 W3C Recommendation (edition of 13 January 2026); EPUB 3.4 Candidate Recommendation Snapshot of 21 July 2026, implementations invited, comments until 19 October 2026 (new core media types only). OCF: `META-INF/container.xml`, optional `encryption.xml`, `signatures.xml`, `metadata.xml`, `rights.xml`, `manifest.xml`; `mimetype` first and stored. `encryption.xml` uses XML-ENC and is required whenever fonts are obfuscated; the IDPF algorithm `http://www.idpf.org/2008/embedding` and Adobe's `http://ns.adobe.com/pdf/enc#RC` are font obfuscation, not DRM. Adobe ADEPT adds `META-INF/rights.xml`; Readium LCP puts its licence at `META-INF/license.lcpl`. Nav document: manifest `properties="nav"`; NCX (`application/x-dtbncx+xml`) is legacy. The rootfile media type `application/oebps-package+xml` was not re-fetched.
- Track: subject
- Sources: https://www.w3.org/TR/epub-33/, https://www.w3.org/TR/2026/CR-epub-34-20260721/, https://www.w3.org/news/2026/w3c-invites-implementations-of-epub-3-4-epub-reading-systems-3-4-and-epub-accessibility-1-2/, https://readium.org/lcp-specs/releases/lcp/latest, https://github.com/readium/readium-js/issues/66
- Magnitude: n/a (initial)
- Applied: C-20260929-1 (load_epub, epub_drm, nav_entries, ncx_entries)

### R-20261217-1 · 2026-12-17 · Library-scale reading: rank across several books
- Summary: arXiv 2607.17598 finds a flat index-then-read pattern works on one long document (what toc/read/grep/rank already do) but raw navigation degrades across a library of documents. Seed: `rank` over several files at once. Test before building: 10 questions over a folder of 5+ ebooks, calls and tokens to reach the right section, per-file rank vs cross-file rank.
- Track: subject
- Sources: https://arxiv.org/abs/2607.17598
- Magnitude: minor (backlog seed)
- Applied: none

### R-20261217-2 · 2026-12-17 · Replay ranked evidence just before the answer
- Summary: ReContext (arXiv 2607.02509) improves long-context answers without training by gathering query-relevant evidence and replaying it after the full context, right before the question. For readwright: after `rank --sentences`, quote the top sentences again just before answering instead of relying on the model finding them in a long read. Its evidence selection uses attention weights, which local models do not expose; a text-only test on a 6.8K-token file hit the ceiling (8 of 8 every placement), so test on a long, hard book before making it a rule.
- Track: practice
- Sources: https://arxiv.org/abs/2607.02509
- Magnitude: minor (note)

### R-20261221-1 · 2026-12-21 · Unlimited-OCR-2 against PaddleOCR on scanned book pages
- Summary: both engines read English Wikisource pages whose text people had validated. While building, 9 pages: Unlimited-OCR-2 7.3% word errors (281 of 3,826), PaddleOCR 14.5% (554 of 3,826). Held out, 8 pages from other works through `rw.py ocr`: 5.1% (194 of 3,827) against 55.8% (2,135 of 3,827), words present 95.3% against 89.6%. The gap is reading order: PaddleOCR returns lines by height, so two columns come out interleaved. Hardest for both: a 1750s book and a 1731 magazine with long s (14.4% and 11.8% for Unlimited-OCR-2).
- Without `no_repeat_ngram_size=35, ngram_window=128` the model looped on a contents page with dot leaders (92.2% word errors, 395 s); with them 3.8% in 79 s.
- Safety: the model needs `trust_remote_code`; its files were read first. Its own `save_results` path calls `eval()` on model output, so the helper keeps that off.
- Cost: 7.6 GB of video memory at peak; 34 to 109 s a page on an RTX 5060 Ti. PaddleOCR on the CPU of the same machine: 40 to 100 s a page with oneDNN off.
- Open: ordering PaddleOCR's lines by column before joining them would close most of the gap without a GPU.
- Track: subject
- Sources: https://huggingface.co/baidu/Unlimited-OCR-2, https://en.wikisource.org/wiki/Category:Validated
- Magnitude: moderate (new optional engine)
- Applied: scripts/rw.py, references/formats.md, SKILL.md (C-20261221-1)
