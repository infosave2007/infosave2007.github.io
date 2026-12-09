"""Build Google Scholar-indexed publications portal at infosave2007.github.io."""

from __future__ import annotations

import html
import json
import pathlib
import re
import shutil
import time
import urllib.request
from dataclasses import dataclass

SITE_URL = "https://infosave2007.github.io"
AUTHOR_DISPLAY = "Oleg Yuryevich Kirichenko"
AUTHOR_CITATION = "Kirichenko, Oleg Yuryevich"
ORCID = "0009-0001-1036-3265"
SCHOLAR_URL = "https://scholar.google.com/citations?user=acYKEqsAAAAJ"
GITHUB_URL = "https://github.com/infosave2007"

ROOT = pathlib.Path(__file__).resolve().parents[1]
SVETOCH_PAPERS = pathlib.Path("/Users/oleg/dev/svetoch/papers")
NVG_PREPRINTS = pathlib.Path("/Users/oleg/Documents/NVG-Research/preprints")
BIB_SOURCE = pathlib.Path("/Users/oleg/dev/kirichenko_publications.bib")


@dataclass(frozen=True)
class PaperSpec:
    slug: str
    track: str
    label: str
    zenodo_id: int
    pdf_source: pathlib.Path
    repo_url: str


PAPERS: list[PaperSpec] = [
    # Track 1: Svetoch — Optical Neural Computing
    PaperSpec(
        slug="svetoch-01-optical-neural-computation",
        track="svetoch",
        label="Svetoch Paper I",
        zenodo_id=20729632,
        pdf_source=SVETOCH_PAPERS / "paper1_optical_neural_computation/paper.pdf",
        repo_url="https://github.com/infosave2007/svetoch",
    ),
    PaperSpec(
        slug="svetoch-02-display-physics-primitives",
        track="svetoch",
        label="Svetoch Paper II",
        zenodo_id=20730065,
        pdf_source=SVETOCH_PAPERS / "paper2_display_physics_primitives/paper.pdf",
        repo_url="https://github.com/infosave2007/svetoch",
    ),
    PaperSpec(
        slug="svetoch-03-thermo-optical-convection",
        track="svetoch",
        label="Svetoch Paper III",
        zenodo_id=20730198,
        pdf_source=SVETOCH_PAPERS / "paper3_thermo_optical_convection/paper.pdf",
        repo_url="https://github.com/infosave2007/svetoch",
    ),
    PaperSpec(
        slug="svetoch-04-quantum-gate-emulation",
        track="svetoch",
        label="Svetoch Paper IV",
        zenodo_id=20730267,
        pdf_source=SVETOCH_PAPERS / "paper4_quantum_gate_emulation/paper.pdf",
        repo_url="https://github.com/infosave2007/svetoch",
    ),
    PaperSpec(
        slug="svetoch-05-computational-optics-biosensing",
        track="svetoch",
        label="Svetoch Paper V",
        zenodo_id=20730337,
        pdf_source=SVETOCH_PAPERS / "paper5_computational_optics_biosensing/paper.pdf",
        repo_url="https://github.com/infosave2007/svetoch",
    ),
    PaperSpec(
        slug="svetoch-06-optical-training",
        track="svetoch",
        label="Svetoch Paper VI",
        zenodo_id=20730393,
        pdf_source=SVETOCH_PAPERS / "paper6_optical_training/paper.pdf",
        repo_url="https://github.com/infosave2007/svetoch",
    ),
    # Track 2: NVG / VMF — Theoretical Physics & Compact Objects
    PaperSpec(
        slug="nvg-01-zero-refit-nuclear-ns",
        track="nvg",
        label="NVG Paper 1",
        zenodo_id=24569907,
        pdf_source=NVG_PREPRINTS / "NVG_Zero_Refit_Nuclear_NS_Paper.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-02-near-conformal-cores",
        track="nvg",
        label="NVG Paper 2",
        zenodo_id=24628701,
        pdf_source=NVG_PREPRINTS / "NVG_Near_Conformal_Cores_Without_Deconfinement_Paper2.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-03-hic-cumulants-bns",
        track="nvg",
        label="NVG Paper 3",
        zenodo_id=24630004,
        pdf_source=NVG_PREPRINTS / "NVG_HIC_Cumulants_Lattice_BNS_Merger_Paper3.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-04-nonsingular-bounce-hayward",
        track="nvg",
        label="NVG Paper 4",
        zenodo_id=24633046,
        pdf_source=NVG_PREPRINTS / "NVG_Nonsingular_Bounce_Hayward_QNM_Paper4.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-05-realtime-gr-fmodes-hades",
        track="nvg",
        label="NVG Paper 5",
        zenodo_id=24633051,
        pdf_source=NVG_PREPRINTS / "NVG_Realtime_GR_Fmodes_HADES_Dileptons_Paper5.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-06-superheavy-z120-nvgbench",
        track="nvg",
        label="NVG Paper 6",
        zenodo_id=24633053,
        pdf_source=NVG_PREPRINTS / "NVG_Superheavy_Z120_NVGBench_Paper6.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-07-gw-combs-echoes-lisa",
        track="nvg",
        label="NVG Paper 7",
        zenodo_id=24635513,
        pdf_source=NVG_PREPRINTS / "NVG_GW_Combs_Echoes_O4Stack_muAres_LISA_Paper7.pdf",
        repo_url="https://github.com/infosave2007/regbh-bench",
    ),
    PaperSpec(
        slug="nvg-08-polyakov-qcd-cep-cooling",
        track="nvg",
        label="NVG Paper 8",
        zenodo_id=24635516,
        pdf_source=NVG_PREPRINTS / "NVG_Polyakov_QCD_CEP_NS_Cooling_Hyperons_Paper8.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-09-deformed-z120-fission-light-sector",
        track="nvg",
        label="NVG Paper 9",
        zenodo_id=24635518,
        pdf_source=NVG_PREPRINTS / "NVG_Deformed_Z120_Fission_Light_Sector_Paper9.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-10-baby-universes-ergoregion-cuscuton",
        track="nvg",
        label="NVG Paper 10",
        zenodo_id=24677246,
        pdf_source=NVG_PREPRINTS / "NVG_Baby_Universes_Ergoregion_DESI_Cuscuton_Paper10.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-11-pns-supernovae-bns-z120",
        track="nvg",
        label="NVG Paper 11",
        zenodo_id=24677256,
        pdf_source=NVG_PREPRINTS / "NVG_PNS_Supernovae_BNS_PostMerger_Z120_Synthesis_Paper11.pdf",
        repo_url="https://github.com/infosave2007/vmf",
    ),
    PaperSpec(
        slug="nvg-12-hawking-remnants-th229-bmv",
        track="nvg",
        label="NVG Paper 12",
        zenodo_id=24680170,
        pdf_source=NVG_PREPRINTS / "NVG_Hawking_Remnants_Th229_BMV_Quantum_Gravity_Paper12.pdf",
        repo_url="https://github.com/infosave2007/qdeco-bench",
    ),
    PaperSpec(
        slug="nvg-13-z120-optimal-magnetar-qpos",
        track="nvg",
        label="NVG Paper 13",
        zenodo_id=24680173,
        pdf_source=NVG_PREPRINTS / "NVG_Z120_Optimal_Beyond_Periodic_Table_Magnetar_QPOs_Paper13.pdf",
        repo_url="https://github.com/infosave2007/regbh-bench",
    ),
]

