# Oleg Yuryevich Kirichenko — Academic Publications Portal

Static academic homepage and Google Scholar-indexed full-text PDF archive hosted at **https://infosave2007.github.io/**.

- Each paper lives at `/papers/<slug>/` with Highwire Press (`citation_title`, `citation_author`, `citation_publication_date`, `citation_doi`, `citation_pdf_url`) and Dublin Core metadata pointing to same-host `/papers/<slug>/paper.pdf`.
- Full BibTeX archive: [`kirichenko_publications.bib`](kirichenko_publications.bib).
- Rebuild locally with `python3 scripts/build_site.py`.
