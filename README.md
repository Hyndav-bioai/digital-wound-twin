# Digital Wound Twin

*An AI-assisted digital twin for analyzing and monitoring wound healing
trajectories using wound images, patient information, longitudinal
observations, machine learning, and simulation.*

> **⚠️ Medical disclaimer:** This application is a research and
> educational prototype. It is **not** a medical diagnostic device and
> **must not** be used to make clinical or treatment decisions.

> **Project status:** Phase 1 of 12 — repository scaffold, configuration,
> and base Streamlit dashboard with a live health check. Everything
> else described below is the target architecture, built incrementally
> and only marked "done" once it works against real data. See
> [Build status](#build-status) for the current checklist.

---

## Table of contents

- [Overview](#overview)
- [Why a digital twin?](#why-a-digital-twin)
- [Build status](#build-status)
- [Architecture](#architecture)
- [Features (target scope)](#features-target-scope)
- [Dataset sources & licenses](#dataset-sources--licenses)
- [Installation](#installation)
- [Running locally](#running-locally)
- [Running tests](#running-tests)
- [Project structure](#project-structure)
- [Limitations](#limitations)
- [Ethical considerations](#ethical-considerations)
- [Future work](#future-work)
- [Citation](#citation)
- [License](#license)

---

## Overview

Digital Wound Twin is an undergraduate AI + computational-biology
portfolio project. It explores how a **digital-twin architecture** —
a continuously updated, structured digital representation of a
real-world system — can be applied to wound-healing monitoring by
combining:

- Computer vision (segmentation, measurement)
- Machine learning (healing-trajectory prediction, uncertainty)
- Longitudinal data modeling (multi-visit timelines)
- Interactive simulation (what-if scenarios)
- Biomedical data handling

It is built as a **research and educational prototype**, not a
clinical tool. It does not diagnose wounds, does not claim clinical
accuracy, and does not provide treatment recommendations.

## Why a digital twin?

A "digital twin" is a live, structured digital counterpart of a
physical entity that updates as new observations arrive. For a wound,
that means representing each observation (image + measurements +
metadata + model outputs) as a state, chaining states over time into a
timeline, and using that structured history to support prediction and
simulation — rather than treating each photo as an isolated,
disconnected data point. This project builds that state/update loop
explicitly (see `src/twin/` from Phase 6 onward) instead of just
running a one-off model on a single image.

## Build status

| Phase | Scope | Status |
|---|---|---|
| 1 | Project scaffold & navigation | ✅ Done |
| 2 | Dataset configuration & validation | ⏳ Planned |
| 3 | Image upload & preprocessing | ⏳ Planned |
| 4 | Wound segmentation | ⏳ Planned |
| 5 | Wound measurements | ⏳ Planned |
| 6 | Digital wound twin state | ⏳ Planned |
| 7 | Longitudinal timeline | ⏳ Planned |
| 8 | Healing prediction model | ⏳ Planned |
| 9 | What-if simulation | ⏳ Planned |
| 10 | Scenario comparison | ⏳ Planned |
| 11 | Research report generation | ⏳ Planned |
| 12 | Tests, Docker, deployment, docs | ⏳ Planned |

This table is generated from `PROJECT_PHASES` in `config/settings.py`
and mirrored live on the app's dashboard, so the UI can never silently
drift from what's actually implemented.

## Architecture

```
                 ┌───────────────────────┐
                 │   Streamlit frontend   │  app.py + pages/
                 └───────────┬───────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                     │
┌───────▼──────┐   ┌─────────▼─────────┐   ┌───────▼───────┐
│  src/vision   │   │    src/twin        │   │ src/prediction│
│  preprocessing│   │  WoundTwinState     │   │ healing model │
│  segmentation │──▶│  timeline / engine   │◀──│  inference     │
│  measurements │   │  simulation         │   │  uncertainty   │
└───────┬──────┘   └─────────┬─────────┘   └───────┬───────┘
        │                    │                     │
        │            ┌───────▼────────┐            │
        └───────────▶│ src/database    │◀───────────┘
                      │ SQLite + ORM    │
                      └───────┬────────┘
                              │
                     ┌────────▼────────┐
                     │ src/reporting    │
                     │ PDF report (RL)  │
                     └─────────────────┘
```

Each box above is only implemented once its corresponding phase lands
— see [Build status](#build-status).

## Features (target scope)

- **Image upload & preprocessing** — quality checks, no permanent
  storage unless the user opts in, nothing sent to external services.
- **Wound segmentation** — a lightweight architecture (e.g. U-Net)
  with a real training/inference pipeline. If no trained checkpoint
  exists, the UI says so explicitly instead of faking output.
- **Wound measurements** — pixel-based area/perimeter/bounding-box
  metrics always; physical units (mm/cm²) only when the user supplies
  a calibration reference.
- **Patient/wound profile** — structured, non-identifying metadata
  (age, comorbidity flags, wound type/location, etc.) with an
  auto-generated anonymous ID (e.g. `WT-2026-0001`).
- **Digital wound twin state** — a formal, updateable state object
  chaining observations over time.
- **Longitudinal timeline** — multi-visit tracking with interactive
  area-vs-time and percent-change charts.
- **Healing prediction model** — a real ML model (Random
  Forest/XGBoost/Gradient Boosting) trained on real longitudinal data,
  reported with MAE/RMSE/R² and, where justified, prediction
  intervals — never a fabricated formula or fabricated accuracy.
- **What-if simulation** — scenario-based *model simulations*
  (explicitly not treatment recommendations).
- **Scenario comparison** — side-by-side trajectories, feature
  differences, and uncertainty for two scenarios.
- **Research report** — a PDF summarizing observations, measurements,
  model output, uncertainty, dataset sources, limitations, and the
  medical disclaimer.

## Dataset sources & licenses

No dataset is bundled with this repository, and none is referenced
here until it has actually been located and its license verified —
per this project's scientific-integrity requirements. **Phase 2**
will document, per dataset:

- The exact source and access terms
- What variables it contains
- What task it can support (image data for segmentation vs. CSV/
  tabular data for longitudinal modeling — these are kept strictly
  separate, since no single public dataset is assumed to contain both)

If a suitable public longitudinal dataset isn't legally downloadable
automatically, the architecture supports importing a properly
formatted CSV instead (also Phase 2).

## Installation

Requires **Python 3.11+**.

```bash
git clone <this-repo-url>
cd digital-wound-twin

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env             # optional — defaults work out of the box
```

## Running locally

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (typically `http://localhost:8501`).
The **Dashboard** page shows the live build-status checklist and a
system health check (required packages installed, expected
directories present). Feature pages in the sidebar currently display
an honest "not implemented yet — arriving in Phase N" notice rather
than fake functionality.

> Training scripts for the segmentation model (Phase 4) and the
> healing model (Phase 8) will be documented here once those phases
> land.

## Running tests

```bash
pytest
```

Phase 1 ships one fully-implemented test file, `tests/test_health.py`
(configuration and phase-tracker sanity checks), plus explicit
`pytest.skip(...)` stubs for feature areas that don't exist yet
(`test_data.py`, `test_segmentation.py`, `test_measurements.py`,
`test_twin.py`, `test_simulation.py`). Run `pytest --collect-only` to
see the full planned test surface, including skips.

## Project structure

```
digital-wound-twin/
├── app.py                      # Streamlit entry point: sidebar + dashboard + health check
├── config/
│   └── settings.py             # Paths, metadata, medical disclaimer, phase tracker
├── data/                       # No real data committed — see data/README.md
├── models/                     # No checkpoints committed — see models/README.md
├── src/                        # Application logic (package skeleton; filled in per phase)
│   ├── data/                   # Phase 2 — dataset loading, preprocessing, validation
│   ├── vision/                 # Phases 3-5 — preprocessing, segmentation, measurements
│   ├── features/               # Phases 5/8 — image & clinical feature engineering
│   ├── prediction/              # Phase 8 — healing model, inference, uncertainty
│   ├── twin/                   # Phases 6/7/9 — twin state, timeline, simulation
│   ├── database/               # Phase 6 — SQLAlchemy models + repository
│   ├── visualization/          # Phases 3-10 — Plotly chart helpers
│   └── reporting/              # Phase 11 — PDF report generation
├── pages/                      # Streamlit multipage app — one file per feature area
├── notebooks/                  # Exploratory notebooks, added per phase — see notebooks/README.md
├── tests/                      # pytest suite (1 real file + honest skip stubs today)
├── assets/screenshots/         # Added once there's a real UI to screenshot
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Limitations

- **Phase 1 only implements the scaffold.** No image analysis, no
  prediction, no simulation exists yet — see
  [Build status](#build-status).
- No dataset has been selected or verified yet (Phase 2).
- Everything in this README beyond "Build status" describes the
  *target* architecture, not current behavior.

## Ethical considerations

- This system does not diagnose wounds and does not recommend
  treatments — outputs are always labeled as research/educational
  model outputs or simulations.
- No personally identifiable information is collected; wounds are
  tracked by an auto-generated anonymous ID.
- Uploaded images are not sent to external services and are not
  persisted unless the user explicitly opts in.
- Dataset licenses and usage terms are documented before any dataset
  is used, and real clinical datasets are never fabricated or
  misrepresented.
- Model uncertainty is surfaced explicitly; the app never states a
  false-precision claim like "95% certain this wound will heal."

## Future work

See the [Build status](#build-status) table — everything not yet
checked off is future work, tracked phase-by-phase rather than as a
vague backlog.

## Citation

A citation entry (with authorship, dataset citations, and any
relevant references) will be added once the project includes trained
models and a specific dataset, so it accurately reflects what was
actually used.

## License

Source code is released under the [MIT License](LICENSE). Third-party
datasets and pretrained weights, once added, retain their own
licenses — see `data/README.md` and `models/README.md`.