EARLIER_ARCHIVE = [
    ("10.5281/zenodo.20214457", "Lattice Sigma Terms as an Anchor for the Dense Nuclear Matter Equation of State", "2026-05-15"),
    ("10.5281/zenodo.20269567", "Analytic Derivation of the Dense Matter Equation of State and Maximum Neutron Star Mass via QCD Vacuum Condensate Phase Transitions", "2026-05-18"),
    ("10.5281/zenodo.20269725", "Geometric Truncation of Low-Multipole CMB Power and Null B-Mode Prediction from a QCD-Scale Euclidean Instanton Bounce", "2026-05-18"),
    ("10.5281/zenodo.20269816", "A Discrete Cyclic Mass Hierarchy 4^N for Primordial Black Holes: Bridging Asteroid-Mass Dark Matter to Early JWST Heavy Seeds", "2026-05-18"),
    ("10.5281/zenodo.20270025", "Resolution of the Slow-Rotating Magnetar Paradox via QCD Vacuum Permeability Phase Transitions", "2026-05-18"),
    ("10.5281/zenodo.20270202", "Eliminating the Observer Effect: Wave Function Collapse as Deterministic Topological Reconnection in a Condensate Vacuum", "2026-05-18"),
    ("10.5281/zenodo.20463836", "Neutron Star Structure from a Single QCD Parameter: Equation of State, Tidal Deformability, and Cooling Threshold in the Null-Vector Gravity Framework", "2026-05-30"),
    ("10.5281/zenodo.20473318", "Dynamics of the QCD Vacuum Condensate Amplitude in Dense Matter and Cosmology", "2026-05-31"),
    ("10.5281/zenodo.20476890", "Seven Results of the Vacuum Condensate: From Nuclear Matter to Quantum Mechanics", "2026-05-31"),
    ("10.5281/zenodo.20485836", "Resolution of the Hyperon Puzzle via QCD Vacuum Condensate Melting in the NVG/VMF Framework", "2026-06-01"),
    ("10.5281/zenodo.21812161", "A Point-Like Prediction for Dark Matter at 12.8 GHz from a QCD-Anchored Vacuum Condensate: Theory and Haloscope Test Protocol", "2026-08-05"),
]

