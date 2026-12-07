<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/portfolio-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/portfolio-light.svg">
  <img alt="André Gomes — Systems programming and open source" src="./assets/portfolio-light.svg" width="100%">
</picture>

# André Gomes

**Software Developer | Systems Programming & Open Source**

I develop maintainable software, with an emphasis on native applications, automotive diagnostics, developer tooling and software reliability. My work spans Rust and full-stack development.

[Public repositories](https://github.com/croquete1?tab=repositories) · [Upstream pull requests](https://github.com/pulls?q=is%3Apr+author%3Acroquete1+-user%3Acroquete1+is%3Apublic) · [Português](./README.pt.md)

## Selected work

### [OBDium](https://github.com/croquete1/obdium) — Automotive diagnostics

Active development fork focused on Rust, OBD-II and ISO-TP communication, protocol-specific response handling, typed adapter errors and migration to Slint.

**Focus:** protocol reliability · native desktop UI · regression testing

[Source](https://github.com/croquete1/obdium) · [Development activity](https://github.com/croquete1/obdium/pulls) · [Roadmap](https://github.com/croquete1/obdium/blob/main/docs/ROADMAP.md)

### [ApolloOffice](https://github.com/croquete1/ApolloOffice) — Developer automation

Active development fork focused on local issue-to-PR automation, verified regression evidence, recovery mechanisms and CI/CD optimisation.

**Focus:** software delivery · engineering reliability · test-first workflows

[Source](https://github.com/croquete1/ApolloOffice) · [Development activity](https://github.com/croquete1/ApolloOffice/pulls) · [Roadmap](https://github.com/croquete1/ApolloOffice/blob/main/docs/operational-roadmap.md)

Both projects are forks; upstream ownership is retained. Development focus does not imply released or completed functionality.

## Open-source contributions

<!-- contributions:start -->
**10 merged PRs · 10 open PRs · 8 external repositories**

[Public contribution history](./docs/contributions.md)
<!-- contributions:end -->

Selected merged upstream contributions:

| Project | Engineering contribution |
| :--- | :--- |
| [PdfCraft #5470](https://github.com/storytold/pdfcraft/pull/5470) | Preserve minimum XFA subform instance counts |
| [ApolloOffice #7](https://github.com/Silvertree2010/ApolloOffice/pull/7) | Node 24 and fnm provisioning; setup failure diagnostics |
| [Stremio Shell NG #109](https://github.com/Stremio/stremio-shell-ng/pull/109) | Improve single-instance handoff reliability |
| [Stremio Shell NG #110](https://github.com/Stremio/stremio-shell-ng/pull/110) | Prevent local file drops from opening in the browser |
| [Stremio Core #1068](https://github.com/Stremio/stremio-core/pull/1068) | Support statistics requests without a file index |
| [Stremio Web #1474](https://github.com/Stremio/stremio-web/pull/1474) | Avoid unsupported view transitions on WebKitGTK |
| [Stremio translations #814](https://github.com/Stremio/stremio-translations/pull/814) | Portuguese localisation |

Additional work: [PdfCraft](https://github.com/storytold/pdfcraft) (native PDF tooling), [craft-i18n](https://github.com/storytold/craft-i18n/pull/328) (localisation) and [Stremio Service](https://github.com/Stremio/stremio-service/pull/114) (Windows CI and linting).

## Technical focus

![Rust](./assets/stack-rust.svg) ![Slint](./assets/stack-slint.svg) ![TypeScript](./assets/stack-typescript.svg) ![React](./assets/stack-react.svg) ![Next.js](./assets/stack-nextjs.svg) ![Docker](./assets/stack-docker.svg) ![GitHub Actions](./assets/stack-ci.svg)

| Area | Technologies and practices |
| :--- | :--- |
| Systems & desktop | Rust, Slint, communication protocols |
| Web development | TypeScript, JavaScript, React, Next.js, Node.js, Ruby on Rails |
| Data & infrastructure | PostgreSQL, SQLite, Supabase, Docker, Vercel, Linux |
| Software quality | Git, CI/CD, regression testing, code review |

## Engineering approach

Clear module boundaries and explicit contracts; typed errors and evidence-based fixes; reproducible builds and reviewable changes; practical interfaces and accessibility.

[Portfolio maintenance and data methodology](./docs/maintenance.md)
