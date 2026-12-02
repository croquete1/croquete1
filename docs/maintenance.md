# Portfolio maintenance

The English README is the primary profile; the Portuguese README mirrors its selected projects and contribution summary. Both use local SVGs and the same curated technology list (not measured proficiency or language percentages).

## Public data

The contribution snapshot includes merged and open public PRs authored by croquete1 in repositories not owned by croquete1. Closed unmerged PRs are excluded. A distinct repository count covers both states. Dates and original titles come from GitHub. Counts describe search results, not all coding activity, and search indexing may lag. No private repository data, PR bodies, comments, email addresses or tokens are written. No external statistics service is used.

Run `python3 scripts/update_contributions.py` with `GITHUB_TOKEN` set in the environment. The script refuses incomplete search responses, inconsistent pagination, duplicate PRs and results exceeding GitHub's 1,000-result search limit. It writes deterministic JSON, Markdown history and both summary blocks only after both queries succeed. Do not edit the generated blocks or files manually.

Run `python3 -m unittest discover -s tests` and `python3 scripts/update_contributions.py --check` to validate offline. Review changes before publishing. The workflow refreshes weekly or manually, does not create an empty commit and preserves the last snapshot on collection failure.

## Visual identity

Local light/dark SVG banners, graphite, slate and teal, compact local technology labels; no animations or remote badge services. Keep labels readable and project links accurate. Use real application screenshots only; do not imply unreleased features are shipped.

## Project presentation checklist

For OBDium and ApolloOffice, preserve upstream attribution and licensing; link the canonical roadmap, architecture/build documentation, current real screenshots, validation evidence, contributing and security guidance. Keep the projects' development and review rules authoritative. Changes to active forks should use their own reviewable branches and avoid changing application code or claiming unverified readiness. Descriptions, topics, pinned repositories and social preview settings require account/repository settings access.