SOFTWARE_PROJECTS = [
    (
        "svetoch",
        "Optical neural computer on a commodity smartphone (102 live experiments + NumPy channel/transformer benchmark)",
        "https://github.com/infosave2007/svetoch",
        "https://pypi.org/project/svetoch/",
        "pip install svetoch",
        "Apache-2.0",
    ),
    (
        "qdeco-bench",
        "5-channel quantum decoherence auditor, CPTP Lindblad/Fokker-Planck solvers, 2D quantum chaos & QuTiP/Qiskit exporters",
        "https://github.com/infosave2007/qdeco-bench",
        "https://pypi.org/project/qdeco-bench/",
        "pip install qdeco-bench",
        "MIT",
    ),
    (
        "regbh-bench",
        "Regular Hayward / Kerr-Hayward black hole horizons, GW echo matched-filter SNR, LVK catalog census & RXTE QPOs",
        "https://github.com/infosave2007/regbh-bench",
        "https://pypi.org/project/regbh-bench/",
        "pip install regbh-bench",
        "MIT",
    ),
    (
        "vmf",
        "Null-Vector Gravity (NVG) & Vacuum Mass Fraction (VMF) theoretical and numerical verification suite (1,600+ tests)",
        "https://github.com/infosave2007/vmf",
        "",
        "v2026.12",
        "MIT",
    ),
    (
        "cmf (cortiq-core)",
        "Self-describing memory-mappable single-file model container and zero-copy Rust runtime for quantized LLMs",
        "https://github.com/infosave2007/cmf",
        "https://crates.io/crates/cortiq-core",
        "crates.io",
        "Apache-2.0",
    ),
]


def strip_html(raw: str) -> str:
    text = re.sub(r"</?(p|br|div|li|ul|ol|h\d)[^>]*>", "\n", raw or "", flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines()]
    return "\n\n".join(line for line in lines if line)


def fetch_zenodo_record(rec_id: int) -> dict:
    url = f"https://zenodo.org/api/records/{rec_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "infosave2007-portal-builder/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def bib_escape(text: str) -> str:
    text = re.sub(r"\s+", " ", text.strip())
    for ch, rep in [("\\", "\\textbackslash{}"), ("&", "\\&"), ("%", "\\%"), ("#", "\\#"), ("_", "\\_")]:
        text = text.replace(ch, rep)
    return text


