"""
Digital Wound Twin — main Streamlit entry point.

This file wires together app-wide configuration, the sidebar, and the
dashboard ("home") view. Feature pages live under `pages/` and are
picked up automatically by Streamlit's built-in multipage mechanism —
no custom router is implemented here.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import streamlit as st

# Make the project root importable (so `from config import settings`
# works regardless of the working directory Streamlit was launched from).
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import settings  # noqa: E402

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title=settings.APP_NAME,
    page_icon="🩹",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------
# "Core" packages are required for the app running today (Phase 1).
# "Future" packages are documented dependencies for later phases; we
# check them too so the dashboard can show real install status instead
# of silently assuming they'll be there when needed.
CORE_PACKAGES = [
    ("streamlit", "UI framework"),
    ("pandas", "Tabular data handling"),
    ("numpy", "Numerical computing"),
    ("PIL", "Image I/O (Pillow)"),
    ("plotly", "Interactive charts"),
    ("sqlalchemy", "Database ORM"),
    ("dotenv", "Environment configuration"),
]

FUTURE_PACKAGES = [
    ("cv2", "OpenCV — image preprocessing (Phase 3)"),
    ("torch", "PyTorch — segmentation model (Phase 4)"),
    ("torchvision", "Segmentation model utilities (Phase 4)"),
    ("sklearn", "scikit-learn — healing model (Phase 8)"),
    ("xgboost", "XGBoost — healing model (Phase 8)"),
    ("reportlab", "PDF report generation (Phase 11)"),
]


def _check_import(module_name: str) -> tuple[bool, str]:
    try:
        importlib.import_module(module_name)
        return True, "installed"
    except ImportError as exc:
        return False, str(exc)


def run_health_check() -> dict:
    """Check filesystem layout and package availability.

    Never raises: a missing optional dependency should be visible in
    the UI, not crash the app, per the project's error-handling
    requirements. Required directories are created if missing.
    """
    dir_results = []
    for directory in settings.REQUIRED_DIRS:
        directory.mkdir(parents=True, exist_ok=True)
        dir_results.append(
            {
                "path": str(directory.relative_to(settings.BASE_DIR)),
                "exists": directory.exists(),
            }
        )

    core_results = [
        {"package": name, "purpose": purpose, "available": _check_import(name)[0]}
        for name, purpose in CORE_PACKAGES
    ]
    future_results = [
        {"package": name, "purpose": purpose, "available": _check_import(name)[0]}
        for name, purpose in FUTURE_PACKAGES
    ]

    return {
        "directories": dir_results,
        "core_packages": core_results,
        "future_packages": future_results,
    }


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
def render_sidebar() -> None:
    with st.sidebar:
        st.markdown(f"## 🩹 {settings.APP_NAME}")
        st.caption(settings.APP_TAGLINE)
        st.divider()
        st.markdown(
            "**Navigation**\n\n"
            "🏠 Dashboard *(this page)*\n\n"
            "Feature pages appear above as they are implemented — see "
            "the phase checklist below for what is live today."
        )
        st.divider()
        st.warning(settings.MEDICAL_DISCLAIMER, icon="⚠️")


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------
def render_dashboard() -> None:
    st.title(f"🩹 {settings.APP_NAME}")
    st.markdown(f"*{settings.APP_TAGLINE}*")

    st.error(f"**Disclaimer:** {settings.MEDICAL_DISCLAIMER}", icon="🚫")

    st.divider()

    st.subheader("Build status")
    st.caption(
        "This project is built incrementally, one phase at a time. A "
        "module is only marked complete once it works against real "
        "data — nothing here is a placeholder pretending to function."
    )

    total = len(settings.PROJECT_PHASES)
    done = sum(p.implemented for p in settings.PROJECT_PHASES)
    st.progress(done / total, text=f"{done}/{total} phases implemented")

    cols = st.columns(3)
    for i, phase in enumerate(settings.PROJECT_PHASES):
        with cols[i % 3]:
            icon = "✅" if phase.implemented else "⏳"
            with st.container(border=True):
                st.markdown(f"{icon} **Phase {phase.number}: {phase.name}**")
                st.caption(phase.description)

    st.divider()

    st.subheader("System health check")
    results = run_health_check()

    hc_cols = st.columns(2)
    with hc_cols[0]:
        st.markdown("**Core dependencies (required now)**")
        for pkg in results["core_packages"]:
            icon = "🟢" if pkg["available"] else "🔴"
            st.markdown(f"{icon} `{pkg['package']}` — {pkg['purpose']}")

    with hc_cols[1]:
        st.markdown("**Future dependencies (land with later phases)**")
        for pkg in results["future_packages"]:
            icon = "🟢" if pkg["available"] else "⚪"
            st.markdown(f"{icon} `{pkg['package']}` — {pkg['purpose']}")

    with st.expander("Filesystem check"):
        for d in results["directories"]:
            icon = "🟢" if d["exists"] else "🔴"
            st.markdown(f"{icon} `{d['path']}/`")

    core_ok = all(p["available"] for p in results["core_packages"])
    if core_ok:
        st.success("All core dependencies are available. The app is ready to run.", icon="✅")
    else:
        st.error(
            "Some core dependencies are missing. Run `pip install -r requirements.txt` "
            "and reload the app.",
            icon="🔴",
        )

    st.divider()
    with st.expander("About this project"):
        st.markdown(
            "Digital Wound Twin is an undergraduate AI + computational-biology "
            "portfolio project. It demonstrates a digital-twin architecture — "
            "computer vision, machine learning, longitudinal data modeling, "
            "and simulation — applied, strictly in a research/educational "
            "capacity, to wound-healing monitoring.\n\n"
            "It does not diagnose wounds and does not provide treatment "
            "recommendations. See `README.md` for dataset sources, "
            "licensing, architecture, and ethical considerations."
        )


def main() -> None:
    render_sidebar()
    render_dashboard()


if __name__ == "__main__":
    main()
