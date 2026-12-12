# Portfolio maintenance instructions

This repository is the public profile portfolio for KU BOMIN. Keep edits within this repository; do not edit Notion originals or other GitHub repositories.

## Source of truth
- Edit `data/projects.json` for project content and ordering data.
- Each record has one stable `slug`; detail pages are generated at `projects/<slug>/README.md`.
- Run `python scripts/build_portfolio.py` after changing project data.
- Do not manually add a separate project list to the website. The GitHub Pages index and project detail view read the same JSON file.
- Preserve existing public links for 9glo2 and ResearchMatch.

## Content rules
- Keep the 18 currently scoped projects and all explicit exclusions in CODEX_PORTFOLIO_TASK; verify exclusions before adding records.
- Sort dated projects by representative activity date, newest first. Keep ongoing IEEE Access research visibly marked as ongoing and second-author.
- Do not turn interests into claims of expertise. Mark uncertain participation, submission, outcomes, and dates as unverified.
- Use concise Korean prose ending in ~음, ~함, or ~임.
- Every detail page follows the seven section headings in README_TEMPLATE.md, after its project summary and metadata.
- Do not publish private data, third-party work, joint work with unclear reuse rights, unpublished manuscripts, or internal materials.
- A deliverable link must point to a real file committed under that project's deliverables directory. Never create a placeholder or fabricated result link.

## Visual rules
Follow DESIGN_SYSTEM.md. Keep the GitHub README as a readable static list and use GitHub Pages for client-side type filtering.

## Review
Run `python scripts/build_portfolio.py` and `python scripts/validate_portfolio.py`. Review changed files for PII, confidential content, working links, project counts, awards, authorship, and exclusions before commit. Do not rewrite history or force-push.