def render_paper_page(spec: PaperSpec, meta: dict) -> tuple[str, dict]:
    title = str(meta.get("title") or spec.label).strip()
    pub_date_iso = str(meta.get("publication_date") or "2026-06-17").strip()
    pub_date_scholar = pub_date_iso.replace("-", "/")
    year = pub_date_iso.split("-")[0]
    doi = str(meta.get("doi") or f"10.5281/zenodo.{spec.zenodo_id}")
    abstract = strip_html(meta.get("description") or "")
    if not abstract:
        abstract = f"{title} — Research preprint by {AUTHOR_DISPLAY}."
    keywords = [str(k).strip() for k in (meta.get("keywords") or []) if str(k).strip()]

    page_url = f"{SITE_URL}/papers/{spec.slug}/"
    pdf_url = f"{SITE_URL}/papers/{spec.slug}/paper.pdf"

    kw_meta = "\n".join(
        f'  <meta name="citation_keywords" content="{html.escape(kw, quote=True)}">'
        for kw in keywords[:12]
    )

    bib_key = f"Kirichenko{year}_{spec.slug.replace('-', '_')}"
    bib_block = "\n".join(
        [
            f"@misc{{{bib_key},",
            f"  author       = {{{AUTHOR_CITATION}}},",
            f"  title        = {{{{{bib_escape(title)}}}}},",
            "  publisher    = {Zenodo},",
            f"  year         = {{{year}}},",
            f"  doi          = {{{doi}}},",
            f"  url          = {{{page_url}}}",
            "}",
        ]
    )

    abstract_paras = "\n".join(f"<p>{html.escape(p)}</p>" for p in abstract.split("\n\n"))
    kw_badges = " ".join(f'<span class="tag">{html.escape(kw)}</span>' for kw in keywords[:8])

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} — {html.escape(AUTHOR_DISPLAY)}</title>
  <link rel="canonical" href="{page_url}">
  <link rel="stylesheet" href="../../assets/style.css">

  <!-- Google Scholar (Highwire Press) Meta Tags -->
  <meta name="citation_title" content="{html.escape(title, quote=True)}">
  <meta name="citation_author" content="{html.escape(AUTHOR_CITATION, quote=True)}">
  <meta name="citation_publication_date" content="{html.escape(pub_date_scholar, quote=True)}">
  <meta name="citation_online_date" content="{html.escape(pub_date_scholar, quote=True)}">
  <meta name="citation_doi" content="{html.escape(doi, quote=True)}">
  <meta name="citation_pdf_url" content="{html.escape(pdf_url, quote=True)}">
  <meta name="citation_abstract_html_url" content="{html.escape(page_url, quote=True)}">
  <meta name="citation_technical_report_institution" content="Independent Researcher (Zenodo Preprint Archive)">
  <meta name="citation_language" content="en">
{kw_meta}

  <!-- Dublin Core Meta Tags -->
  <meta name="DC.title" content="{html.escape(title, quote=True)}">
  <meta name="DC.creator" content="{html.escape(AUTHOR_CITATION, quote=True)}">
  <meta name="DC.date" content="{html.escape(pub_date_iso, quote=True)}">
  <meta name="DC.identifier" content="doi:{html.escape(doi, quote=True)}">
  <meta name="DC.language" content="en">
  <meta name="description" content="{html.escape(abstract[:260], quote=True)}">
</head>
<body>
  <main class="container">
    <nav class="breadcrumb">
      <a href="../../">&larr; All Publications &amp; Software ({html.escape(AUTHOR_DISPLAY)})</a>
    </nav>

    <header class="hero">
      <div class="card-meta" style="margin-bottom:0.55rem;">
        <span class="tag">{html.escape(spec.label)}</span>
        <span>Published: {html.escape(pub_date_iso)}</span>
        <span>DOI: <a href="https://doi.org/{html.escape(doi, quote=True)}">{html.escape(doi)}</a></span>
      </div>
      <h1>{html.escape(title)}</h1>
      <p class="subtitle">
        <strong>{html.escape(AUTHOR_DISPLAY)}</strong> &middot;
        Independent Researcher &middot;
        ORCID: <a href="https://orcid.org/{ORCID}">{ORCID}</a>
      </p>

      <div class="actions">
        <a class="btn btn-primary" href="paper.pdf">Download Full-Text PDF</a>
        <a class="btn btn-secondary" href="https://doi.org/{html.escape(doi, quote=True)}">Zenodo Record (DOI)</a>
        <a class="btn btn-secondary" href="{html.escape(spec.repo_url, quote=True)}">Source Code &amp; Verification</a>
      </div>
    </header>

    <section class="abstract-box">
      <h2>Abstract</h2>
      {abstract_paras}
      {f'<div style="margin-top:0.85rem; display:flex; flex-wrap:wrap; gap:0.4rem;">{kw_badges}</div>' if kw_badges else ''}
    </section>

    <section>
      <h2>How to Cite (BibTeX)</h2>
      <pre class="bibtex">{html.escape(bib_block)}</pre>
    </section>

    <footer>
      <a href="../../">Back to Publications Index</a> &middot;
      <a href="../../kirichenko_publications.bib">Download Full Bibliography (.bib)</a> &middot;
      <a href="{SCHOLAR_URL}">Google Scholar Profile</a>
    </footer>
  </main>
