from pathlib import Path

import pandas as pd
import streamlit as st


DATA_PATH = Path(__file__).resolve().with_name("iris.csv")


@st.cache_data
def load_iris_data():
    return pd.read_csv(DATA_PATH)


def render_title():
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at 8% 0%, rgba(129, 140, 248, 0.16), transparent 30%),
                #f5f7fc;
            color: #172033;
            font-family: "Segoe UI", sans-serif;
        }
        [data-testid="stHeader"] {
            background: transparent;
        }
        .block-container {
            max-width: 900px;
            padding-top: 2.4rem;
            padding-bottom: 3rem;
        }
        .hero-card {
            position: relative;
            overflow: hidden;
            padding: 2.25rem 2.5rem;
            margin-bottom: 1.5rem;
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 26px;
            color: #ffffff;
            background: linear-gradient(125deg, #111a34 0%, #263768 58%, #5b5fe8 100%);
            box-shadow: 0 20px 48px rgba(35, 48, 105, 0.18);
        }
        .hero-card::after {
            position: absolute;
            right: -42px;
            bottom: -110px;
            width: 260px;
            height: 260px;
            border: 1px solid rgba(255, 255, 255, 0.16);
            border-radius: 50%;
            content: "";
            box-shadow: 0 0 0 30px rgba(255, 255, 255, 0.04),
                        0 0 0 60px rgba(255, 255, 255, 0.035);
        }
        .hero-eyebrow {
            margin-bottom: 0.65rem;
            color: #c7d2fe;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.16em;
            text-transform: uppercase;
        }
        .hero-card h1 {
            position: relative;
            z-index: 1;
            margin: 0;
            color: #ffffff;
            font-size: clamp(2.1rem, 6vw, 3.15rem);
            font-weight: 750;
            letter-spacing: -0.045em;
            line-height: 1.08;
        }
        .hero-card p {
            position: relative;
            z-index: 1;
            max-width: 560px;
            margin: 0.8rem 0 0;
            color: #dbe4ff;
            font-size: 1rem;
            line-height: 1.6;
        }
        div[data-testid="stMetric"] {
            padding: 1rem 1.1rem;
            border: 1px solid #e7eaf3;
            border-radius: 17px;
            background: rgba(255, 255, 255, 0.88);
            box-shadow: 0 8px 24px rgba(35, 48, 105, 0.06);
        }
        div[data-testid="stMetricLabel"] p {
            color: #65708a;
            font-size: 0.82rem;
            font-weight: 600;
        }
        div[data-testid="stMetricValue"] {
            color: #202b49;
            font-weight: 750;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #e5e9f3;
            border-radius: 22px;
            background: rgba(255, 255, 255, 0.92);
            box-shadow: 0 14px 34px rgba(35, 48, 105, 0.07);
        }
        div[data-testid="stNumberInput"] input,
        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
            border-radius: 11px;
            border-color: #dce2ef;
            background-color: #fbfcff;
        }
        div[data-testid="stNumberInput"] input {
            color: #111827 !important;
            -webkit-text-fill-color: #111827 !important;
            caret-color: #4f46e5;
        }
        div[data-testid="stFormSubmitButton"] button {
            min-height: 2.8rem;
            border: 0;
            border-radius: 12px;
            color: #ffffff;
            background: linear-gradient(110deg, #4f46e5, #6366f1);
            font-weight: 700;
            box-shadow: 0 8px 18px rgba(79, 70, 229, 0.2);
            transition: transform 120ms ease, box-shadow 120ms ease;
        }
        div[data-testid="stFormSubmitButton"] button:hover {
            transform: translateY(-1px);
            box-shadow: 0 11px 22px rgba(79, 70, 229, 0.28);
        }
        div[data-testid="stExpander"] {
            overflow: hidden;
            border: 1px solid #e5e9f3;
            border-radius: 17px;
            background: rgba(255, 255, 255, 0.82);
        }
        </style>
        <section class="hero-card">
            <div class="hero-eyebrow">✦ Everyday math, made easy</div>
            <h1>Simple Calculator</h1>
            <p>A clean, simple space for your everyday calculations.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

def render_dataset():
    try:
        df = load_iris_data()
    except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
        st.error(f"Could not load iris.csv: {error}")
        return

    rows, columns = df.shape
    species_count = df["Species"].nunique() if "Species" in df else 0
    average_petal_length = (
        df["PetalLengthCm"].mean() if "PetalLengthCm" in df else None
    )
    stats = st.columns(3)
    stats[0].metric("Flower records", f"{rows:,}")
    stats[1].metric("Species", f"{species_count}")
    if average_petal_length is not None:
        stats[2].metric("Avg. petal length", f"{average_petal_length:.1f} cm")
    else:
        stats[2].metric("CSV columns", f"{columns}")

    st.markdown("## 🌸 Kaggle Iris Dataset")
    st.caption(
        "Loaded automatically from iris.csv as a pandas DataFrame · "
        "[Iris Species dataset](https://www.kaggle.com/datasets/uciml/iris)."
    )
    st.markdown(f"**DataFrame shape:** `{df.shape}` · {rows} rows × {columns} columns")
    if "Species" in df:
        st.bar_chart(df["Species"].value_counts())
    st.markdown("### 📋 Dataset Preview")
    st.dataframe(df, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    st.set_page_config(page_title="Iris Dataset", page_icon="🌸", layout="centered")
    render_title()
    render_dataset()
