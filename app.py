import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Transacted — Dubai Real Estate",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

*, *::before, *::after { font-family: 'Inter', sans-serif !important; box-sizing: border-box; }

/* Hide default Streamlit elements for a cleaner look */
[data-testid="collapsedControl"], #MainMenu, header, footer { display: none !important; visibility: hidden !important; }

.stApp { background: #090912; }

.block-container { padding: 0 2rem 4rem 2rem !important; max-width: 100% !important; }

/* ── NAVBAR ── */
.navbar {
    position: sticky; top: 0; z-index: 1000;
    background: rgba(9,9,18,0.92);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(255,255,255,0.06);
    padding: 0 48px;
    height: 60px;
    display: flex; align-items: center; justify-content: space-between;
    margin: 0 -2rem 2.5rem -2rem;
}
.nav-logo { font-size: 20px; font-weight: 900; color: #fff; letter-spacing: -0.5px; }
.nav-logo span { color: #00d49a; }
.nav-tag {
    background: rgba(0,212,154,0.12);
    border: 1px solid rgba(0,212,154,0.25);
    color: #00d49a;
    font-size: 10px; font-weight: 700;
    padding: 3px 8px; border-radius: 20px;
    margin-left: 8px; letter-spacing: 0.5px;
    vertical-align: middle;
}

/* ── RADIO NAV ── */
div[data-testid="stHorizontalBlock"] > div:last-child div[role="radiogroup"] { gap: 2px !important; }
div[role="radiogroup"] label {
    background: transparent !important; border: none !important;
    color: #555 !important; font-size: 13px !important;
    font-weight: 600 !important; padding: 6px 16px !important;
    border-radius: 8px !important; transition: all 0.15s !important;
    cursor: pointer !important;
}
div[role="radiogroup"] label:hover { background: rgba(255,255,255,0.05) !important; color: #ccc !important; }
div[role="radiogroup"] [aria-checked="true"] { background: rgba(0,212,154,0.1) !important; color: #00d49a !important; }

/* ── SEARCH BOX ── */
.stSelectbox > div > div {
    background: #0f0f1c !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 12px !important; color: #fff !important;
    font-size: 14px !important; min-height: 50px !important;
    transition: border-color 0.2s !important;
}
.stSelectbox > div > div:focus-within {
    border-color: #00d49a !important;
    box-shadow: 0 0 0 3px rgba(0,212,154,0.1) !important;
}
.stSelectbox label { display: none !important; }
.stSelectbox svg { color: #444 !important; }

/* ── PAGE TITLES ── */
.pg-title { font-size: 28px; font-weight: 800; color: #fff; letter-spacing: -0.8px; margin-bottom: 4px; }
.pg-sub { font-size: 13px; color: #444; margin-bottom: 28px; }

/* ── STAT CARDS ── */
.scard {
    background: #0f0f1c;
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px; padding: 20px 22px;
    height: 100%; position: relative; overflow: hidden;
    transition: border-color 0.2s;
}
.scard::before {
    content: ''; position: absolute;
    top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, #00d49a, transparent);
    opacity: 0;
    transition: opacity 0.2s;
}
.scard:hover::before { opacity: 1; }
.scard:hover { border-color: rgba(0,212,154,0.2); }
.scard-label { font-size: 10px; font-weight: 700; letter-spacing: 1.2px; text-transform: uppercase; color: #3a3a55; margin-bottom: 10px; }
.scard-value { font-size: 21px; font-weight: 800; color: #fff; letter-spacing: -0.5px; margin-bottom: 5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.scard-sub { font-size: 11px; color: #333; }

/* ── BED CARDS ── */
.bcard {
    background: #0f0f1c;
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px; padding: 20px 12px;
    text-align: center; cursor: pointer;
    transition: all 0.2s; position: relative; overflow: hidden;
}
.bcard:hover { border-color: rgba(0,212,154,0.35); background: #0d1f1a; transform: translateY(-2px); }
.bcard-icon { font-size: 24px; margin-bottom: 10px; display: block; }
.bcard-label { font-size: 9px; font-weight: 700; letter-spacing: 1.2px; text-transform: uppercase; color: #3a3a55; margin-bottom: 8px; }
.bcard-price { font-size: 16px; font-weight: 800; color: #00d49a; letter-spacing: -0.3px; margin-bottom: 4px; }
.bcard-deals { font-size: 11px; color: #2a2a40; }

/* ── PROJECT HEADER ── */
.proj-name { font-size: 30px; font-weight: 900; color: #fff; letter-spacing: -1px; margin-bottom: 6px; }
.proj-meta { font-size: 13px; color: #3a3a55; margin-bottom: 22px; }
.proj-meta b { color: #555; font-weight: 600; }

/* ── TAGS ── */
.ptag {
    display: inline-block; padding: 4px 11px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px; font-size: 11px; font-weight: 600;
    color: #555; margin-right: 6px;
}
.ptag-green { background: rgba(0,212,154,0.1); border-color: rgba(0,212,154,0.25); color: #00d49a; }
.ptag-amber { background: rgba(255,170,0,0.1); border-color: rgba(255,170,0,0.25); color: #ffaa00; }

/* ── SECTION HEADER ── */
.sec-hd { font-size: 12px; font-weight: 700; color: #2a2a40; text-transform: uppercase; letter-spacing: 1px; margin: 28px 0 14px; }

/* ── DIVIDER ── */
.hdivider { border: none; border-top: 1px solid rgba(255,255,255,0.05); margin: 24px 0; }

/* ── CHART BOX ── */
.cbox { background: #0f0f1c; border: 1px solid rgba(255,255,255,0.06); border-radius: 14px; padding: 20px 18px; }
.cbox-title { font-size: 11px; font-weight: 700; color: #2a2a40; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 4px; }

/* ── DATAFRAME ── */
[data-testid="stDataFrame"] > div { border-radius: 12px !important; border: 1px solid rgba(255,255,255,0.06) !important; }
.stDataFrame th { background: #0f0f1c !important; color: #3a3a55 !important; font-size: 10px !important; font-weight: 700 !important; text-transform: uppercase !important; letter-spacing: 0.5px !important; border-bottom: 1px solid rgba(255,255,255,0.06) !important; }
.stDataFrame td { background: #090912 !important; color: #bbb !important; font-size: 13px !important; border-bottom: 1px solid rgba(255,255,255,0.03) !important; }

/* ── COMPARE TABLE ── */
.ctable { width: 100%; border-collapse: collapse; border-radius: 14px; overflow: hidden; border: 1px solid rgba(255,255,255,0.06); }
.ctable th { background: #0f0f1c; color: #3a3a55; font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.8px; padding: 14px 18px; text-align: left; border-bottom: 1px solid rgba(255,255,255,0.06); }
.ctable tr:nth-child(even) td { background: #0b0b17; }
.ctable td { padding: 13px 18px; font-size: 13px; color: #666; background: #090912; border-bottom: 1px solid rgba(255,255,255,0.03); }
.ctable td.metric { font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; color: #2a2a40; }
.ctable td.val { font-weight: 700; color: #ddd; font-size: 14px; }

/* ── SELECT BOX FOR COMPARE ── */
.stSelectbox > label { color: #3a3a55 !important; font-size: 11px !important; font-weight: 700 !important; text-transform: uppercase !important; letter-spacing: 0.8px !important; display: block !important; }

/* scrollbar */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: #090912; }
::-webkit-scrollbar-thumb { background: #1a1a2e; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #2a2a3d; }
</style>
""", unsafe_allow_html=True)

# DATA HANDLING


# Cache the dataset loading to improve app performance
@st.cache_data
def load_data():
    """Reads the CSV dataset, cleans missing values, and processes column data types."""
    df = pd.read_csv("/Users/apple/Transacted/transactions-2026-03-05.csv")
    df = df.dropna(subset=['TRANS_VALUE', 'ACTUAL_AREA'])
    df = df[(df['TRANS_VALUE'] > 10_000) & (df['ACTUAL_AREA'] > 10)]
    df = df[df['TRANS_VALUE'] < 100_000_000]  # remove outliers
    df['PRICE_PER_SQFT'] = (df['TRANS_VALUE'] / df['ACTUAL_AREA']) * 0.0929  # sqm → sqft
    df = df[df['PRICE_PER_SQFT'] < 10_000]  # remove price/sqft outliers
    df['INSTANCE_DATE'] = pd.to_datetime(df['INSTANCE_DATE'], errors='coerce')
    df = df.dropna(subset=['INSTANCE_DATE'])
    df['PROJECT_EN'] = df['PROJECT_EN'].fillna('Unknown Project')
    df['AREA_EN'] = df['AREA_EN'].fillna('Unknown Area')
    df['ROOMS_EN'] = df['ROOMS_EN'].fillna('-')
    df['IS_OFFPLAN_EN'] = df['IS_OFFPLAN_EN'].fillna('Ready')
    df['IS_FREE_HOLD_EN'] = df['IS_FREE_HOLD_EN'].fillna('Unknown')
    df['USAGE_EN'] = df['USAGE_EN'].fillna('Residential')
    df['Month'] = df['INSTANCE_DATE'].dt.to_period('M').astype(str)
    return df

df = load_data()

# HELPER FUNCTIONS 
# Formatting functions to display currency and numbers gracefully
def abbrev(x):
    if pd.isna(x): return "N/A"
    if x >= 1_000_000: return f"AED {x/1_000_000:.2f}M"
    if x >= 1_000: return f"AED {x/1_000:.0f}K"
    return f"AED {x:,.0f}"

def full(x):
    if pd.isna(x): return "N/A"
    return f"AED {x:,.0f}"

def sqft_fmt(x):
    if pd.isna(x): return "N/A"
    return f"AED {x:,.0f} / sqft"

ROOMS = ["Studio", "1 B/R", "2 B/R", "3 B/R", "4 B/R", "5 B/R"]
C1, C2 = '#00d49a', '#3b82f6'

def chart_base(fig, h=340):
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#3a3a55', family='Inter', size=11),
        margin=dict(t=10, b=30, l=10, r=10), height=h,
        xaxis=dict(showgrid=False, color='#2a2a3d', tickfont=dict(color='#3a3a55', size=11), title=None, linecolor='rgba(255,255,255,0.05)'),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#3a3a55', size=11), title=None, linecolor='rgba(255,255,255,0.03)'),
        legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(color='#555', size=12))
    )
    return fig

def scard(label, value, sub=""):
    return f"""<div class="scard">
        <div class="scard-label">{label}</div>
        <div class="scard-value">{value}</div>
        <div class="scard-sub">{sub}</div>
    </div>"""

# ── SESSION STATE ──
# Initialize default navigation page if it doesn't exist yet
if 'page' not in st.session_state:
    st.session_state.page = 'Home'

# NAVBAR

st.markdown("""
<div class="navbar">
    <div class="nav-logo">Trans<span>acted</span><span class="nav-tag">LIVE DLD DATA</span></div>
</div>
""", unsafe_allow_html=True)

# Layout for the custom top navigation bar
_, mid, nav_col = st.columns([1, 4, 3])
with nav_col:
    # Radio buttons act as our navigation links
    sel = st.radio("", ["Home", "Trends", "Compare", "ROI", "Admin"],
        index=["Home", "Trends", "Compare", "ROI", "Admin"].index(st.session_state.page),
        horizontal=True, key="nav", label_visibility="collapsed")
    if sel != st.session_state.page:
        st.session_state.page = sel
        st.rerun()


# PAGE ROUTING


#  HOME PAGE 
if st.session_state.page == 'Home':

    areas = sorted(df['AREA_EN'].dropna().unique())
    projects = sorted(df['PROJECT_EN'].dropna().unique())
    options = [""] + [f"📍 {a}" for a in areas] + [f"🏢 {p}" for p in projects]

    sel_raw = st.selectbox("", options,
        format_func=lambda x: "🔍   Search by building, community or area..." if x == "" else x,
        label_visibility="collapsed")

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

    # HOMEPAGE DEFAULT VIEW 
    # Shows a searchable list of areas and projects, plus recent transactions and market stats
    if sel_raw == "":
        st.markdown("""
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
            <div style="font-size:18px;font-weight:800;color:#e0e0e0;">Recent Transactions in Dubai</div>
            <div style="font-size:11px;color:#00d49a;font-weight:600;">● LIVE · Updated Mar 2026</div>
        </div>""", unsafe_allow_html=True)

        recent = df.sort_values('INSTANCE_DATE', ascending=False).head(50).copy()
        recent['Date'] = recent['INSTANCE_DATE'].dt.strftime('%d %b %Y')
        recent['Price'] = recent['TRANS_VALUE'].apply(full)
        recent['Type'] = recent['IS_OFFPLAN_EN']

        disp = recent[['PROJECT_EN','AREA_EN','Type','ROOMS_EN','Date','Price']].rename(columns={
            'PROJECT_EN':'Project', 'AREA_EN':'Area', 'ROOMS_EN':'Rooms'})

        # Display the 50 most recent property deals in a clean table format
        st.dataframe(disp, use_container_width=True, hide_index=True,
            column_config={
                "Project": st.column_config.TextColumn("Project", width="large"),
                "Area": st.column_config.TextColumn("Area", width="medium"),
                "Type": st.column_config.TextColumn("Type", width="small"),
                "Rooms": st.column_config.TextColumn("Rooms", width="small"),
                "Date": st.column_config.TextColumn("Date", width="small"),
                "Price": st.column_config.TextColumn("Price", width="medium"),
            })

        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
        csv_home = disp.to_csv(index=False).encode('utf-8')
        st.download_button("Export to CSV", csv_home, "recent_transactions.csv", "text/csv", key="export_home")

        st.markdown("<div class='hdivider'></div>", unsafe_allow_html=True)

        # Quick market stats
        st.markdown('<div class="sec-hd">Dubai Market Snapshot</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(scard("Total Transactions", f"{len(df):,}", "in dataset"), unsafe_allow_html=True)
        c2.markdown(scard("Median Sale Price", abbrev(df['TRANS_VALUE'].median()), "all residential"), unsafe_allow_html=True)
        c3.markdown(scard("Avg Price / sqft", f"AED {df['PRICE_PER_SQFT'].median():,.0f}", "Dubai average"), unsafe_allow_html=True)
        c4.markdown(scard("Active Areas", f"{df['AREA_EN'].nunique()}", "communities tracked"), unsafe_allow_html=True)

    # PROJECT SPECIFIC VIEW 
    # Triggered when a user selects a building or project from the search box
    elif sel_raw.startswith("🏢 "):
        pname = sel_raw.replace("🏢 ", "")
        p = df[df['PROJECT_EN'] == pname].copy()

        area = p['AREA_EN'].mode()[0] if len(p) else "—"
        usage = p['USAGE_EN'].mode()[0] if len(p) else "Residential"
        offplan = p['IS_OFFPLAN_EN'].mode()[0] if len(p) else "Ready"
        fh = "Free Hold" in p['IS_FREE_HOLD_EN'].values
        n = len(p)

        op_tag = f'<span class="ptag-amber">Off-Plan</span>' if offplan == "Off-Plan" else f'<span class="ptag-green">Ready</span>'
        fh_tag = f'<span class="ptag-green">Freehold</span>' if fh else f'<span class="ptag">Non-Freehold</span>'
        us_tag = f'<span class="ptag">{usage}</span>'

        st.markdown(f"""
        <div class="proj-name">{pname}</div>
        <div class="proj-meta">
            <b>{area}</b> &nbsp;·&nbsp; {n:,} transactions
            &nbsp;&nbsp;{op_tag}{us_tag}{fh_tag}
        </div>""", unsafe_allow_html=True)

        # Display key metrics for the project using custom styled 'scards'
        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(scard("Total Transactions", f"{n:,}", "in dataset"), unsafe_allow_html=True)
        c2.markdown(scard("Avg Sale Price", abbrev(p['TRANS_VALUE'].mean()), "all types"), unsafe_allow_html=True)
        c3.markdown(scard("Median Price", abbrev(p['TRANS_VALUE'].median()), "more reliable indicator"), unsafe_allow_html=True)
        c4.markdown(scard("Avg Price / sqft", f"AED {p['PRICE_PER_SQFT'].mean():,.0f}", "per sq ft"), unsafe_allow_html=True)

        st.markdown("<div class='hdivider'></div>", unsafe_allow_html=True)

        # Bedroom cards
        if usage == 'Residential':
            res = p[p['ROOMS_EN'].isin(ROOMS)]
            present = [r for r in ROOMS if r in res['ROOMS_EN'].values]
            avg_r = res.groupby('ROOMS_EN')['TRANS_VALUE'].mean()
            cnt_r = res['ROOMS_EN'].value_counts()

            if present:
                st.markdown('<div class="sec-hd">Average Price by Bedroom Type</div>', unsafe_allow_html=True)
                icons = {"Studio":"🛋️","1 B/R":"🛏️","2 B/R":"🛏️🛏️","3 B/R":"🛏️🛏️🛏️","4 B/R":"🏠","5 B/R":"🏡"}
                cols = st.columns(len(present))
                for i, room in enumerate(present):
                    lbl = "Studio" if room == "Studio" else f"{room.split()[0]} Bed"
                    with cols[i]:
                        st.markdown(f"""<div class="bcard">
                            <span class="bcard-icon">{icons.get(room,'🛏️')}</span>
                            <div class="bcard-label">{lbl}</div>
                            <div class="bcard-price">{abbrev(avg_r[room])}</div>
                            <div class="bcard-deals">{cnt_r[room]:,} deals</div>
                        </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""<div class="scard" style="margin-bottom:16px;">
                <div class="scard-label">Commercial Property</div>
                <div class="scard-value">{sqft_fmt(p['PRICE_PER_SQFT'].mean())}</div>
                <div class="scard-sub">{n} transactions · no bedroom breakdown</div>
            </div>""", unsafe_allow_html=True)

        st.markdown("<div class='hdivider'></div>", unsafe_allow_html=True)

        # Detailed analysis charts: Price distribution and historical volume
        ch1, ch2 = st.columns(2)
        with ch1:
            st.markdown('<div class="cbox">', unsafe_allow_html=True)
            st.markdown('<div class="cbox-title">Avg Price by Room Type</div>', unsafe_allow_html=True)
            rg = p[p['ROOMS_EN'].isin(ROOMS)].groupby('ROOMS_EN', as_index=False)['TRANS_VALUE'].mean()
            if not rg.empty:
                rg['s'] = rg['ROOMS_EN'].apply(lambda x: ROOMS.index(x) if x in ROOMS else 99)
                rg = rg.sort_values('s')
                rg['lbl'] = rg['TRANS_VALUE'].apply(lambda x: f"{x/1e6:.2f}M" if x >= 1e6 else f"{x/1e3:.0f}K")
                fig = px.bar(rg, x='ROOMS_EN', y='TRANS_VALUE', text='lbl', color_discrete_sequence=[C1])
                fig.update_traces(textposition='outside', textfont=dict(color='#555', size=11), marker_line_width=0, marker_cornerradius=4)
                fig = chart_base(fig)
                fig.update_yaxes(tickformat=".2s", showgrid=True)
                st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with ch2:
            st.markdown('<div class="cbox">', unsafe_allow_html=True)
            st.markdown('<div class="cbox-title">Transaction Volume Over Time</div>', unsafe_allow_html=True)
            tc = p.groupby('Month').size().reset_index(name='Count').sort_values('Month')
            if len(tc) > 0:
                fig2 = px.area(tc, x='Month', y='Count', color_discrete_sequence=[C1])
                fig2.update_traces(fill='tozeroy', fillcolor='rgba(0,212,154,0.08)',
                    line=dict(width=2, color=C1), mode='lines+markers',
                    marker=dict(size=5, color=C1))
                fig2 = chart_base(fig2)
                fig2.update_yaxes(tickformat=",")
                st.plotly_chart(fig2, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

    # AREA/COMMUNITY VIEW
    # Triggered when a user selects a community 
    elif sel_raw.startswith("📍 "):
        aname = sel_raw.replace("📍 ", "")
        a = df[df['AREA_EN'] == aname].copy()
        n = len(a)
        nproj = a['PROJECT_EN'].nunique()
        top_proj = a['PROJECT_EN'].value_counts()
        most = top_proj.index[0] if len(top_proj) else "—"
        most_n = int(top_proj.iloc[0]) if len(top_proj) else 0

        st.markdown(f"""
        <div class="proj-name">{aname}</div>
        <div class="proj-meta"><b>Area Overview</b> &nbsp;·&nbsp; {n:,} transactions &nbsp;·&nbsp; {nproj} projects</div>
        """, unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(scard("Avg Price / sqft", f"AED {a['PRICE_PER_SQFT'].mean():,.0f}", "area average"), unsafe_allow_html=True)
        c2.markdown(scard("Most Active Project", most[:20] + ("…" if len(most) > 20 else ""), f"{most_n:,} transactions"), unsafe_allow_html=True)
        c3.markdown(scard("Median Sale Price", abbrev(a['TRANS_VALUE'].median()), "more reliable indicator"), unsafe_allow_html=True)
        c4.markdown(scard("Total Transactions", f"{n:,}", "in dataset"), unsafe_allow_html=True)

        st.markdown("<div class='hdivider'></div>", unsafe_allow_html=True)

        ch1, ch2 = st.columns(2)
        with ch1:
            st.markdown('<div class="cbox">', unsafe_allow_html=True)
            st.markdown('<div class="cbox-title">Avg Price by Room Type</div>', unsafe_allow_html=True)
            rg = a[a['ROOMS_EN'].isin(ROOMS)].groupby('ROOMS_EN', as_index=False)['TRANS_VALUE'].mean()
            if not rg.empty:
                rg['s'] = rg['ROOMS_EN'].apply(lambda x: ROOMS.index(x) if x in ROOMS else 99)
                rg = rg.sort_values('s')
                rg['lbl'] = rg['TRANS_VALUE'].apply(lambda x: f"{x/1e6:.2f}M" if x >= 1e6 else f"{x/1e3:.0f}K")
                fig = px.bar(rg, x='ROOMS_EN', y='TRANS_VALUE', text='lbl', color_discrete_sequence=[C2])
                fig.update_traces(textposition='outside', textfont=dict(color='#555', size=11), marker_line_width=0, marker_cornerradius=4)
                fig = chart_base(fig)
                fig.update_yaxes(tickformat=".2s")
                st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with ch2:
            st.markdown('<div class="cbox">', unsafe_allow_html=True)
            st.markdown('<div class="cbox-title">Top Projects by Transaction Volume</div>', unsafe_allow_html=True)
            tp = top_proj.head(8).reset_index()
            tp.columns = ['Project', 'Count']
            tp = tp.sort_values('Count', ascending=True)
            tp['Project_s'] = tp['Project'].apply(lambda x: x[:28] + '…' if len(x) > 28 else x)
            fig3 = px.bar(tp, y='Project_s', x='Count', orientation='h', text='Count', color_discrete_sequence=[C2])
            fig3.update_traces(textposition='inside', textfont=dict(color='white', size=11), marker_line_width=0, marker_cornerradius=4)
            fig3 = chart_base(fig3, h=320)
            st.plotly_chart(fig3, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<div class='hdivider'></div>", unsafe_allow_html=True)
        st.markdown('<div class="sec-hd">All Projects in this Area</div>', unsafe_allow_html=True)
        pt = a.groupby('PROJECT_EN').agg(
            Transactions=('TRANS_VALUE','count'),
            Avg_Price=('TRANS_VALUE','mean'),
            Median_Price=('TRANS_VALUE','median'),
            Avg_sqft=('PRICE_PER_SQFT','mean')
        ).reset_index().sort_values('Transactions', ascending=False)
        pt['Avg Price'] = pt['Avg_Price'].apply(abbrev)
        pt['Median'] = pt['Median_Price'].apply(abbrev)
        pt['Avg/sqft'] = pt['Avg_sqft'].apply(lambda x: f"AED {x:,.0f}")
        st.dataframe(pt[['PROJECT_EN','Transactions','Avg Price','Median','Avg/sqft']].rename(columns={'PROJECT_EN':'Project'}),
            use_container_width=True, hide_index=True)
            
        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
        csv_area = a.to_csv(index=False).encode('utf-8')
        st.download_button("Export to CSV", csv_area, f"{aname}_transactions.csv", "text/csv", key="export_area")


# TRENDS PAGE
# Visualizes macro-level Dubai real estate market performance
elif st.session_state.page == 'Trends':
    st.markdown('<div class="pg-title">Market Trends</div>', unsafe_allow_html=True)
    st.markdown('<div class="pg-sub">Macro-level analytics across all of Dubai — based on live DLD transaction data</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="cbox">', unsafe_allow_html=True)
        st.markdown('<div class="cbox-title">Top 10 Areas — Avg Price / sqft</div>', unsafe_allow_html=True)
        sd = df.groupby('AREA_EN')['PRICE_PER_SQFT'].mean().nlargest(10).reset_index().sort_values('PRICE_PER_SQFT')
        sd['lbl'] = sd['PRICE_PER_SQFT'].apply(lambda x: f"AED {x:,.0f}")
        fig = px.bar(sd, y='AREA_EN', x='PRICE_PER_SQFT', orientation='h', text='lbl', color_discrete_sequence=[C1])
        fig.update_traces(textposition='inside', textfont=dict(color='white', size=11), marker_line_width=0, marker_cornerradius=4)
        fig = chart_base(fig, h=380)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="cbox">', unsafe_allow_html=True)
        st.markdown('<div class="cbox-title">Top 10 Most Active Areas</div>', unsafe_allow_html=True)
        ad = df['AREA_EN'].value_counts().head(10).reset_index()
        ad.columns = ['Area', 'Count']
        ad = ad.sort_values('Count')
        fig2 = px.bar(ad, y='Area', x='Count', orientation='h', text='Count', color_discrete_sequence=[C2])
        fig2.update_traces(textposition='inside', textfont=dict(color='white', size=11), marker_line_width=0, marker_cornerradius=4)
        fig2 = chart_base(fig2, h=380)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    st.markdown('<div class="cbox">', unsafe_allow_html=True)
    st.markdown('<div class="cbox-title">Monthly Transaction Volume — All Dubai</div>', unsafe_allow_html=True)
    tc = df.groupby('Month').size().reset_index(name='Transactions').sort_values('Month')
    fig3 = px.area(tc, x='Month', y='Transactions', color_discrete_sequence=[C1])
    fig3.update_traces(fill='tozeroy', fillcolor='rgba(0,212,154,0.07)',
        line=dict(width=2, color=C1), mode='lines+markers+text',
        marker=dict(size=5), text=tc['Transactions'],
        textposition='top center', textfont=dict(color='#3a3a55', size=10))
    fig3 = chart_base(fig3, h=280)
    fig3.update_yaxes(tickformat=",")
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="cbox">', unsafe_allow_html=True)
        st.markdown('<div class="cbox-title">Off-Plan vs Ready Split</div>', unsafe_allow_html=True)
        sp = df['IS_OFFPLAN_EN'].value_counts().reset_index()
        sp.columns = ['Type', 'Count']
        fig4 = px.pie(sp, names='Type', values='Count', hole=0.55, color_discrete_sequence=[C1, C2])
        fig4.update_traces(textfont=dict(color='white', size=12), textinfo='percent+label',
            marker=dict(line=dict(color='#090912', width=3)))
        fig4 = chart_base(fig4, h=300)
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c4:
        st.markdown('<div class="cbox">', unsafe_allow_html=True)
        st.markdown('<div class="cbox-title">Avg Price by Room Type — All Dubai</div>', unsafe_allow_html=True)
        rg = df[df['ROOMS_EN'].isin(ROOMS)].groupby('ROOMS_EN', as_index=False)['TRANS_VALUE'].mean()
        rg['s'] = rg['ROOMS_EN'].apply(lambda x: ROOMS.index(x))
        rg = rg.sort_values('s')
        rg['lbl'] = rg['TRANS_VALUE'].apply(lambda x: f"{x/1e6:.2f}M" if x >= 1e6 else f"{x/1e3:.0f}K")
        fig5 = px.bar(rg, x='ROOMS_EN', y='TRANS_VALUE', text='lbl', color_discrete_sequence=['#f59e0b'])
        fig5.update_traces(textposition='outside', textfont=dict(color='#555', size=11), marker_line_width=0, marker_cornerradius=4)
        fig5 = chart_base(fig5, h=300)
        fig5.update_yaxes(tickformat=".2s")
        st.plotly_chart(fig5, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


#  COMPARE PAGE
# Allows side-by-side comparison of two communities across various KPIs
elif st.session_state.page == 'Compare':
    st.markdown('<div class="pg-title">Compare Areas</div>', unsafe_allow_html=True)
    st.markdown('<div class="pg-sub">Side-by-side analysis of two Dubai communities</div>', unsafe_allow_html=True)

    areas = sorted(df['AREA_EN'].dropna().unique())
    d1 = areas.index("DUBAI MARINA") if "DUBAI MARINA" in areas else (areas.index("Dubai Marina") if "Dubai Marina" in areas else 0)
    d2 = areas.index("BUSINESS BAY") if "BUSINESS BAY" in areas else (areas.index("Business Bay") if "Business Bay" in areas else 1)

    c1, c2 = st.columns(2)
    with c1:
        a1 = st.selectbox("Area 1", areas, index=d1)
    with c2:
        a2 = st.selectbox("Area 2", areas, index=d2)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    df1 = df[df['AREA_EN'] == a1]
    df2 = df[df['AREA_EN'] == a2]

    rows = [
        ("Total Transactions", f"{len(df1):,}", f"{len(df2):,}"),
        ("Avg Sale Price", abbrev(df1['TRANS_VALUE'].mean()), abbrev(df2['TRANS_VALUE'].mean())),
        ("Median Sale Price", abbrev(df1['TRANS_VALUE'].median()), abbrev(df2['TRANS_VALUE'].median())),
        ("Avg Price / sqft", f"AED {df1['PRICE_PER_SQFT'].mean():,.0f}", f"AED {df2['PRICE_PER_SQFT'].mean():,.0f}"),
        ("Off-Plan %", f"{(df1['IS_OFFPLAN_EN']=='Off-Plan').mean()*100:.0f}%", f"{(df2['IS_OFFPLAN_EN']=='Off-Plan').mean()*100:.0f}%"),
        ("Unique Projects", f"{df1['PROJECT_EN'].nunique()}", f"{df2['PROJECT_EN'].nunique()}"),
    ]

    st.markdown(f"""
    <table class="ctable">
        <tr>
            <th style="width:28%">Metric</th>
            <th style="color:{C1}">{a1}</th>
            <th style="color:{C2}">{a2}</th>
        </tr>
        {''.join(f'<tr><td class="metric">{r[0]}</td><td class="val">{r[1]}</td><td class="val">{r[2]}</td></tr>' for r in rows)}
    </table>""", unsafe_allow_html=True)

    st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)

    ch1, ch2 = st.columns(2)
    with ch1:
        st.markdown('<div class="cbox">', unsafe_allow_html=True)
        st.markdown('<div class="cbox-title">Avg Price by Room Type — Comparison</div>', unsafe_allow_html=True)
        r1 = df1[df1['ROOMS_EN'].isin(ROOMS)].groupby('ROOMS_EN', as_index=False)['TRANS_VALUE'].mean().assign(Area=a1)
        r2 = df2[df2['ROOMS_EN'].isin(ROOMS)].groupby('ROOMS_EN', as_index=False)['TRANS_VALUE'].mean().assign(Area=a2)
        cmp = pd.concat([r1, r2])
        if not cmp.empty:
            cmp['s'] = cmp['ROOMS_EN'].apply(lambda x: ROOMS.index(x) if x in ROOMS else 99)
            cmp = cmp.sort_values('s')
            cmp['lbl'] = cmp['TRANS_VALUE'].apply(lambda x: f"{x/1e6:.1f}M" if x >= 1e6 else f"{x/1e3:.0f}K")
            fig = px.bar(cmp, x='ROOMS_EN', y='TRANS_VALUE', color='Area', barmode='group',
                text='lbl', color_discrete_sequence=[C1, C2])
            fig.update_traces(textposition='outside', textfont=dict(color='#555', size=10), marker_line_width=0, marker_cornerradius=4)
            fig = chart_base(fig)
            fig.update_layout(legend=dict(orientation="h", y=1.12, font=dict(size=12)))
            fig.update_yaxes(tickformat=".2s")
            st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with ch2:
        st.markdown('<div class="cbox">', unsafe_allow_html=True)
        st.markdown('<div class="cbox-title">Transaction Volume Over Time — Comparison</div>', unsafe_allow_html=True)
        def mth(d, name):
            return d.groupby('Month').size().reset_index(name='Count').assign(Area=name)
        tc2 = pd.concat([mth(df1, a1), mth(df2, a2)]).sort_values('Month')
        fig2 = px.line(tc2, x='Month', y='Count', color='Area', markers=True, color_discrete_sequence=[C1, C2])
        fig2.update_traces(line=dict(width=2), marker=dict(size=5))
        fig2 = chart_base(fig2)
        fig2.update_layout(legend=dict(orientation="h", y=1.12, font=dict(size=12)))
        fig2.update_yaxes(tickformat=",")
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


# ROI CALCULATOR PAGE
# Basic tool to estimate potential rental yields and returns
elif st.session_state.page == 'ROI':
    st.markdown('<div class="pg-title">ROI Calculator</div>', unsafe_allow_html=True)
    st.markdown('<div class="pg-sub">Estimate your real estate returns based on standard Dubai benchmarks</div>', unsafe_allow_html=True)
    
    areas = sorted(df['AREA_EN'].dropna().unique())
    d_area = areas.index("DUBAI MARINA") if "DUBAI MARINA" in areas else 0
    
    c1, c2 = st.columns(2)
    with c1:
        purchase_price = st.number_input("Purchase Price (AED)", min_value=100_000, value=1_500_000, step=100_000)
    with c2:
        area_sel = st.selectbox("Select Area", areas, index=d_area)
        
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    
    annual_rent = purchase_price * 0.06
    monthly_rent = annual_rent / 12
    roi_pct = 6.0
    
    a_df = df[df['AREA_EN'] == area_sel]
    avg_psqft = a_df['PRICE_PER_SQFT'].mean() if not a_df.empty else 0
    
    rc1, rc2, rc3, rc4 = st.columns(4)
    rc1.markdown(scard("Est. Annual Rent", abbrev(annual_rent), "6% avg yield"), unsafe_allow_html=True)
    rc2.markdown(scard("Monthly Rent", abbrev(monthly_rent), "estimated"), unsafe_allow_html=True)
    rc3.markdown(scard("Gross ROI", f"{roi_pct}%", "Dubai market standard"), unsafe_allow_html=True)
    rc4.markdown(scard(f"Price / sqft", sqft_fmt(avg_psqft), f"{area_sel} average"), unsafe_allow_html=True)
    
    st.markdown("<div class='hdivider'></div>", unsafe_allow_html=True)
    st.markdown('<div class="cbox">', unsafe_allow_html=True)
    st.markdown(f'<div class="cbox-title">Avg Price by Room Type — {area_sel}</div>', unsafe_allow_html=True)
    
    rg = a_df[a_df['ROOMS_EN'].isin(ROOMS)].groupby('ROOMS_EN', as_index=False)['TRANS_VALUE'].mean()
    if not rg.empty:
        rg['s'] = rg['ROOMS_EN'].apply(lambda x: ROOMS.index(x) if x in ROOMS else 99)
        rg = rg.sort_values('s')
        rg['lbl'] = rg['TRANS_VALUE'].apply(lambda x: f"{x/1e6:.2f}M" if x >= 1e6 else f"{x/1e3:.0f}K")
        fig = px.bar(rg, x='ROOMS_EN', y='TRANS_VALUE', text='lbl', color_discrete_sequence=[C1])
        fig.update_traces(textposition='outside', textfont=dict(color='#555', size=11), marker_line_width=0, marker_cornerradius=4)
        fig = chart_base(fig)
        fig.update_yaxes(tickformat=".2s", showgrid=True)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No detailed room type data available for this area.")
    st.markdown('</div>', unsafe_allow_html=True)

# ADMIN PAGE 
# Secured dashboard for updating the backend dataset
elif st.session_state.page == 'Admin':
    st.markdown('<div class="pg-title">Admin Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="pg-sub">Manage data sources and backend configurations</div>', unsafe_allow_html=True)
    
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
        
    if not st.session_state.logged_in:
        co1, co2 = st.columns([1, 2])
        with co1:
            st.markdown('<div class="cbox">', unsafe_allow_html=True)
            st.markdown('<div class="cbox-title">Authentication Required</div>', unsafe_allow_html=True)
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            pwd = st.text_input("Password", type="password")
            if st.button("Login"):
                if pwd == "transacted2026":
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Invalid password")
            st.markdown('</div>', unsafe_allow_html=True)
    else:
        co1, co2 = st.columns([2, 1])
        with co1:
            st.markdown('<div class="cbox">', unsafe_allow_html=True)
            st.markdown('<div class="cbox-title">Dataset Management</div>', unsafe_allow_html=True)
            st.markdown("<p style='font-size:13px; color:#888;'>Upload a new DLD transactions CSV to replace the active dataset in memory.</p>", unsafe_allow_html=True)
            
            uploaded_file = st.file_uploader("Upload new CSV", type=['csv'])
            if uploaded_file is not None:
                try:
                    with open("/Users/apple/Transacted/transactions-2026-03-05.csv", "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    st.cache_data.clear()
                    new_df = load_data()
                    st.success(f"Dataset successfully updated! Loaded {len(new_df):,} rows into memory.")
                except Exception as e:
                    st.error(f"Failed to load dataset: {e}")
            
            st.markdown('</div>', unsafe_allow_html=True)
            
        with co2:
            st.markdown('<div class="cbox">', unsafe_allow_html=True)
            st.markdown('<div class="cbox-title">Session Control</div>', unsafe_allow_html=True)
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            if st.button("Logout", type="primary"):
                st.session_state.logged_in = False
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)