</body>
</html>
"""
    info = {
        "spec": spec,
        "title": title,
        "pub_date_iso": pub_date_iso,
        "doi": doi,
        "page_url": page_url,
        "pdf_url": pdf_url,
    }
    return html_doc, info


def render_index(items: list[dict]) -> str:
    svetoch_items = [x for x in items if x["spec"].track == "svetoch"]
    nvg_items = [x for x in items if x["spec"].track == "nvg"]

    def render_cards(group: list[dict]) -> str:
        cards = []
        for x in group:
            s: PaperSpec = x["spec"]
            doi = x["doi"]
            cards.append(
                f"""      <article class="card">
        <h3 class="card-title"><a href="papers/{html.escape(s.slug)}/">{html.escape(x['title'])}</a></h3>
        <div class="card-meta">
          <span class="tag">{html.escape(s.label)}</span>
          <span>{html.escape(x['pub_date_iso'])}</span>
          <a href="papers/{html.escape(s.slug)}/paper.pdf">PDF</a>
          <a href="https://doi.org/{html.escape(doi, quote=True)}">DOI: {html.escape(doi)}</a>
          <a href="{html.escape(s.repo_url, quote=True)}">Code</a>
        </div>
      </article>"""
            )
        return "\n".join(cards)

    sw_cards = "\n".join(
        f"""      <article class="card">
        <h3 class="card-title"><a href="{html.escape(repo, quote=True)}">{html.escape(name)}</a></h3>
        <p style="margin:0.2rem 0 0.5rem; font-size:0.94rem; color:var(--muted);">{html.escape(desc)}</p>
        <div class="card-meta">
          <span class="tag">{html.escape(lic)}</span>
          <span class="tag">{html.escape(cmd)}</span>
          {f'<a href="{html.escape(pkg_url, quote=True)}">Package Registry</a>' if pkg_url else ''}
          <a href="{html.escape(repo, quote=True)}">GitHub</a>
        </div>
      </article>"""
        for name, desc, repo, pkg_url, cmd, lic in SOFTWARE_PROJECTS
    )

    arch_rows = "\n".join(
        f'      <li><strong>{html.escape(dt)}</strong> — {html.escape(title)} · '
        f'<a href="https://doi.org/{html.escape(doi, quote=True)}">{html.escape(doi)}</a></li>'
        for doi, title, dt in EARLIER_ARCHIVE
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(AUTHOR_DISPLAY)} — Publications &amp; Open-Source Research</title>
  <link rel="canonical" href="{SITE_URL}/">
  <link rel="stylesheet" href="assets/style.css">
  <meta name="description" content="Scientific preprints, full-text PDF archive, and open-source benchmark packages by {html.escape(AUTHOR_DISPLAY)} (Optical Computing, Quantum Decoherence, Dense Nuclear Matter, Regular Black Holes).">
</head>
<body>
  <main class="container">
    <header class="hero">
      <h1>{html.escape(AUTHOR_DISPLAY)}</h1>
      <p class="subtitle">
        Independent Researcher &mdash; Optical Computing, Quantum Decoherence &amp; Chaos, Dense QCD Matter, and Regular Black Holes
      </p>
      <div class="profile-links">
        <a class="pill" href="https://orcid.org/{ORCID}">ORCID: {ORCID}</a>
        <a class="pill" href="{SCHOLAR_URL}">Google Scholar</a>
        <a class="pill" href="{GITHUB_URL}">GitHub (@infosave2007)</a>
        <a class="pill" href="kirichenko_publications.bib">Download BibTeX (36 entries)</a>
      </div>
    </header>

    <section>
      <h2>Featured Preprint (Optica Open)</h2>
      <article class="card">
        <h3 class="card-title">
          <a href="https://doi.org/10.1364/opticaopen.32743755">
            Computing in Light on a Commodity Smartphone: An Optical Neural Computer from an OLED, a Mirror, and a Front Camera
          </a>
        </h3>
        <div class="card-meta">
          <span class="tag">Optica Open</span>
          <span>2026-06</span>
          <a href="https://doi.org/10.1364/opticaopen.32743755">DOI: 10.1364/opticaopen.32743755</a>
          <a href="papers/svetoch-01-optical-neural-computation/paper.pdf">Zenodo PDF Mirror</a>
          <a href="https://github.com/infosave2007/svetoch">Code &amp; 102 Experiments</a>
        </div>
      </article>
    </section>

    <section>
      <h2>Track I &mdash; Optical Neural Computing (Svetoch, Papers I&ndash;VI)</h2>
      <p class="lead">Experimental and theoretical papers demonstrating physical analog matrix computation on a smartphone OLED&ndash;mirror&ndash;camera optical channel.</p>
      <div class="card-list">
{render_cards(svetoch_items)}
      </div>
    </section>

    <section>
      <h2>Track II &mdash; Dense Nuclear Matter, Cosmology &amp; Regular Black Holes (NVG / VMF, Papers 1&ndash;13)</h2>
      <p class="lead">Reproducible theoretical and numerical studies mapping two-condensate hadronic field theory across compact stars, heavy-ion collisions, superheavy nuclei, and regular Hayward geometries.</p>
      <div class="card-list">
{render_cards(nvg_items)}
      </div>
    </section>

    <section>
      <h2>Open-Source Scientific Software &amp; Benchmarks</h2>
      <div class="card-list">
{sw_cards}
      </div>
    </section>

    <section>
      <h2>Earlier Archive Preprints (May&ndash;August 2026, Zenodo)</h2>
      <ul class="archive-list">
{arch_rows}
      </ul>
    </section>

    <footer>
      <strong>{html.escape(AUTHOR_DISPLAY)}</strong> &middot;
      ORCID <a href="https://orcid.org/{ORCID}">{ORCID}</a> &middot;
      <a href="sitemap.xml">sitemap.xml</a> &middot;
      <a href="kirichenko_publications.bib">kirichenko_publications.bib</a>
    </footer>
  </main>
</body>
</html>
"""


