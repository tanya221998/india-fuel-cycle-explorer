# India’s nuclear fuel cycle: reading the evidence

[Explore the live dashboard](https://tanya221998.github.io/india-fuel-cycle-explorer/) · [Tanya Singh’s portfolio](https://tanya221998.github.io/tanyasportfolio.github.io/#visual-research)

An independent public-data visual essay by Tanya Singh. It brings two public BARC technical articles together with official Indian electricity-generation and waste-volume data. D3 powers the interactive charts; the embedded exportable figures were created with Matplotlib.

## Read the evidence

- Five fiscal years of commercial nuclear generation, FY 2020–21 to FY 2024–25, from DAE/PIB (11 February 2026).
- Two approximate annual waste-volume summaries from DAE/PIB (23 July 2025), with their period and scope limitations preserved.
- A strict >98% radioactivity lower bound from Mehta et al., BARC Newsletter 380 (2022), printed p. 24. This is not a mass percentage or recycling efficiency.
- Source-linked context from Kaushik & Ravi, BARC Newsletter 380 (2022), a 2026 DAE statement, and IGCAR’s 2024 annual report.

Public technical articles are not represented as peer-reviewed journal papers. The dashboard has a complete source ledger, row-level CSV provenance, raw-data downloads and explicit transformations. Generation, waste volume and radioactivity are kept separate; none is used to infer recycling throughput.

## Files and editing

`index.html` is the complete self-contained website: CSS, vendored D3 5.9.2, curated evidence, original chart code and Matplotlib exports are embedded. It can be opened locally without a build, server, API key or CDN. GitHub Pages publishes the root of `main`.

`data/evidence.json` contains the readable evidence ledger. `scripts/render_figures.py` reproduces the CSV exports and Matplotlib SVG/PNG/PDF figures. Install `matplotlib==3.10.8` and run `python scripts/render_figures.py` from a checkout. Generated files appear in `assets` and `data`. The self-contained website is a reviewed snapshot: rebuilding figures does not automatically replace its embedded assets. Update the embedded figure/data content and fixed tables together when changing evidence.

## Validation

Data checks, conversions, growth calculation, source IDs, CSV/JSON consistency, internal anchors, JavaScript syntax and Matplotlib exports were checked locally. On the published site, D3 rendered all five observations and six sources; unit switching, keyboard year inspection, linear/log switching and research-source filtering worked without observed console errors. At 390px, page width equaled viewport width. This is not a comprehensive accessibility audit.

## Authorship

This is a new independent portfolio project inspired by earlier IGCAR nuclear-waste recycling analysis and method evaluation. It does not reproduce confidential IGCAR work or claim authorship of the publications or participation in the report activities.

Original code and illustrations: Copyright 2026 Tanya Singh, MIT license. Source publications retain their rights. Third-party D3 license follows.

## D3 BSD license

D3 v5.9.2 — https://d3js.org
Copyright 2010-2019 Mike Bostock
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.
* Neither the name of the author nor the names of contributors may be used to
  endorse or promote products derived from this software without specific prior
  written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

Build provenance: unmodified distribution bundled with ParaView's Cinema viewer
in the development environment. The header identifies D3 version 5.9.2. Vendored
for reproducible, offline rendering; no CDN request is required.
