# The MegNIST Wiki — Schema

This wiki documents **MegNIST** (Kwon, Somaiya, Elvers, Mantegna, Camera,
Braeutigam, Woolrich, and Parker Jones, arXiv:2611.21399v1; data at
https://huggingface.co/datasets/pnpl/MegNIST; paper code at
https://github.com/neural-processing-lab/megnist-paper). It covers three
things:
- what the published Hugging Face data and paper-repo code show against the paper;
- how the BIDS recordings are preprocessed and serialised into float32 HDF5 splits;
- how the serialised splits and metadata map into clio-core CAE via OMNI.

The pattern is [../llm-wiki.md](../llm-wiki.md), as in
[well](https://github.com/hyoklee/well) and
[jerk](https://github.com/hyoklee/jerk). The LLM maintains every file under
`wiki/`. Raw sources are never modified: the paper `../doc/meg.pdf`, the
Hugging Face repository `pnpl/MegNIST`, and the GitHub repositories
`neural-processing-lab/megnist-paper` and `neural-processing-lab/pnpl`.

## Directory layout

```
wiki/
  CLAUDE.md              ← this file (schema)
  index.md               ← catalog of all wiki pages
  log.md                 ← append-only event log, newest first
  overview.md            ← high-level synthesis
  source-*.md            ← one page per raw source (paper, HF listing, BIDS, HDF5, paper repo, OMNI)
  concept-*.md           ← reusable concept / entity pages
```

Long reports live in `../doc/`, with `YYYYMMDD_` prefix for dated runs.
Verification scripts live in `../src/ref/`, reproducible JSON outputs in
`../results/`, and OMNI manifests in `../omni/`. Bulk `.h5`, `.fif`, and `.pth`
files are ignored by git.

## Page conventions

- GitHub-flavored markdown. Prose cross-references use `[[page-name]]`;
  actual links use `[text](file.md)`.
- A source page lists: origin (URL or path), size, structure, key fields, and
  (where applicable) the clio-core tags it becomes.
- A concept page lists: definition, where it appears, numbers with their
  source, and related concepts.
- Every number is reproducible. Name the script and the JSON it came from:
  - `../src/ref/meg_inventory.py` → `../results/inventory.json`;
  - `../src/ref/meg_verify.py` → `../results/reference_verify.json`.
- When a claim contradicts the paper, say so on the page and in
  [concept-paper-vs-data.md](concept-paper-vs-data.md).

## Workflows

### Ingest a new source (new HF revision, raw FIF/H5 value scan, new baseline)
1. Extend `../src/ref/meg_verify.py` or add a new verification script under
   `../src/ref/` and regenerate `../results/`.
2. Update `../omni/make_omni.py` → `../omni/megnist.omni.yaml` if new HF files
   should be assimilated into clio-core.
3. Write `source-<name>.md`, update affected `concept-*.md` pages and
   `index.md`, and append an entry to `log.md`.

### Answer a query
1. Read `index.md`, then the pages it points to.
2. If the answer is new and durable, file it on a concept page and log it.

### Lint
- Orphan pages (no inbound link from `index.md` or another page).
- Broken relative links across `wiki/`, `doc/`, `src/`, `omni/`, and `results/`.
- Numbers that disagree between wiki pages, `doc/meg_key_findings.md`, and `results/*.json`.