def render_sitemap(items: list[dict]) -> str:
    urls = [f"{SITE_URL}/", f"{SITE_URL}/kirichenko_publications.bib"]
    for x in items:
        urls.append(x["page_url"])
        urls.append(x["pdf_url"])
    body = "\n".join(f"  <url><loc>{html.escape(u)}</loc></url>" for u in urls)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{body}
</urlset>
"""


def main() -> None:
    if BIB_SOURCE.is_file():
        shutil.copy2(BIB_SOURCE, ROOT / "kirichenko_publications.bib")

    built_items = []
    for idx, spec in enumerate(PAPERS, 1):
        if not spec.pdf_source.is_file():
            raise FileNotFoundError(f"Missing PDF source: {spec.pdf_source}")
        raw_head = spec.pdf_source.read_bytes()[:8]
        if not raw_head.startswith(b"%PDF-"):
            raise ValueError(f"Invalid PDF header in {spec.pdf_source}")

        rec = fetch_zenodo_record(spec.zenodo_id)
        meta = rec.get("metadata", {})
        if not meta.get("doi"):
            meta["doi"] = rec.get("doi") or f"10.5281/zenodo.{spec.zenodo_id}"

        out_dir = ROOT / "papers" / spec.slug
        out_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(spec.pdf_source, out_dir / "paper.pdf")

        html_doc, info = render_paper_page(spec, meta)
        (out_dir / "index.html").write_text(html_doc, encoding="utf-8")
        built_items.append(info)
        print(f"[{idx}/{len(PAPERS)}] Built {spec.slug} ({info['doi']}, {spec.pdf_source.stat().st_size // 1024} KB)")
        time.sleep(0.15)

    (ROOT / "index.html").write_text(render_index(built_items), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(render_sitemap(built_items), encoding="utf-8")
    print(f"DONE: {len(built_items)} paper landing pages + index.html + sitemap.xml built cleanly.")


if __name__ == "__main__":
    main()
