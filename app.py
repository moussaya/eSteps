import json
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Zero Family Clinic · Nutrition",
    page_icon="🌿",
    layout="wide",
)

st.markdown(
    """
    <style>
        header[data-testid="stHeader"] {
            background: transparent !important;
            height: 2.2rem !important;
        }
        header[data-testid="stHeader"] > div:first-child {
            visibility: hidden;
        }
        .stApp { background: #f7f4ee; color: #1d2b24; }
        .block-container { max-width: 1140px; padding: 0.45rem 1.2rem 1.4rem; }
        div[data-testid="stVerticalBlock"] > div { gap: 0.42rem; }
        .top-bar {
            display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
            background: #eef3ee; border: 1px solid #d5e0d7; border-radius: 12px; padding: 0.65rem 1rem;
        }
        .top-bar h1 { margin: 0; font-size: 1.28rem; font-weight: 700; color: #1d4231; }
        .top-sub { font-size: 0.84rem; color: #4d6157; }
        .pill {
            background: #1d4231; color: #f7f4ee; font-size: 0.76rem; font-weight: 600;
            padding: 0.25rem 0.65rem; border-radius: 999px;
        }
        .kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; }
        .kpi {
            background: #ffffff; border: 1px solid #e4dfd5; border-radius: 10px; padding: 0.58rem 0.78rem;
        }
        .kpi-lbl { font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.05em; color: #67746d; }
        .kpi-val { font-size: 1.22rem; font-weight: 700; color: #1d4231; line-height: 1.2; }
        .kpi-sub { font-size: 0.76rem; color: #9a5b1e; }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: #ffffff;
            border: 1px solid #e4dfd5 !important;
            border-radius: 12px !important;
            padding: 0.65rem 0.9rem !important;
        }
        .card-title {
            font-size: 0.9rem; font-weight: 700; color: #1d4231; margin: 0 0 0.35rem 0;
        }
        .rule {
            background: #fbf4e8; border-left: 3px solid #c27d2c; color: #543614;
            padding: 0.45rem 0.7rem; border-radius: 6px; font-size: 0.84rem; margin-bottom: 0.35rem;
        }
        .dna-box {
            background: #eef3ef; border: 1px solid #8da396; border-left: 4px solid #1d4231;
            color: #1d2b24; padding: 0.65rem 0.9rem; border-radius: 10px; font-size: 0.84rem;
            line-height: 1.45; width: calc(100% - 11rem); box-sizing: border-box;
        }
        @media (max-width: 900px) {
            .kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); }
            .dna-box { width: 100%; }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_steps(path: str = "hedi_daily_steps.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["phase"] = pd.cut(
        df["date"],
        bins=[
            pd.Timestamp("2026-08-31"),
            pd.Timestamp("2026-09-30"),
            pd.Timestamp("2026-10-31"),
            pd.Timestamp("2026-12-31"),
        ],
        labels=["September (baseline)", "October (post-fall)", "November (recovery)"],
    )
    return df


try:
    df = load_steps()
except FileNotFoundError:
    st.error("Place `hedi_daily_steps.csv` in the same folder as `app.py`.")
    st.stop()

defaults = {
    "full_name": "Hedi Mansour",
    "dob": "14/03/1955",
    "file_id": "ZFC-0417",
    "visit_date": "25/11/2026",
    "height_cm": 172,
    "weight_now": 68.0,
    "weight_6m": 74.0,
    "unplanned_loss": True,
    "meals_per_day": 2,
    "appetite": "Less than before",
    "chewing_issues": True,
    "chewing_note": "dentures hurt",
    "fall_6m": True,
    "fall_count": 1,
    "dna_quarantined": True,
    "dietitian_note": "",
    "dietitian_approved": False,
}
for k, v in defaults.items():
    st.session_state.setdefault(k, v)

st.markdown(
    f"""
    <div class="top-bar">
        <div>
            <h1>Zero Family Clinic · Nutrition</h1>
            <div class="top-sub">{st.session_state.full_name} · File {st.session_state.file_id} · Visit {st.session_state.visit_date}</div>
        </div>
        <span class="pill">App suggests · Dietitian decides</span>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_clinic, tab_form = st.tabs(["Clinician view", "Patient form"])

with tab_clinic:
    f1, f2 = st.columns([2.4, 1])
    phase_filter = f1.radio(
        "Period",
        ["All (90d)", "September (baseline)", "October (post-fall)", "November (recovery)"],
        horizontal=True,
        label_visibility="collapsed",
    )
    show_unworn = f2.checkbox("Show unworn insole days", value=True)

    dff = df if phase_filter == "All (90d)" else df[df["phase"] == phase_filter]
    bmi = st.session_state.weight_now / ((st.session_state.height_cm / 100) ** 2)
    weight_pct = ((st.session_state.weight_now - st.session_state.weight_6m) / st.session_state.weight_6m) * 100
    mean_steps = dff["steps"].mean()

    st.markdown(
        f"""
        <div class="kpis">
            <div class="kpi"><div class="kpi-lbl">Weight (6m)</div><div class="kpi-val">{st.session_state.weight_now:.0f} kg</div><div class="kpi-sub">{weight_pct:.1f}% vs {st.session_state.weight_6m:.0f} kg</div></div>
            <div class="kpi"><div class="kpi-lbl">BMI</div><div class="kpi-val">{bmi:.1f}</div><div class="kpi-sub">{st.session_state.height_cm} cm</div></div>
            <div class="kpi"><div class="kpi-lbl">Mean steps</div><div class="kpi-val">{mean_steps:,.0f}</div><div class="kpi-sub">{phase_filter}</div></div>
            <div class="kpi"><div class="kpi-lbl">Meals / day</div><div class="kpi-val">{st.session_state.meals_per_day}</div><div class="kpi-sub">{st.session_state.appetite}</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        st.markdown('<div class="card-title">Daily step count (smart insole)</div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=dff["date"],
                y=dff["steps"],
                mode="lines+markers",
                name="Steps / day",
                line=dict(color="#2c6e4f", width=2),
                marker=dict(size=4.5, color="#2c6e4f"),
                hovertemplate="<b>%{x|%d/%m}</b> · %{y:,.0f} steps<extra></extra>",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=dff["date"],
                y=dff["steps"].rolling(7, min_periods=1).mean(),
                mode="lines",
                name="7-day avg",
                line=dict(color="#c27d2c", width=2.4),
                hovertemplate="<b>%{x|%d/%m}</b> · 7d avg: %{y:,.0f}<extra></extra>",
            )
        )
        falls = dff[dff["event"].fillna("").str.contains("fall", case=False)]
        if not falls.empty:
            fig.add_trace(
                go.Scatter(
                    x=falls["date"],
                    y=falls["steps"],
                    mode="markers+text",
                    name="Fall",
                    text=["Fall"],
                    textposition="top center",
                    marker=dict(size=10, color="#b8332a", symbol="diamond"),
                )
            )
        if show_unworn:
            unworn = dff[dff["insole_worn_h"] == 0]
            if not unworn.empty:
                fig.add_trace(
                    go.Scatter(
                        x=unworn["date"],
                        y=[0] * len(unworn),
                        mode="markers",
                        name="Unworn insole",
                        marker=dict(size=7.5, color="#7d8c84", symbol="x"),
                    )
                )
        fig.update_layout(
            height=250,
            template="plotly_white",
            paper_bgcolor="#ffffff",
            plot_bgcolor="#ffffff",
            margin=dict(t=6, r=8, b=18, l=44),
            legend=dict(orientation="h", y=1.14, x=0, font=dict(size=11)),
            yaxis=dict(title="Steps", gridcolor="#efeae0"),
            xaxis=dict(gridcolor="#efeae0"),
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    left, right = st.columns([1.15, 1])
    with left:
        with st.container(border=True):
            st.markdown('<div class="card-title">Suggested flags (3 rules — human review required)</div>', unsafe_allow_html=True)
            flags = []
            if weight_pct <= -5 or st.session_state.unplanned_loss:
                flags.append(f"<b>1. Weight loss:</b> {weight_pct:.1f}% over 6 months (threshold ≥ 5%).")
            if st.session_state.appetite != "Normal" and (st.session_state.chewing_issues or st.session_state.meals_per_day < 3):
                flags.append(f"<b>2. Intake barrier:</b> reduced appetite, {st.session_state.meals_per_day} meals/day, {st.session_state.chewing_note}.")
            if st.session_state.fall_6m:
                flags.append(f"<b>3. Mobility risk:</b> {st.session_state.fall_count} recent fall(s) — check gait &amp; home safety.")
            if not flags:
                flags.append("No automatic flags triggered under current thresholds.")
            for f in flags:
                st.markdown(f'<div class="rule">{f}</div>', unsafe_allow_html=True)

    with right:
        with st.container(border=True):
            st.markdown('<div class="card-title">Dietitian decision</div>', unsafe_allow_html=True)
            st.session_state.dietitian_note = st.text_area(
                "Plan note",
                value=st.session_state.dietitian_note,
                height=68,
                label_visibility="collapsed",
                placeholder="Nutrition plan, lab check request, or referral…",
            )
            c_btn1, c_btn2 = st.columns(2)
            if c_btn1.button("Approve review", type="primary", use_container_width=True):
                st.session_state.dietitian_approved = True
                st.success("Review approved by dietitian.")
            export_payload = {
                "patient_file": st.session_state.file_id,
                "dna_used_for_targets": False,
                "weight_change_pct_6m": round(weight_pct, 2),
                "bmi": round(bmi, 1),
                "approved": st.session_state.dietitian_approved,
                "note": st.session_state.dietitian_note,
            }
            c_btn2.download_button(
                "Export JSON",
                data=json.dumps(export_payload, indent=2),
                file_name=f"{st.session_state.file_id}_review.json",
                mime="application/json",
                use_container_width=True,
            )

    st.markdown(
        """
        <div class="dna-box">
            <b>Consumer DNA report (GeneStep) — Quarantined:</b> excluded from protein and calorie target calculations.
            ACTN3 (XX, limited evidence), VDR (Ff, limited-to-moderate), MTHFR (CT, moderate) are non-diagnostic wellness
            markers; any follow-up requires physician judgment and standard labs.
        </div>
        """,
        unsafe_allow_html=True,
    )

with tab_form:
    with st.container(border=True):
        st.markdown('<div class="card-title">Nutrition form (live sync with clinician view)</div>', unsafe_allow_html=True)
        with st.form("nutrition_form"):
            c1, c2 = st.columns(2)
            with c1:
                st.session_state.full_name = st.text_input("Full name", st.session_state.full_name)
                st.session_state.dob = st.text_input("Date of birth", st.session_state.dob)
                st.session_state.height_cm = st.number_input("Height (cm)", 100, 220, int(st.session_state.height_cm))
                st.session_state.weight_now = st.number_input("Current weight (kg)", 30.0, 200.0, float(st.session_state.weight_now))
                st.session_state.weight_6m = st.number_input("Weight 6 months ago (kg)", 30.0, 200.0, float(st.session_state.weight_6m))
                st.session_state.unplanned_loss = st.checkbox("Unplanned weight loss", value=st.session_state.unplanned_loss)
            with c2:
                st.session_state.meals_per_day = st.number_input("Meals per day", 0, 8, int(st.session_state.meals_per_day))
                st.session_state.appetite = st.selectbox(
                    "Appetite",
                    ["Normal", "Less than before"],
                    index=0 if st.session_state.appetite == "Normal" else 1,
                )
                st.session_state.chewing_issues = st.checkbox("Chewing / denture problems", value=st.session_state.chewing_issues)
                st.session_state.chewing_note = st.text_input("Chewing note", st.session_state.chewing_note)
                st.session_state.fall_6m = st.checkbox("Fall in the last 6 months", value=st.session_state.fall_6m)
                st.session_state.fall_count = st.number_input("Falls count (6m)", 0, 20, int(st.session_state.fall_count))
                st.session_state.dna_quarantined = st.checkbox("Attach DNA report in quarantine (never used for targets)", value=True, disabled=True)
            if st.form_submit_button("Save changes", type="primary"):
                st.success("Updated clinician view.")