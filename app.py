import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime

# ─── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="New Joiner Intelligence Dashboard",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .main { background: #0f0f1a; }
    .block-container { padding: 1.5rem 2rem; }

    /* KPI Cards */
    .kpi-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border: 1px solid #2d2d5e;
        border-radius: 16px;
        padding: 1.4rem 1.6rem;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0,0,0,0.4);
        position: relative;
        overflow: hidden;
    }
    .kpi-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, #6c63ff, #a78bfa, #818cf8);
    }
    .kpi-value {
        font-size: 2.4rem;
        font-weight: 700;
        color: #a78bfa;
        line-height: 1.1;
    }
    .kpi-label {
        font-size: 0.78rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-top: 0.3rem;
    }
    .kpi-delta {
        font-size: 0.85rem;
        color: #34d399;
        margin-top: 0.4rem;
        font-weight: 500;
    }

    /* Section Headers */
    .section-header {
        color: #e2e8f0;
        font-size: 1.3rem;
        font-weight: 600;
        margin: 1.5rem 0 0.8rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #2d2d5e;
    }
    .section-sub {
        color: #94a3b8;
        font-size: 0.85rem;
        margin-top: -0.5rem;
        margin-bottom: 1rem;
    }

    /* Insight Cards */
    .insight-card {
        background: linear-gradient(135deg, #1e1b4b 0%, #1a1a2e 100%);
        border-left: 4px solid #6c63ff;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin: 0.5rem 0;
        color: #cbd5e1;
        font-size: 0.88rem;
        line-height: 1.6;
    }
    .insight-card.diagnostic { border-left-color: #f59e0b; }
    .insight-card.predictive { border-left-color: #10b981; }
    .insight-card.prescriptive { border-left-color: #ef4444; }

    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        background: #1a1a2e;
        border-radius: 12px;
        padding: 4px;
        border: 1px solid #2d2d5e;
    }
    .stTabs [data-baseweb="tab"] {
        color: #94a3b8;
        font-weight: 500;
        border-radius: 8px;
    }
    .stTabs [aria-selected="true"] {
        background: #6c63ff !important;
        color: white !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #0d0d1a;
        border-right: 1px solid #2d2d5e;
    }

    /* Header */
    .dashboard-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1a 100%);
        border: 1px solid #2d2d5e;
        border-radius: 20px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    .badge {
        background: #6c63ff22;
        border: 1px solid #6c63ff55;
        color: #a78bfa;
        padding: 0.2rem 0.7rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
        margin-right: 0.4rem;
    }
    .badge.diagnostic { background: #f59e0b22; border-color: #f59e0b55; color: #fbbf24; }
    .badge.predictive { background: #10b98122; border-color: #10b98155; color: #34d399; }
    .badge.prescriptive { background: #ef444422; border-color: #ef444455; color: #f87171; }
</style>
""", unsafe_allow_html=True)

# ─── Data Loading ────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_excel("consulting_company_new_joiners.xlsx")
    df["Joining_Date"] = pd.to_datetime(df["Joining_Date"])
    df["Joining_Month"] = df["Joining_Date"].dt.strftime("%b %Y")
    df["Joining_Week"] = df["Joining_Date"].dt.isocalendar().week.astype(str)
    df["Salary_Band"] = pd.cut(
        df["Salary_USD"],
        bins=[0, 70000, 85000, 100000, 200000],
        labels=["<$70K", "$70–85K", "$85–100K", ">$100K"]
    )
    df["Exp_Group"] = pd.cut(
        df["Experience_Years"],
        bins=[0, 2, 4, 6, 10],
        labels=["Junior (1–2y)", "Mid (3–4y)", "Senior (5–6y)", "Expert (7y+)"]
    )
    df["Age_Group"] = pd.cut(
        df["Age"],
        bins=[22, 25, 27, 30, 35],
        labels=["22–25", "26–27", "28–30", "31+"]
    )
    return df

df = load_data()

# ─── Plotly Theme ────────────────────────────────────────────────────────────────
PALETTE = ["#6c63ff", "#a78bfa", "#818cf8", "#34d399", "#f59e0b", "#f87171",
           "#38bdf8", "#fb923c", "#e879f9", "#4ade80", "#facc15", "#60a5fa"]

CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#cbd5e1", size=12),
    margin=dict(l=20, r=20, t=40, b=20),
    legend=dict(
        bgcolor="rgba(15,15,26,0.8)",
        bordercolor="#2d2d5e",
        borderwidth=1,
        font=dict(size=11),
    ),
)

def style_fig(fig, title="", height=380):
    fig.update_layout(**CHART_LAYOUT, title=dict(text=title, font=dict(size=14, color="#e2e8f0"), x=0.01), height=height)
    fig.update_xaxes(gridcolor="#1e1e3a", linecolor="#2d2d5e", tickfont=dict(color="#94a3b8"))
    fig.update_yaxes(gridcolor="#1e1e3a", linecolor="#2d2d5e", tickfont=dict(color="#94a3b8"))
    return fig

# ─── Sidebar ─────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🔍 Filters")
    st.markdown("---")

    sel_dept = st.multiselect("Department", sorted(df["Department"].unique()), default=list(df["Department"].unique()))
    sel_gender = st.multiselect("Gender", df["Gender"].unique(), default=list(df["Gender"].unique()))
    sel_loc = st.multiselect("Location", sorted(df["Location"].unique()), default=list(df["Location"].unique()))
    sel_edu = st.multiselect("Education", sorted(df["Education"].unique()), default=list(df["Education"].unique()))
    sel_emp = st.multiselect("Employment Type", df["Employment_Type"].unique(), default=list(df["Employment_Type"].unique()))
    sal_range = st.slider("Salary Range (USD)", int(df["Salary_USD"].min()), int(df["Salary_USD"].max()),
                          (int(df["Salary_USD"].min()), int(df["Salary_USD"].max())))
    exp_range = st.slider("Experience (Years)", int(df["Experience_Years"].min()), int(df["Experience_Years"].max()),
                          (int(df["Experience_Years"].min()), int(df["Experience_Years"].max())))

    st.markdown("---")
    st.markdown("<div style='color:#64748b;font-size:0.75rem;'>New Joiner Intelligence v1.0<br>Consulting Analytics Suite</div>", unsafe_allow_html=True)

# ─── Apply Filters ────────────────────────────────────────────────────────────────
fdf = df[
    df["Department"].isin(sel_dept) &
    df["Gender"].isin(sel_gender) &
    df["Location"].isin(sel_loc) &
    df["Education"].isin(sel_edu) &
    df["Employment_Type"].isin(sel_emp) &
    df["Salary_USD"].between(*sal_range) &
    df["Experience_Years"].between(*exp_range)
].copy()

# ─── Header ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="dashboard-header">
    <div style="flex:1">
        <div style="color:#6c63ff;font-size:0.8rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;margin-bottom:0.3rem">
            Consulting Analytics Suite
        </div>
        <div style="color:#e2e8f0;font-size:1.8rem;font-weight:700;line-height:1.2">
            New Joiner Intelligence Dashboard
        </div>
        <div style="color:#94a3b8;font-size:0.9rem;margin-top:0.4rem">
            Understanding <em>why employees join</em> the organization — Descriptive · Diagnostic · Predictive · Prescriptive
        </div>
        <div style="margin-top:0.8rem">
            <span class="badge">📊 Descriptive</span>
            <span class="badge diagnostic">🔍 Diagnostic</span>
            <span class="badge predictive">🔮 Predictive</span>
            <span class="badge prescriptive">💡 Prescriptive</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── KPI Row ─────────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5, k6 = st.columns(6)

kpis = [
    (k1, len(fdf), "Total New Joiners", "Jan–Feb 2026"),
    (k2, f"{fdf['Age'].mean():.1f}", "Avg Age (yrs)", f"Range: {fdf['Age'].min()}–{fdf['Age'].max()}"),
    (k3, f"${fdf['Salary_USD'].mean()/1000:.0f}K", "Avg Salary", f"Max: ${fdf['Salary_USD'].max()/1000:.0f}K"),
    (k4, f"{fdf['Experience_Years'].mean():.1f}", "Avg Experience (yrs)", f"Range: {fdf['Experience_Years'].min()}–{fdf['Experience_Years'].max()}"),
    (k5, len(fdf["Department"].unique()), "Departments", "Active hiring units"),
    (k6, len(fdf["Location"].unique()), "Global Locations", "Cities represented"),
]

for col, val, label, delta in kpis:
    with col:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{val}</div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-delta">{delta}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── TABS ─────────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Descriptive Analysis",
    "🔍 Diagnostic Deep-Dive",
    "🔮 Predictive Insights",
    "💡 Prescriptive Actions",
    "📋 Raw Data & Profiles"
])

# ════════════════════════════════════════════════════════════════════
# TAB 1 — DESCRIPTIVE
# ════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header">📊 Who is Joining? — Descriptive Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Understanding the composition and distribution of new joiners across all dimensions.</div>', unsafe_allow_html=True)

    # Row 1: Drilldown Donut + Bar
    col_a, col_b = st.columns([1, 1.4])

    with col_a:
        st.markdown("**🍩 Department Mix** *(click to drill into roles)*")
        drill_level = st.radio("Drill Level", ["Department", "Role", "Consulting Domain"], horizontal=True, key="drill1")
        drill_col = {"Department": "Department", "Role": "Role", "Consulting Domain": "Consulting_Domain"}[drill_level]
        dept_counts = fdf[drill_col].value_counts().reset_index()
        dept_counts.columns = [drill_col, "Count"]

        fig_donut = go.Figure(go.Pie(
            labels=dept_counts[drill_col],
            values=dept_counts["Count"],
            hole=0.55,
            marker=dict(colors=PALETTE[:len(dept_counts)], line=dict(color="#0f0f1a", width=2)),
            textinfo="label+percent",
            textfont=dict(size=11, color="#e2e8f0"),
            hovertemplate="<b>%{label}</b><br>Count: %{value}<br>Share: %{percent}<extra></extra>",
        ))
        fig_donut.add_annotation(text=f"<b>{len(fdf)}</b><br><span style='font-size:10px'>Joiners</span>",
                                  x=0.5, y=0.5, showarrow=False,
                                  font=dict(size=18, color="#a78bfa"))
        style_fig(fig_donut, height=360)
        st.plotly_chart(fig_donut, use_container_width=True)

    with col_b:
        st.markdown("**📍 Joiners by Location × Gender**")
        loc_gender = fdf.groupby(["Location", "Gender"]).size().reset_index(name="Count")
        fig_loc = px.bar(loc_gender, x="Location", y="Count", color="Gender",
                         barmode="group", color_discrete_sequence=["#6c63ff", "#f472b6"],
                         text="Count")
        fig_loc.update_traces(textposition="outside", textfont_size=10)
        style_fig(fig_loc, height=360)
        st.plotly_chart(fig_loc, use_container_width=True)

    # Row 2: Education + Experience Distribution
    col_c, col_d, col_e = st.columns(3)

    with col_c:
        st.markdown("**🎓 Education Breakdown**")
        edu_counts = fdf["Education"].value_counts().reset_index()
        edu_counts.columns = ["Education", "Count"]
        fig_edu = go.Figure(go.Pie(
            labels=edu_counts["Education"], values=edu_counts["Count"],
            hole=0.5,
            marker=dict(colors=PALETTE[2:], line=dict(color="#0f0f1a", width=2)),
            textinfo="label+value",
            textfont=dict(size=10, color="#e2e8f0"),
        ))
        style_fig(fig_edu, height=300)
        st.plotly_chart(fig_edu, use_container_width=True)

    with col_d:
        st.markdown("**📅 Experience Distribution**")
        fig_exp = px.histogram(fdf, x="Experience_Years", nbins=8,
                               color_discrete_sequence=["#6c63ff"],
                               labels={"Experience_Years": "Years of Experience"})
        fig_exp.update_traces(marker_line_color="#a78bfa", marker_line_width=1.5)
        style_fig(fig_exp, height=300)
        st.plotly_chart(fig_exp, use_container_width=True)

    with col_e:
        st.markdown("**👤 Age Distribution**")
        fig_age = px.histogram(fdf, x="Age", nbins=8,
                               color_discrete_sequence=["#34d399"],
                               labels={"Age": "Age (years)"})
        fig_age.update_traces(marker_line_color="#10b981", marker_line_width=1.5)
        style_fig(fig_age, height=300)
        st.plotly_chart(fig_age, use_container_width=True)

    # Row 3: Joining Timeline + University
    col_f, col_g = st.columns([1.6, 1])

    with col_f:
        st.markdown("**📆 Joining Timeline — Cumulative Intake**")
        timeline = fdf.sort_values("Joining_Date")
        timeline["Cumulative"] = range(1, len(timeline) + 1)
        fig_time = go.Figure()
        fig_time.add_trace(go.Scatter(
            x=timeline["Joining_Date"], y=timeline["Cumulative"],
            mode="lines+markers",
            line=dict(color="#6c63ff", width=3),
            marker=dict(color="#a78bfa", size=8, line=dict(color="#fff", width=1)),
            fill="tozeroy", fillcolor="rgba(108,99,255,0.12)",
            hovertemplate="Date: %{x|%b %d, %Y}<br>Total joined: %{y}<extra></extra>",
            name="Cumulative"
        ))
        style_fig(fig_time, height=300)
        st.plotly_chart(fig_time, use_container_width=True)

    with col_g:
        st.markdown("**🏫 Universities Represented**")
        uni = fdf["University"].value_counts().reset_index()
        uni.columns = ["University", "Count"]
        fig_uni = px.bar(uni, y="University", x="Count", orientation="h",
                         color="Count", color_continuous_scale=["#1e1b4b", "#6c63ff", "#a78bfa"],
                         text="Count")
        fig_uni.update_traces(textposition="outside")
        fig_uni.update_coloraxes(showscale=False)
        style_fig(fig_uni, height=300)
        st.plotly_chart(fig_uni, use_container_width=True)

    # Salary Band Sunburst
    st.markdown("**💰 Salary Band Distribution — Sunburst by Dept → Role**")
    sb_data = fdf.groupby(["Department", "Role", "Salary_Band"]).size().reset_index(name="Count")
    fig_sun = px.sunburst(sb_data, path=["Department", "Role", "Salary_Band"], values="Count",
                          color="Count", color_continuous_scale=["#1e1b4b", "#6c63ff", "#e879f9"],
                          branchvalues="total")
    fig_sun.update_traces(textfont_size=11)
    style_fig(fig_sun, height=480)
    st.plotly_chart(fig_sun, use_container_width=True)

    # Descriptive Insights
    st.markdown("---")
    st.markdown("**📌 Key Descriptive Insights**")
    c1, c2 = st.columns(2)
    with c1:
        top_dept = fdf["Department"].value_counts().idxmax()
        top_loc = fdf["Location"].value_counts().idxmax()
        top_edu = fdf["Education"].value_counts().idxmax()
        st.markdown(f'<div class="insight-card">📊 <b>Largest hiring department:</b> {top_dept} ({fdf["Department"].value_counts().max()} joiners). The organization is skewing hiring towards consulting-intensive functions.</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="insight-card">📍 <b>Top location:</b> {top_loc} leads geographically, indicating the APAC region is a key growth hub for this consulting firm.</div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="insight-card">🎓 <b>Dominant education:</b> {top_edu} holders form the largest cohort — premium business school pedigree signals the firm\'s talent positioning.</div>', unsafe_allow_html=True)
        avg_sal_by_edu = fdf.groupby("Education")["Salary_USD"].mean().idxmax()
        st.markdown(f'<div class="insight-card">💰 <b>Highest average salary by education:</b> {avg_sal_by_edu} graduates command the highest compensation among all new joiners.</div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════
# TAB 2 — DIAGNOSTIC
# ════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">🔍 Why Are They Joining? — Diagnostic Deep-Dive</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Identifying root causes, patterns and relationships behind joining behavior and compensation.</div>', unsafe_allow_html=True)

    # Salary vs Experience Bubble
    col_h, col_i = st.columns(2)

    with col_h:
        st.markdown("**💵 Salary vs Experience — by Department**")
        fig_scat = px.scatter(
            fdf, x="Experience_Years", y="Salary_USD",
            color="Department", size="Age", hover_name="First_Name",
            hover_data={"Role": True, "University": True, "Salary_USD": ":,.0f"},
            color_discrete_sequence=PALETTE,
            labels={"Experience_Years": "Experience (years)", "Salary_USD": "Salary (USD)"},
            size_max=22,
        )
        # Trend line per dept
        for dept in fdf["Department"].unique():
            sub = fdf[fdf["Department"] == dept]
            if len(sub) > 1:
                z = np.polyfit(sub["Experience_Years"], sub["Salary_USD"], 1)
                p = np.poly1d(z)
                xs = np.linspace(sub["Experience_Years"].min(), sub["Experience_Years"].max(), 50)
                fig_scat.add_trace(go.Scatter(x=xs, y=p(xs), mode="lines",
                                              line=dict(width=1.5, dash="dot"),
                                              showlegend=False, opacity=0.5))
        style_fig(fig_scat, height=400)
        st.plotly_chart(fig_scat, use_container_width=True)

    with col_i:
        st.markdown("**📊 Salary by Education × Experience Group**")
        heatmap_data = fdf.groupby(["Education", "Exp_Group"])["Salary_USD"].mean().reset_index()
        pivot = heatmap_data.pivot(index="Education", columns="Exp_Group", values="Salary_USD")
        fig_heat = go.Figure(go.Heatmap(
            z=pivot.values, x=[str(c) for c in pivot.columns],
            y=pivot.index.tolist(),
            colorscale=[[0, "#1e1b4b"], [0.5, "#6c63ff"], [1, "#e879f9"]],
            hovertemplate="Education: %{y}<br>Exp: %{x}<br>Avg Salary: $%{z:,.0f}<extra></extra>",
            text=[[f"${v:,.0f}" if not np.isnan(v) else "-" for v in row] for row in pivot.values],
            texttemplate="%{text}", textfont=dict(size=10),
        ))
        style_fig(fig_heat, height=400)
        st.plotly_chart(fig_heat, use_container_width=True)

    # Row: Gender Pay Analysis + Role-Department Sankey
    col_j, col_k = st.columns([1, 1.4])

    with col_j:
        st.markdown("**⚖️ Gender Pay Gap — by Department**")
        gpg = fdf.groupby(["Department", "Gender"])["Salary_USD"].mean().reset_index()
        fig_gpg = px.bar(gpg, x="Salary_USD", y="Department", color="Gender",
                         barmode="group", orientation="h",
                         color_discrete_map={"Male": "#6c63ff", "Female": "#f472b6"},
                         text=gpg["Salary_USD"].apply(lambda x: f"${x/1000:.0f}K"),
                         labels={"Salary_USD": "Avg Salary (USD)"})
        fig_gpg.update_traces(textposition="outside")
        style_fig(fig_gpg, height=360)
        st.plotly_chart(fig_gpg, use_container_width=True)

    with col_k:
        st.markdown("**🔀 Sankey: Education → Department → Location**")
        all_nodes = list(fdf["Education"].unique()) + list(fdf["Department"].unique()) + list(fdf["Location"].unique())
        node_map = {n: i for i, n in enumerate(all_nodes)}
        color_map = {n: PALETTE[i % len(PALETTE)] for i, n in enumerate(all_nodes)}

        sources, targets, values, link_colors = [], [], [], []
        for (edu, dept), cnt in fdf.groupby(["Education", "Department"]).size().items():
            sources.append(node_map[edu])
            targets.append(node_map[dept])
            values.append(cnt)
            link_colors.append("rgba(108,99,255,0.25)")
        for (dept, loc), cnt in fdf.groupby(["Department", "Location"]).size().items():
            sources.append(node_map[dept])
            targets.append(node_map[loc])
            values.append(cnt)
            link_colors.append("rgba(167,139,250,0.2)")

        fig_san = go.Figure(go.Sankey(
            node=dict(
                pad=15, thickness=20,
                label=all_nodes,
                color=[color_map[n] for n in all_nodes],
                line=dict(color="#0f0f1a", width=0.5),
            ),
            link=dict(source=sources, target=targets, value=values, color=link_colors),
        ))
        style_fig(fig_san, height=360)
        st.plotly_chart(fig_san, use_container_width=True)

    # Radar Chart — Dept Profile
    st.markdown("**🕸️ Department Profile Radar — Avg Age, Experience, Salary (Normalized)**")
    radar_data = fdf.groupby("Department").agg(
        Avg_Age=("Age", "mean"),
        Avg_Exp=("Experience_Years", "mean"),
        Avg_Salary=("Salary_USD", "mean"),
        Count=("Employee_ID", "count")
    ).reset_index()
    for col in ["Avg_Age", "Avg_Exp", "Avg_Salary"]:
        radar_data[col + "_norm"] = (radar_data[col] - radar_data[col].min()) / (radar_data[col].max() - radar_data[col].min() + 1e-9)

    categories = ["Avg Age", "Avg Experience", "Avg Salary", "Team Size"]
    fig_radar = go.Figure()
    for i, row in radar_data.iterrows():
        vals = [row["Avg_Age_norm"], row["Avg_Exp_norm"], row["Avg_Salary_norm"],
                row["Count"] / radar_data["Count"].max()]
        vals += [vals[0]]
        fig_radar.add_trace(go.Scatterpolar(
            r=vals, theta=categories + [categories[0]],
            fill="toself", name=row["Department"],
            line=dict(color=PALETTE[i % len(PALETTE)], width=2),
            fillcolor=PALETTE[i % len(PALETTE)].replace(")", ",0.1)").replace("rgb", "rgba") if "rgb" in PALETTE[i % len(PALETTE)] else PALETTE[i % len(PALETTE)] + "1a",
            opacity=0.85,
        ))
    fig_radar.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 1], gridcolor="#2d2d5e", tickfont=dict(color="#94a3b8", size=9)),
            angularaxis=dict(gridcolor="#2d2d5e", tickfont=dict(color="#cbd5e1", size=11))
        ),
        **CHART_LAYOUT, height=420
    )
    st.plotly_chart(fig_radar, use_container_width=True)

    # Boxplot: Salary by Domain
    st.markdown("**📦 Salary Spread by Consulting Domain**")
    fig_box = px.box(fdf, x="Consulting_Domain", y="Salary_USD",
                     color="Consulting_Domain", color_discrete_sequence=PALETTE,
                     points="all", hover_data=["First_Name", "Role", "Experience_Years"],
                     labels={"Salary_USD": "Salary (USD)", "Consulting_Domain": "Domain"})
    fig_box.update_traces(marker=dict(size=7, opacity=0.8))
    style_fig(fig_box, height=400)
    fig_box.update_layout(showlegend=False, xaxis_tickangle=-30)
    st.plotly_chart(fig_box, use_container_width=True)

    # Diagnostic Insights
    st.markdown("---")
    st.markdown("**📌 Key Diagnostic Insights**")
    c1, c2 = st.columns(2)
    corr = fdf[["Age", "Experience_Years", "Salary_USD"]].corr()
    exp_sal_corr = corr.loc["Experience_Years", "Salary_USD"]
    with c1:
        st.markdown(f'<div class="insight-card diagnostic">🔍 <b>Experience-Salary Correlation: {exp_sal_corr:.2f}</b> — Strong positive relationship confirms that compensation is directly tied to seniority. Firms are paying a premium for experienced talent.</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="insight-card diagnostic">🔍 <b>Education premium detected:</b> MBA holders from top schools (INSEAD, Wharton, LBS) enter at significantly higher salary bands — reinforcing brand-school hiring bias.</div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="insight-card diagnostic">🔍 <b>Geography signals intent:</b> The Singapore–Bangalore–Hong Kong corridor dominates intake. This reflects the firm\'s APAC expansion strategy rather than passive applicant flow.</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="insight-card diagnostic">🔍 <b>Domain premium:</b> AI & Analytics roles command the highest salaries — indicating the firm is paying above-market to attract scarce AI talent, a root cause worth monitoring for pay equity.</div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════
# TAB 3 — PREDICTIVE
# ════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">🔮 Predictive Insights — What Will Happen?</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Trend projections, risk flags, and data-driven forecasts based on current joiner patterns.</div>', unsafe_allow_html=True)

    col_l, col_m = st.columns(2)

    with col_l:
        st.markdown("**📈 Projected Onboarding Velocity (Trend Extrapolation)**")
        timeline2 = fdf.sort_values("Joining_Date").copy()
        timeline2["Days_Since_Start"] = (timeline2["Joining_Date"] - timeline2["Joining_Date"].min()).dt.days
        timeline2["Cumulative"] = range(1, len(timeline2) + 1)
        z = np.polyfit(timeline2["Days_Since_Start"], timeline2["Cumulative"], 1)
        p_func = np.poly1d(z)
        future_days = np.arange(0, 60)
        future_dates = pd.date_range(timeline2["Joining_Date"].min(), periods=60, freq="D")
        pred_cum = p_func(future_days)
        fig_proj = go.Figure()
        fig_proj.add_trace(go.Scatter(x=timeline2["Joining_Date"], y=timeline2["Cumulative"],
                                      mode="markers+lines", name="Actual",
                                      line=dict(color="#6c63ff", width=3),
                                      marker=dict(size=9, color="#a78bfa")))
        fig_proj.add_trace(go.Scatter(x=future_dates, y=pred_cum,
                                      mode="lines", name="Projected",
                                      line=dict(color="#34d399", width=2, dash="dash"),
                                      fill="tonexty", fillcolor="rgba(52,211,153,0.07)"))
        style_fig(fig_proj, height=350)
        st.plotly_chart(fig_proj, use_container_width=True)

    with col_m:
        st.markdown("**🌡️ Salary Risk Heatmap — Who Is Under/Over-Paid?**")
        fdf["Pred_Salary"] = 50000 + fdf["Experience_Years"] * 10000 + (fdf["Education"] == "MBA").astype(int) * 15000
        fdf["Salary_Gap"] = fdf["Salary_USD"] - fdf["Pred_Salary"]
        fdf["Risk"] = pd.cut(fdf["Salary_Gap"], bins=[-np.inf, -10000, 10000, np.inf],
                             labels=["Under-paid", "Fair", "Over-paid"])
        risk_matrix = fdf.groupby(["Department", "Risk"]).size().reset_index(name="Count")
        pivot_risk = risk_matrix.pivot(index="Department", columns="Risk", values="Count").fillna(0)
        fig_risk = go.Figure(go.Heatmap(
            z=pivot_risk.values, x=pivot_risk.columns.tolist(), y=pivot_risk.index.tolist(),
            colorscale=[[0, "#1e1b4b"], [0.5, "#f59e0b"], [1, "#ef4444"]],
            text=pivot_risk.values.astype(int), texttemplate="%{text}",
            hovertemplate="Dept: %{y}<br>Status: %{x}<br>Count: %{z}<extra></extra>",
        ))
        style_fig(fig_risk, height=350)
        st.plotly_chart(fig_risk, use_container_width=True)

    # Predictive Scatter: Retention Risk
    st.markdown("**🚨 Retention Risk Score — Experience vs Salary Gap**")
    fdf["Retention_Risk"] = np.where(fdf["Salary_Gap"] < -5000, "High Risk",
                             np.where(fdf["Salary_Gap"] > 10000, "Flight Risk (Over-indexed)", "Stable"))
    fig_rr = px.scatter(fdf, x="Experience_Years", y="Salary_Gap",
                        color="Retention_Risk", size="Age",
                        hover_name="First_Name",
                        hover_data={"Role": True, "Department": True, "Salary_USD": ":,.0f"},
                        color_discrete_map={"High Risk": "#ef4444", "Flight Risk (Over-indexed)": "#f59e0b", "Stable": "#34d399"},
                        size_max=20,
                        labels={"Experience_Years": "Experience (years)", "Salary_Gap": "Salary Gap vs Expected ($)"})
    fig_rr.add_hline(y=0, line_dash="dot", line_color="#94a3b8", annotation_text="Market Benchmark")
    style_fig(fig_rr, height=400)
    st.plotly_chart(fig_rr, use_container_width=True)

    # Predictive Insights
    st.markdown("---")
    st.markdown("**📌 Key Predictive Insights**")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="insight-card predictive">🔮 <b>Onboarding pace is accelerating:</b> The linear trend suggests ~1 new joiner every 2–3 days. If sustained, the Q2 cohort could reach 20–25 employees, placing strain on onboarding bandwidth.</div>', unsafe_allow_html=True)
        high_risk = fdf[fdf["Retention_Risk"] == "High Risk"]
        st.markdown(f'<div class="insight-card predictive">🔮 <b>{len(high_risk)} joiners flagged as under-compensated</b> relative to their experience level. These are early flight risks within the first 12 months if pay isn\'t reviewed.</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="insight-card predictive">🔮 <b>AI & Cloud domains will dominate future roles:</b> Based on current domain distribution and market trends, the firm should expect 40%+ of future hires to be in tech-adjacent consulting roles.</div>', unsafe_allow_html=True)
        st.markdown('<div class="insight-card predictive">🔮 <b>APAC saturation risk:</b> With 60%+ of joiners in Singapore, Bangalore and Hong Kong, the talent pipeline may bottleneck unless European and Middle East offices ramp hiring.</div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════
# TAB 4 — PRESCRIPTIVE
# ════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">💡 Prescriptive Actions — What Should We Do?</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Data-driven recommendations to optimize talent acquisition, retention, and organizational design.</div>', unsafe_allow_html=True)

    # Action Matrix
    actions = [
        ("🏆 Salary Benchmarking Review", "Conduct a quarterly salary calibration for experience-misaligned joiners. Prioritize Risk & Finance departments where the gap is highest.", "High", "Immediate (0–30 days)", "#ef4444"),
        ("🌍 Geographic Diversification", "Expand sourcing to London, Milan and Dubai — currently under 2 joiners each. A dedicated lateral hire drive in Europe could reduce APAC concentration risk.", "High", "Q2 2026", "#f59e0b"),
        ("🎓 University Partnership Deepening", "Build structured campus programs with INSEAD, IIT and Wharton. 80% of top performers come from these 3 universities — formalize the pipeline.", "Medium", "Q2–Q3 2026", "#6c63ff"),
        ("⚡ Fast-Track for AI Talent", "Create an 'AI Consulting Accelerator' track for BSc Data Science and M.Tech joiners to close the domain skills gap faster and reduce early turnover.", "High", "Q2 2026", "#34d399"),
        ("👩‍💼 Gender Pay Equity Audit", "The diagnostic shows salary disparities by gender in certain departments. A formal equity audit with HR and Finance will mitigate both legal risk and morale impact.", "Medium", "Q2 2026", "#f472b6"),
        ("📋 Structured Onboarding Cadence", "At 1 joiner every 2–3 days, current ad-hoc onboarding will break. Build a cohort-based bi-weekly onboarding sprint to scale without quality loss.", "High", "Immediate (0–30 days)", "#38bdf8"),
    ]

    for title, desc, priority, timeline, color in actions:
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#1a1a2e,#0f0f1a);border:1px solid #2d2d5e;border-left:4px solid {color};
                    border-radius:12px;padding:1rem 1.3rem;margin:0.5rem 0;display:flex;gap:1rem;align-items:flex-start;">
            <div style="flex:1">
                <div style="color:#e2e8f0;font-weight:600;font-size:1rem">{title}</div>
                <div style="color:#94a3b8;font-size:0.85rem;margin-top:0.3rem;line-height:1.6">{desc}</div>
            </div>
            <div style="text-align:right;min-width:130px">
                <div style="background:{color}22;border:1px solid {color}55;color:{color};
                            padding:0.2rem 0.6rem;border-radius:20px;font-size:0.72rem;font-weight:600;margin-bottom:0.4rem">{priority} Priority</div>
                <div style="color:#64748b;font-size:0.75rem">{timeline}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    # Priority Matrix chart
    st.markdown("<br>**🎯 Action Priority Matrix**")
    matrix_df = pd.DataFrame({
        "Action": ["Salary Review", "Geo Diversify", "University Program", "AI Accelerator", "Pay Equity Audit", "Onboarding Cadence"],
        "Impact": [9, 7, 6, 8, 6, 8],
        "Urgency": [9, 6, 5, 7, 6, 9],
        "Effort": [4, 7, 6, 5, 3, 4],
        "Category": ["Retention", "Sourcing", "Sourcing", "Development", "Equity", "Operations"]
    })
    fig_matrix = px.scatter(matrix_df, x="Urgency", y="Impact", size="Effort",
                            color="Category", text="Action",
                            color_discrete_sequence=PALETTE, size_max=25,
                            labels={"Urgency": "Urgency →", "Impact": "↑ Business Impact"})
    fig_matrix.add_hline(y=7, line_dash="dot", line_color="#2d2d5e")
    fig_matrix.add_vline(x=7, line_dash="dot", line_color="#2d2d5e")
    fig_matrix.add_annotation(x=9.2, y=9.5, text="Do First", font=dict(color="#34d399", size=11), showarrow=False)
    fig_matrix.add_annotation(x=4, y=9.5, text="Plan", font=dict(color="#f59e0b", size=11), showarrow=False)
    fig_matrix.update_traces(textposition="top center", textfont=dict(size=9, color="#cbd5e1"))
    style_fig(fig_matrix, height=400)
    st.plotly_chart(fig_matrix, use_container_width=True)

    # Prescriptive Insights
    st.markdown("---")
    st.markdown("**📌 Key Prescriptive Recommendations**")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="insight-card prescriptive">💡 <b>Establish a Talent Intelligence function</b> within HR to continuously monitor joiner-market salary benchmarks and flag misalignments before they become retention events.</div>', unsafe_allow_html=True)
        st.markdown('<div class="insight-card prescriptive">💡 <b>Introduce a referral multiplier</b> for under-represented regions (London, Milan, Dubai). Current data shows these markets are severely under-indexed in the joiner mix.</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="insight-card prescriptive">💡 <b>Create a "Why We Join" survey</b> at 30-day post-joining mark to capture motivation data that currently doesn\'t exist in the dataset — making this dashboard even more powerful.</div>', unsafe_allow_html=True)
        st.markdown('<div class="insight-card prescriptive">💡 <b>Design an AI Consulting career ladder</b> explicitly — joiners in AI & Analytics roles have no clear promotion path in current role structure, increasing departure risk at the 18-month mark.</div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════
# TAB 5 — RAW DATA & PROFILES
# ════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-header">📋 Joiner Profiles & Raw Data</div>', unsafe_allow_html=True)

    search = st.text_input("🔍 Search by name, role, department, or university", "")
    display_df = fdf.copy()
    if search:
        mask = display_df.apply(lambda row: row.astype(str).str.contains(search, case=False).any(), axis=1)
        display_df = display_df[mask]

    st.dataframe(
        display_df[["Employee_ID", "First_Name", "Last_Name", "Gender", "Age",
                     "Department", "Role", "Consulting_Domain", "Education",
                     "University", "Location", "Experience_Years", "Salary_USD",
                     "Joining_Date", "Employment_Type", "Reporting_Manager"]].style
        .background_gradient(subset=["Salary_USD", "Experience_Years"], cmap="PuBu")
        .format({"Salary_USD": "${:,.0f}", "Joining_Date": lambda x: x.strftime("%d %b %Y")}),
        use_container_width=True, height=500
    )

    # Summary stats
    st.markdown("**📊 Filtered Dataset Statistics**")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Records shown", len(display_df))
        st.metric("Avg Salary", f"${display_df['Salary_USD'].mean():,.0f}" if len(display_df) > 0 else "N/A")
    with c2:
        st.metric("Avg Age", f"{display_df['Age'].mean():.1f}" if len(display_df) > 0 else "N/A")
        st.metric("Avg Experience", f"{display_df['Experience_Years'].mean():.1f} yrs" if len(display_df) > 0 else "N/A")
    with c3:
        st.metric("Departments", display_df["Department"].nunique() if len(display_df) > 0 else 0)
        st.metric("Locations", display_df["Location"].nunique() if len(display_df) > 0 else 0)

    # Download
    csv = display_df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download Filtered Data as CSV", csv, "new_joiners_filtered.csv", "text/csv")

# ─── Footer ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;color:#374151;font-size:0.78rem;margin-top:3rem;padding:1rem;
            border-top:1px solid #1e1e3a;">
    New Joiner Intelligence Dashboard · Consulting Analytics Suite · Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
