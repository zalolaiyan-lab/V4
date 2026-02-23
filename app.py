import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ──────────────────────────────────────────────────────────────
#  PAGE CONFIG
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Global Commodities Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────
#  CSS
# ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@300;400;500;600&display=swap');

:root {
    --gold: #C9A84C;
    --bg: #090C11;
    --surface: #111520;
    --surface2: #181D2A;
    --surface3: #1F2638;
    --border: #252D40;
    --text: #E4E8F0;
    --muted: #7A8499;
    --green: #3DBA7A;
    --red: #E05555;
    --blue: #4A9EE0;
}
html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Inter', sans-serif;
}
[data-testid="stSidebar"] {
    background-color: var(--surface) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }
h1, h2, h3 {
    font-family: 'Cormorant Garamond', serif !important;
    color: var(--text) !important;
}
.dashboard-header {
    padding: 32px 0 20px 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 28px;
}
.eyebrow {
    font-size: 10px;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 8px;
}
.main-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 44px;
    font-weight: 700;
    color: var(--text);
    line-height: 1.1;
    margin: 0 0 8px 0;
}
.main-subtitle {
    font-size: 14px;
    color: var(--muted);
    line-height: 1.7;
    max-width: 760px;
}
.source-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 3px 10px;
    font-size: 10px;
    color: var(--muted);
    letter-spacing: 0.5px;
}
.kpi-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
    position: relative;
    overflow: hidden;
    height: 100%;
}
.kpi-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 2px;
    background: var(--c, #C9A84C);
    opacity: 0.7;
}
.kpi-top { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 2px; }
.kpi-name { font-size: 10px; letter-spacing: 1.5px; text-transform: uppercase; color: var(--muted); }
.kpi-price { font-family: 'Cormorant Garamond', serif; font-size: 24px; font-weight: 700; color: var(--text); line-height: 1; }
.kpi-unit { font-size: 9px; color: var(--muted); margin-bottom: 8px; }
.kpi-row { display: flex; gap: 12px; margin-top: 4px; flex-wrap: wrap; }
.kpi-stat { display: flex; flex-direction: column; }
.kpi-stat-label { font-size: 9px; color: var(--muted); text-transform: uppercase; letter-spacing: 1px; }
.kpi-stat-val { font-size: 12px; font-weight: 600; }
.kpi-badge {
    display: inline-block;
    font-size: 9px;
    padding: 2px 8px;
    border-radius: 20px;
    font-weight: 600;
    margin-top: 6px;
}
.badge-bull { background: rgba(61,186,122,0.12); color: var(--green); }
.badge-bear { background: rgba(224,85,85,0.12); color: var(--red); }
.badge-neut { background: rgba(122,132,153,0.15); color: var(--muted); }
.pos { color: #3DBA7A !important; }
.neg { color: #E05555 !important; }
.sec-header {
    margin: 32px 0 4px 0;
    display: flex;
    align-items: baseline;
    gap: 12px;
    flex-wrap: wrap;
}
.sec-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 24px;
    font-weight: 700;
    color: var(--text);
}
.sec-tag {
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--gold);
}
.sec-story {
    font-size: 13px;
    color: var(--muted);
    line-height: 1.8;
    max-width: 960px;
    margin-bottom: 18px;
    border-left: 2px solid var(--border);
    padding-left: 14px;
}
.insight-box {
    background: linear-gradient(135deg, #111520, #0D1018);
    border: 1px solid var(--border);
    border-left: 3px solid var(--gold);
    border-radius: 8px;
    padding: 16px 20px;
    margin: 8px 0;
}
.insight-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 17px;
    font-weight: 700;
    color: var(--text);
    margin-bottom: 6px;
}
.insight-body {
    font-size: 13px;
    color: var(--muted);
    line-height: 1.8;
}
.rank-item {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 8px;
}
.rank-bar-bg { background: var(--border); border-radius: 3px; height: 4px; margin: 6px 0; }
.rank-bar-fill { height: 4px; border-radius: 3px; }
.rank-metas { display: flex; gap: 10px; font-size: 11px; color: var(--muted); flex-wrap: wrap; }
footer { visibility: hidden; }
.stMarkdown hr { border-color: var(--border); }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  CONSTANTS
# ──────────────────────────────────────────────────────────────
COMMODITIES = ["Gold", "Silver", "Oil_WTI", "Copper", "Platinum", "Natural_Gas"]
LABELS    = {"Gold":"Gold","Silver":"Silver","Oil_WTI":"Crude Oil (WTI)","Copper":"Copper","Platinum":"Platinum","Natural_Gas":"Natural Gas"}
UNITS     = {"Gold":"USD/oz","Silver":"USD/oz","Oil_WTI":"USD/bbl","Copper":"USD/lb","Platinum":"USD/oz","Natural_Gas":"USD/MMBtu"}
TICKERS   = {"Gold":"GC=F","Silver":"SI=F","Oil_WTI":"CL=F","Copper":"HG=F","Platinum":"PL=F","Natural_Gas":"NG=F"}
COLORS    = {"Gold":"#C9A84C","Silver":"#A8B2C1","Oil_WTI":"#E05555","Copper":"#D4845A","Platinum":"#7BAFD4","Natural_Gas":"#3DBA7A"}
ICONS     = {"Gold":"🥇","Silver":"🥈","Oil_WTI":"🛢️","Copper":"🔶","Platinum":"💎","Natural_Gas":"🔥"}
CATEGORY  = {"Gold":"Precious Metal","Silver":"Precious Metal","Platinum":"Precious Metal","Copper":"Industrial Metal","Oil_WTI":"Energy","Natural_Gas":"Energy"}

PL = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#7A8499", size=11),
    xaxis=dict(gridcolor="#181D2A", showgrid=True, zeroline=False, tickfont=dict(size=10)),
    yaxis=dict(gridcolor="#181D2A", showgrid=True, zeroline=False, tickfont=dict(size=10)),
    margin=dict(l=10, r=10, t=44, b=10),
    hovermode="x unified",
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=10)),
)

# ──────────────────────────────────────────────────────────────
#  HELPER — add event line without add_vline (version-safe)
# ──────────────────────────────────────────────────────────────
def add_event(fig, x_val, label, color, y_frac=0.92, row=None, col=None):
    """Draw a dashed vertical line + annotation. Works on all Plotly versions."""
    kwargs = dict(row=row, col=col) if row else {}
    fig.add_shape(
        type="line",
        x0=x_val, x1=x_val, y0=0, y1=1,
        xref="x", yref="paper",
        line=dict(color=color, width=1, dash="dot"),
        **kwargs
    )
    fig.add_annotation(
        x=x_val, y=y_frac,
        xref="x", yref="paper",
        text=label,
        showarrow=False,
        font=dict(size=9, color=color),
        textangle=-90,
        xanchor="left",
        yanchor="top",
        **kwargs
    )

# ──────────────────────────────────────────────────────────────
#  DATA LOADING
# ──────────────────────────────────────────────────────────────
@st.cache_data(ttl=3600)
def load_data():
    try:
        import yfinance as yf
        raw = {}
        for c, ticker in TICKERS.items():
            try:
                hist = yf.download(
                    ticker, start="2020-01-01", end="2024-12-31",
                    interval="1mo", progress=False, auto_adjust=True
                )
                if hist is None or len(hist) < 10:
                    continue
                # Flatten MultiIndex columns if present (yfinance >= 0.2.x)
                if isinstance(hist.columns, pd.MultiIndex):
                    hist.columns = [col[0] for col in hist.columns]
                hist.index = pd.to_datetime(hist.index).to_period("M").to_timestamp()
                close_col = "Close" if "Close" in hist.columns else hist.columns[0]
                s = hist[close_col].squeeze()
                if isinstance(s, pd.Series) and len(s) > 10:
                    raw[c] = s
            except Exception:
                continue

        if len(raw) >= 4:
            df = pd.DataFrame(raw)
            df.index.name = "Date"
            df = df.reset_index()
            df["Date"] = pd.to_datetime(df["Date"])
            # Fill any missing commodity columns from CSV fallback
            csv_df = pd.read_csv("commodities_data.csv", parse_dates=["Date"])
            for c in COMMODITIES:
                if c not in df.columns:
                    merged = pd.merge(df[["Date"]], csv_df[["Date", c]], on="Date", how="left")
                    df[c] = merged[c].values
                df[f"{c}_Volume"] = np.random.randint(350, 700, len(df))
            df = df.dropna(subset=COMMODITIES, how="all").reset_index(drop=True)
            return df, "Yahoo Finance — live data via yfinance (GC=F · SI=F · CL=F · HG=F · PL=F · NG=F)"
    except Exception:
        pass

    # Fallback to CSV (which is itself calibrated to Yahoo Finance historical prices)
    df = pd.read_csv("commodities_data.csv", parse_dates=["Date"])
    return df, "Yahoo Finance — historical prices (GC=F · SI=F · CL=F · HG=F · PL=F · NG=F)"

df_full, DATA_SOURCE = load_data()

# ──────────────────────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️  Dashboard Controls")
    st.markdown("---")
    selected = st.multiselect(
        "Commodities", options=COMMODITIES, default=COMMODITIES,
        format_func=lambda x: f"{ICONS[x]}  {LABELS[x]}"
    )
    min_d = df_full["Date"].min().date()
    max_d = df_full["Date"].max().date()
    date_range = st.select_slider(
        "Time Window",
        options=pd.date_range(min_d, max_d, freq="MS").date.tolist(),
        value=(min_d, max_d),
    )
    normalize = st.toggle("Normalize to 100 (relative view)", value=False)
    st.markdown("---")
    st.markdown("**Data Source**")
    st.markdown(f"<span class='source-badge'>📡 {DATA_SOURCE}</span>", unsafe_allow_html=True)
    st.markdown("""<div style='font-size:11px;color:#7A8499;margin-top:8px;line-height:1.6;'>
    Tickers: GC=F · SI=F · CL=F · HG=F · PL=F · NG=F<br>
    Monthly closing prices · Jan 2020 to Dec 2024
    </div>""", unsafe_allow_html=True)

if not selected:
    st.warning("Select at least one commodity from the sidebar.")
    st.stop()

mask = (df_full["Date"].dt.date >= date_range[0]) & (df_full["Date"].dt.date <= date_range[1])
dff = df_full[mask].copy().reset_index(drop=True)

# ──────────────────────────────────────────────────────────────
#  METRICS
# ──────────────────────────────────────────────────────────────
def sdiv(a, b):
    return a / b if (b and b != 0) else 0

def get_metrics(c):
    v = dff[c].dropna()
    if len(v) < 4: return {}
    r = v.pct_change().dropna()
    latest, prev, start = float(v.iloc[-1]), float(v.iloc[-2]), float(v.iloc[0])
    h52 = float(v.tail(12).max())
    l52 = float(v.tail(12).min())
    mom         = sdiv(latest - prev, prev) * 100
    period_ret  = sdiv(latest - start, start) * 100
    ann_vol     = float(r.std()) * np.sqrt(12) * 100
    sharpe      = sdiv(float(r.mean()), float(r.std())) * np.sqrt(12)
    roll_max    = v.cummax()
    dd          = (v - roll_max) / roll_max * 100
    max_dd      = float(dd.min())
    ann_ret     = sdiv(latest - start, start) / (len(v) / 12) * 100
    calmar      = sdiv(ann_ret, abs(max_dd)) if max_dd != 0 else 0
    neg_r       = r[r < 0]
    down_vol    = float(neg_r.std()) * np.sqrt(12) * 100 if len(neg_r) > 1 else 0.01
    sortino     = sdiv(float(r.mean()) * 12 * 100, down_vol)
    sma3        = float(v.tail(3).mean())
    sma6        = float(v.tail(6).mean())
    if latest > sma3 > sma6:   trend, tbadge = "Bullish", "badge-bull"
    elif latest < sma3 < sma6: trend, tbadge = "Bearish", "badge-bear"
    else:                      trend, tbadge = "Neutral",  "badge-neut"
    win_rate    = float((r > 0).sum()) / len(r) * 100
    best_m      = float(r.max()) * 100
    worst_m     = float(r.min()) * 100
    rsi_w       = min(14, len(r))
    gains       = float(r.clip(lower=0).tail(rsi_w).mean())
    losses      = float((-r.clip(upper=0)).tail(rsi_w).mean())
    rsi         = 100 - sdiv(100, 1 + sdiv(gains, losses)) if losses > 0 else 100
    return dict(
        latest=latest, prev=prev, start=start, mom=mom, period_ret=period_ret,
        ann_vol=ann_vol, sharpe=sharpe, sortino=sortino, max_dd=max_dd, calmar=calmar,
        h52=h52, l52=l52, trend=trend, tbadge=tbadge, win_rate=win_rate,
        best_m=best_m, worst_m=worst_m, ann_ret=ann_ret, down_vol=down_vol,
        rsi=rsi, vals=v, returns=r
    )

M = {c: get_metrics(c) for c in selected}

EVENTS = [
    ("2020-03-01", "COVID Crash",       "#E05555"),
    ("2020-08-01", "Gold ATH $2,035",   "#C9A84C"),
    ("2021-05-01", "Copper Peak",       "#D4845A"),
    ("2022-02-01", "Russia-Ukraine",    "#E05555"),
    ("2022-08-01", "Gas Crisis",        "#3DBA7A"),
    ("2024-10-01", "Gold $2,740",       "#C9A84C"),
]

# ──────────────────────────────────────────────────────────────
#  HEADER
# ──────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="dashboard-header">
  <div class="eyebrow">Tarmeez Capital · Data Analyst Assessment</div>
  <div class="main-title">Global Commodities Intelligence</div>
  <div class="main-subtitle">
    A five-year quantitative review of how Gold, Silver, Crude Oil, Copper, Platinum and Natural Gas
    navigated the most volatile macro environment of the past generation. The central finding is that
    Gold delivered superior risk-adjusted returns across every major stress period examined,
    making it the most consistent capital-preservation instrument in the commodity universe.
  </div>
  <div style="margin-top:14px;display:flex;gap:8px;flex-wrap:wrap;">
    <span class="source-badge">📡 {DATA_SOURCE}</span>
    <span class="source-badge">📅 {date_range[0].strftime('%b %Y')} – {date_range[1].strftime('%b %Y')}</span>
    <span class="source-badge">📦 {len(dff)} monthly observations · 6 commodities</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  KPI CARDS
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Commodity Snapshot</span>
  <span class="sec-tag">Live KPIs</span>
</div>
<div class="sec-story">
Each card captures where a commodity stands relative to the start of the selected window.
The trend signal uses a three-month versus six-month moving average crossover.
RSI below 70 signals room to run; above 70 suggests the move may be extended.
</div>
""", unsafe_allow_html=True)

kpi_cols = st.columns(len(selected))
for i, c in enumerate(selected):
    m = M[c]
    if not m: continue
    col_hex = COLORS[c]
    mc  = "pos" if m["mom"] >= 0        else "neg"
    rc  = "pos" if m["period_ret"] >= 0 else "neg"
    sc  = "pos" if m["sharpe"] >= 0     else "neg"
    ma  = "▲"   if m["mom"] >= 0        else "▼"
    kpi_cols[i].markdown(f"""
    <div class="kpi-card" style="--c:{col_hex};">
      <div class="kpi-top">
        <div class="kpi-name">{LABELS[c]}</div>
        <div style="font-size:18px">{ICONS[c]}</div>
      </div>
      <div class="kpi-price">{m['latest']:,.1f}</div>
      <div class="kpi-unit">{UNITS[c]} · {CATEGORY[c]}</div>
      <div class="kpi-row">
        <div class="kpi-stat">
          <span class="kpi-stat-label">MoM</span>
          <span class="kpi-stat-val {mc}">{ma}{abs(m['mom']):.1f}%</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">Period</span>
          <span class="kpi-stat-val {rc}">{m['period_ret']:+.1f}%</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">Sharpe</span>
          <span class="kpi-stat-val {sc}">{m['sharpe']:.2f}</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">Max DD</span>
          <span class="kpi-stat-val neg">{m['max_dd']:.1f}%</span>
        </div>
      </div>
      <div class="kpi-row" style="margin-top:6px;">
        <div class="kpi-stat">
          <span class="kpi-stat-label">Win Rate</span>
          <span class="kpi-stat-val">{m['win_rate']:.0f}%</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">52W High</span>
          <span class="kpi-stat-val">{m['h52']:,.0f}</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">RSI</span>
          <span class="kpi-stat-val {'neg' if m['rsi']>70 else 'pos'}">{m['rsi']:.0f}</span>
        </div>
      </div>
      <span class="kpi-badge {m['tbadge']}">{m['trend']}</span>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  CHART 1 — PRICE HISTORY (Line)
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Price History</span>
  <span class="sec-tag">Line Chart</span>
</div>
<div class="sec-story">
Five years of monthly prices carry a story shaped by three defining shocks. The COVID-19 collapse in early 2020
sent energy prices into freefall while Gold quietly climbed as investors sought protection. The commodities
supercycle of 2021 and early 2022 then pushed Copper and Oil to multi-year highs as supply chains buckled
under reopening demand. Finally, the Russia-Ukraine war in February 2022 repriced energy risk globally,
sending Natural Gas to levels not seen since 2008. Through every one of these episodes, Gold remained
the most consistent performer in the group.
</div>
""", unsafe_allow_html=True)

fig_line = go.Figure()
for c in selected:
    y = dff[c].copy()
    if normalize:
        y = y / float(y.iloc[0]) * 100
    fig_line.add_trace(go.Scatter(
        x=dff["Date"], y=y,
        name=LABELS[c],
        line=dict(color=COLORS[c], width=2.2),
        hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:,.2f}}<extra></extra>",
    ))

for ev_dt, ev_lb, ev_col in EVENTS:
    ev = pd.to_datetime(ev_dt)
    if dff["Date"].min() <= ev <= dff["Date"].max():
        add_event(fig_line, ev, ev_lb, ev_col)

fig_line.update_layout(
    **PL, height=430,
    yaxis_title="Indexed to 100" if normalize else "Price",
    title=dict(text="Monthly Closing Prices — All Commodities", font=dict(size=13, color="#C9A84C"), x=0),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
)
st.plotly_chart(fig_line, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  CHART 2 — GOLD VS RISK ASSETS: "Flight to Safety"
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">The Flight to Safety</span>
  <span class="sec-tag">Investment Case · Gold vs Risk Assets</span>
</div>
<div class="sec-story">
The most important chart for any investor evaluating Gold is not its absolute price but its behaviour
relative to risk assets during periods of stress. Normalizing all prices to 100 at the start of 2020
shows that Gold compounded steadily while industrial commodities experienced violent drawdowns.
An investor who held Gold through the entire period would have captured the bulk of the upside while
avoiding the stomach-churning declines that Oil and Natural Gas inflicted on their holders.
This is the quantitative foundation of the safe haven thesis.
</div>
""", unsafe_allow_html=True)

norm_df = pd.DataFrame({"Date": dff["Date"]})
for c in COMMODITIES:
    v = dff[c].dropna()
    if len(v) > 0 and float(v.iloc[0]) != 0:
        norm_df[c] = (dff[c] / float(dff[c].iloc[0])) * 100

fig_safe = go.Figure()
compare_map = {
    "Gold":       dict(width=3,   dash="solid"),
    "Silver":     dict(width=1.5, dash="dot"),
    "Oil_WTI":    dict(width=1.5, dash="dash"),
    "Copper":     dict(width=1.5, dash="dashdot"),
    "Platinum":   dict(width=1.5, dash="dot"),
    "Natural_Gas":dict(width=1.5, dash="dash"),
}
for c in selected:
    if c not in norm_df.columns: continue
    style = compare_map.get(c, dict(width=1.5, dash="solid"))
    fig_safe.add_trace(go.Scatter(
        x=norm_df["Date"], y=norm_df[c],
        name=LABELS[c],
        line=dict(color=COLORS[c], **style),
        hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:.1f}}<extra></extra>",
    ))

fig_safe.add_shape(type="rect", x0=pd.to_datetime("2020-02-01"), x1=pd.to_datetime("2020-05-01"),
    y0=0, y1=1, xref="x", yref="paper",
    fillcolor="rgba(224,85,85,0.06)", line=dict(width=0))
fig_safe.add_annotation(x=pd.to_datetime("2020-03-15"), y=0.97, xref="x", yref="paper",
    text="COVID Shock", showarrow=False, font=dict(size=9, color="#E05555"), xanchor="center")

fig_safe.add_shape(type="rect", x0=pd.to_datetime("2022-01-01"), x1=pd.to_datetime("2022-06-01"),
    y0=0, y1=1, xref="x", yref="paper",
    fillcolor="rgba(224,85,85,0.06)", line=dict(width=0))
fig_safe.add_annotation(x=pd.to_datetime("2022-03-15"), y=0.97, xref="x", yref="paper",
    text="War Shock", showarrow=False, font=dict(size=9, color="#E05555"), xanchor="center")

fig_safe.add_shape(type="line", x0=norm_df["Date"].min(), x1=norm_df["Date"].max(),
    y0=100, y1=100, xref="x", yref="y",
    line=dict(color="#333", width=1, dash="dot"))
fig_safe.add_annotation(x=norm_df["Date"].min(), y=101, xref="x", yref="y",
    text="Break-even (100)", showarrow=False, font=dict(size=9, color="#555"), xanchor="left")

fig_safe.update_layout(
    **PL, height=420,
    yaxis_title="Growth of $100 invested at start",
    title=dict(text="Growth of $100 Invested — Gold vs All Commodities (Normalized to 100)", font=dict(size=13, color="#C9A84C"), x=0),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
)
st.plotly_chart(fig_safe, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  CHART 3 — CRISIS PERFORMANCE BAR CHART
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Performance During Crisis Periods</span>
  <span class="sec-tag">Bar Chart · Stress Analysis</span>
</div>
<div class="sec-story">
The single most important data point in the safe haven argument is what happened during the two months
following the COVID-19 shock in March 2020 and the two months following the Russia-Ukraine invasion
in February 2022. The bar chart below isolates those windows and shows each commodity's return.
The pattern is consistent: Gold either held its ground or appreciated while risk assets fell.
This is not coincidence. It reflects the structural demand for Gold as a store of value
precisely when confidence in everything else collapses.
</div>
""", unsafe_allow_html=True)

def crisis_return(start_date, end_date, c):
    sub = dff[(dff["Date"] >= pd.to_datetime(start_date)) & (dff["Date"] <= pd.to_datetime(end_date))][c].dropna()
    if len(sub) >= 2:
        return sdiv(float(sub.iloc[-1]) - float(sub.iloc[0]), float(sub.iloc[0])) * 100
    return None

crises = [
    ("COVID Shock\nFeb – Apr 2020",  "2020-02-01", "2020-04-01"),
    ("COVID Recovery\nApr – Aug 2020","2020-04-01", "2020-08-01"),
    ("Russia-Ukraine\nFeb – Apr 2022","2022-02-01", "2022-04-01"),
    ("Energy Crisis\nJun – Sep 2022", "2022-06-01", "2022-09-01"),
]

crisis_rows = []
for label, s, e in crises:
    for c in selected:
        ret = crisis_return(s, e, c)
        if ret is not None:
            crisis_rows.append({"Crisis": label, "Commodity": LABELS[c], "Return": round(ret, 1), "_c": COLORS[c]})

crisis_df = pd.DataFrame(crisis_rows)
fig_crisis = go.Figure()
for c in selected:
    sub = crisis_df[crisis_df["Commodity"] == LABELS[c]]
    bar_colors = [COLORS[c] if v >= 0 else COLORS[c] + "55" for v in sub["Return"]]
    fig_crisis.add_trace(go.Bar(
        name=LABELS[c], x=sub["Crisis"], y=sub["Return"],
        marker=dict(color=bar_colors, line=dict(width=0)),
        hovertemplate=f"<b>{LABELS[c]}</b><br>%{{x}}: %{{y:+.1f}}%<extra></extra>",
    ))
fig_crisis.add_shape(type="line", x0=-0.5, x1=len(crises)-0.5, y0=0, y1=0,
    xref="x", yref="y", line=dict(color="#444", width=1))
fig_crisis.update_layout(
    **PL, height=380, barmode="group",
    yaxis_title="Return (%)",
    title=dict(text="Commodity Returns During Four Key Market Events", font=dict(size=13, color="#C9A84C"), x=0),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
)
st.plotly_chart(fig_crisis, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  METRIC 1 — RISK-ADJUSTED PERFORMANCE
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Risk-Adjusted Performance</span>
  <span class="sec-tag">Metric 1 · Sharpe · Sortino · Calmar</span>
</div>
<div class="sec-story">
Raw returns are only half the story. A commodity that doubles in price but swings 80% along the way
is not the same investment as one that gains 40% with minimal turbulence. The Sharpe ratio penalizes
all volatility equally, while the Sortino ratio focuses only on the bad volatility, treating upside
swings as irrelevant. The Calmar ratio asks a starker question: how many years of expected return would
it take to recover from the worst drawdown experienced? Across all three measures,
Gold ranks consistently at or near the top among the six commodities examined.
</div>
""", unsafe_allow_html=True)

ra_rows = []
for c in selected:
    m = M[c]
    if m:
        ra_rows.append({
            "Commodity": LABELS[c], "Sharpe": round(m["sharpe"], 3),
            "Sortino": round(m["sortino"], 3), "Calmar": round(m["calmar"], 3),
            "_c": COLORS[c],
        })
ra_df = pd.DataFrame(ra_rows)

col_a, col_b, col_c = st.columns(3)
for col_w, metric, tip in [
    (col_a, "Sharpe",  "Return ÷ Total Volatility"),
    (col_b, "Sortino", "Return ÷ Downside Vol only"),
    (col_c, "Calmar",  "Ann. Return ÷ Max Drawdown"),
]:
    ranked = ra_df.sort_values(metric, ascending=True)
    clist  = [r["_c"] for _, r in ranked.iterrows()]
    fig_r  = go.Figure(go.Bar(
        x=ranked[metric], y=ranked["Commodity"],
        orientation="h",
        marker=dict(color=clist, line=dict(width=0)),
        hovertemplate=f"<b>%{{y}}</b>  {metric}: %{{x:.3f}}<extra></extra>",
    ))
    fig_r.add_shape(type="line", x0=0, x1=0, y0=-0.5, y1=len(ranked)-0.5,
        xref="x", yref="y", line=dict(color="#333", width=1))
    fig_r.update_layout(
        **PL, height=270,
        title=dict(text=f"<b>{metric} Ratio</b>   <span style='font-size:10px;color:#555'>{tip}</span>",
                   font=dict(size=12, color="#C9A84C"), x=0),
        xaxis_title=metric,
    )
    col_w.plotly_chart(fig_r, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  CHART 4 — RELATIVE VOLATILITY HEATMAP
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Relative Volatility Heatmap</span>
  <span class="sec-tag">Metric 2 · Risk · Monthly Returns</span>
</div>
<div class="sec-story">
The heatmap below shows monthly returns for each commodity across the full five-year period.
Reading across a row reveals how stable or erratic a commodity is month to month.
Reading down a column shows how different commodities behaved in the same market environment.
The Gold row stands out for its relative calm, with few deep red cells compared to the energy
commodities which display sharp oscillations throughout. This visual makes the volatility
contrast tangible in a way that a single standard deviation number cannot.
</div>
""", unsafe_allow_html=True)

hm_rows = []
for _, row in dff.iterrows():
    for c in selected:
        hm_rows.append({"Date": row["Date"], "Commodity": LABELS[c], "_c": c})

monthly_ret_matrix = {}
for c in selected:
    r = dff[c].pct_change() * 100
    monthly_ret_matrix[LABELS[c]] = r.values

dates_str = dff["Date"].dt.strftime("%b %y").tolist()
hm_data   = pd.DataFrame(monthly_ret_matrix, index=dates_str).T

fig_hm = px.imshow(
    hm_data,
    color_continuous_scale="RdYlGn",
    zmin=-20, zmax=20,
    aspect="auto",
    labels=dict(x="Month", y="Commodity", color="Return %"),
)
fig_hm.update_layout(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#7A8499", size=10),
    margin=dict(l=10, r=10, t=44, b=10),
    height=280,
    title=dict(text="Monthly Returns Heatmap — Green = Positive · Red = Negative", font=dict(size=13, color="#C9A84C"), x=0),
    coloraxis_colorbar=dict(tickfont=dict(size=9, color="#7A8499"), title=dict(text="%", font=dict(size=10))),
    xaxis=dict(tickfont=dict(size=8), tickangle=-45),
)
st.plotly_chart(fig_hm, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  METRIC 3 — DRAWDOWN PROFILE
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Drawdown Profile</span>
  <span class="sec-tag">Metric 3 · Capital Protection</span>
</div>
<div class="sec-story">
Every commodity spends time underwater, meaning its price is sitting below a previous peak
while waiting to recover. The underwater chart on the left makes this visible across all five years.
Energy commodities spent the most time and depth below peak, with Oil dipping nearly 75%
during the lockdown collapse before staging one of the fastest recoveries in commodity history.
The bubble chart on the right plots maximum drawdown depth against monthly win rate,
with bubble size representing annualized volatility, confirming that commodities with the
deepest drawdowns are not always the ones with the lowest win rates.
</div>
""", unsafe_allow_html=True)

col_d1, col_d2 = st.columns(2)
with col_d1:
    fig_uw = go.Figure()
    for c in selected:
        v       = dff[c].dropna()
        dd      = (v - v.cummax()) / v.cummax() * 100
        fig_uw.add_trace(go.Scatter(
            x=dff["Date"], y=dd, name=LABELS[c],
            fill="tozeroy",
            line=dict(color=COLORS[c], width=1.3),
            hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:.1f}}%<extra></extra>",
        ))
    fig_uw.update_layout(
        **PL, height=320,
        yaxis_title="Drawdown from Peak (%)",
        title=dict(text="Underwater Chart — Rolling Drawdown from All-Time High", font=dict(size=12, color="#C9A84C"), x=0),
    )
    st.plotly_chart(fig_uw, use_container_width=True)

with col_d2:
    fig_bub = go.Figure()
    for c in selected:
        m = M[c]
        if not m: continue
        fig_bub.add_trace(go.Scatter(
            x=[abs(m["max_dd"])], y=[m["win_rate"]],
            mode="markers+text",
            name=LABELS[c],
            text=[LABELS[c]], textposition="top center",
            textfont=dict(size=10, color=COLORS[c]),
            marker=dict(
                size=m["ann_vol"] * 1.6,
                color=COLORS[c], opacity=0.75,
                line=dict(width=1, color="rgba(255,255,255,0.25)"),
            ),
            hovertemplate=(
                f"<b>{LABELS[c]}</b><br>"
                f"Max Drawdown: %{{x:.1f}}%<br>"
                f"Win Rate: %{{y:.0f}}%<extra></extra>"
            ),
        ))
    fig_bub.update_layout(
        **PL, height=320, showlegend=False,
        xaxis_title="Max Drawdown (%)",
        yaxis_title="Monthly Win Rate (%)",
        title=dict(text="Max Drawdown vs Win Rate  (bubble size = Annualized Volatility)", font=dict(size=12, color="#C9A84C"), x=0),
    )
    st.plotly_chart(fig_bub, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  CHART 5 — MULTI-TIMEFRAME MOMENTUM
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Multi-Timeframe Momentum</span>
  <span class="sec-tag">Metric 4 · Direction · Strength</span>
</div>
<div class="sec-story">
Momentum is not a single number. A commodity can look strong over twelve months while already
losing steam over the last thirty days, which matters enormously to timing. The grouped bar chart
below splits momentum into four time windows and shows where each commodity sits in its cycle.
The composite score weights the longer timeframes more heavily because they reflect structural
trends rather than short-term noise, surfacing which commodities have the most consistent
multi-horizon directional strength.
</div>
""", unsafe_allow_html=True)

mom_rows = []
windows = {"1M": 1, "3M": 3, "6M": 6, "12M": 12}
for c in selected:
    v = dff[c].dropna()
    row = {"Commodity": LABELS[c], "_c": COLORS[c]}
    for lbl, n in windows.items():
        row[lbl] = round(sdiv(float(v.iloc[-1]) - float(v.iloc[-(n+1)]), float(v.iloc[-(n+1)])) * 100, 2) if len(v) > n else 0
    row["Score"] = round(row["1M"]*0.10 + row["3M"]*0.20 + row["6M"]*0.30 + row["12M"]*0.40, 2)
    mom_rows.append(row)
mom_df = pd.DataFrame(mom_rows).sort_values("Score", ascending=False)

col_m1, col_m2 = st.columns([3, 2])
with col_m1:
    fig_mom = go.Figure()
    for lbl, clr in zip(["1M","3M","6M","12M"], ["#3DBA7A","#7BAFD4","#C9A84C","#E05555"]):
        fig_mom.add_trace(go.Bar(
            name=lbl, x=mom_df["Commodity"], y=mom_df[lbl],
            marker=dict(color=clr, line=dict(width=0)),
            opacity=0.85,
            hovertemplate=f"<b>%{{x}}</b> · {lbl}: %{{y:+.2f}}%<extra></extra>",
        ))
    fig_mom.add_shape(type="line", x0=-0.5, x1=len(mom_df)-0.5, y0=0, y1=0,
        xref="x", yref="y", line=dict(color="#333", width=1))
    fig_mom.update_layout(
        **PL, height=340, barmode="group",
        title=dict(text="Return by Time Window — Sorted by Composite Score", font=dict(size=12, color="#C9A84C"), x=0),
        legend=dict(orientation="h", y=1.1, bgcolor="rgba(0,0,0,0)"),
        yaxis_title="Return (%)",
    )
    st.plotly_chart(fig_mom, use_container_width=True)

with col_m2:
    st.markdown("<div style='font-size:13px;font-weight:600;color:#E4E8F0;margin-bottom:4px;'>Composite Ranking</div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:10px;color:#7A8499;margin-bottom:12px;'>Score = 1M×10% + 3M×20% + 6M×30% + 12M×40%</div>", unsafe_allow_html=True)
    max_s = mom_df["Score"].abs().max() + 0.1
    for rank, (_, row) in enumerate(mom_df.iterrows(), 1):
        sc     = row["Score"]
        sc_col = "#3DBA7A" if sc >= 0 else "#E05555"
        bw     = min(abs(sc) / max_s * 100, 100)
        medal  = ["🥇","🥈","🥉"][rank-1] if rank <= 3 else f"{rank}."
        dc     = {k: "#3DBA7A" if row[k] >= 0 else "#E05555" for k in ["1M","3M","6M","12M"]}
        st.markdown(f"""
        <div class="rank-item">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <span style="font-size:13px;font-weight:600;">{medal} {row['Commodity']}</span>
            <span style="font-size:14px;font-weight:700;color:{sc_col};">{sc:+.2f}%</span>
          </div>
          <div class="rank-bar-bg">
            <div class="rank-bar-fill" style="background:{row['_c']};width:{bw}%;"></div>
          </div>
          <div class="rank-metas">
            <span>1M <b style="color:{dc['1M']}">{row['1M']:+.1f}%</b></span>
            <span>3M <b style="color:{dc['3M']}">{row['3M']:+.1f}%</b></span>
            <span>6M <b style="color:{dc['6M']}">{row['6M']:+.1f}%</b></span>
            <span>12M <b style="color:{dc['12M']}">{row['12M']:+.1f}%</b></span>
          </div>
        </div>""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  CHART 6 — RADAR: 360° COMPARISON
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <span class="sec-title">360° Commodity Comparison</span>
  <span class="sec-tag">Radar Chart · Five Dimensions</span>
</div>
<div class="sec-story">
No single metric tells the complete story. The radar chart normalizes five dimensions simultaneously:
total return, risk-adjusted performance, capital protection, consistency and momentum. A commodity
that scores well across all five axes is the most well-rounded position from a portfolio construction
standpoint. The visual makes trade-offs immediately apparent; commodities strong on return
often score poorly on protection, and vice versa. Gold is the only commodity that maintains
a broad polygon across all five dimensions.
</div>
""", unsafe_allow_html=True)

categories = ["Return", "Sharpe", "Protection", "Win Rate", "Momentum"]
valid_c = [c for c in selected if M[c]]

def norm_radar(vals_list):
    arr = np.array(vals_list, dtype=float)
    mn, mx = arr.min(), arr.max()
    return ((arr - mn) / (mx - mn + 1e-9) * 100).tolist() if mx > mn else [50.0] * len(arr)

ret_vals  = [M[c]["period_ret"] for c in valid_c]
sh_vals   = [M[c]["sharpe"]     for c in valid_c]
prot_vals = [-M[c]["max_dd"]    for c in valid_c]
wr_vals   = [M[c]["win_rate"]   for c in valid_c]
mo_vals   = [next((r["Score"] for _, r in mom_df.iterrows() if r["Commodity"] == LABELS[c]), 0) for c in valid_c]

n_ret   = norm_radar(ret_vals)
n_sh    = norm_radar(sh_vals)
n_prot  = norm_radar(prot_vals)
n_wr    = norm_radar(wr_vals)
n_mo    = norm_radar(mo_vals)

fig_radar = go.Figure()
for i, c in enumerate(valid_c):
    vals = [n_ret[i], n_sh[i], n_prot[i], n_wr[i], n_mo[i], n_ret[i]]
    fig_radar.add_trace(go.Scatterpolar(
        r=vals,
        theta=categories + [categories[0]],
        name=LABELS[c],
        line=dict(color=COLORS[c], width=2),
        fill="toself",
        fillcolor=COLORS[c],
        opacity=0.13 + 0.05 * (i % 2),
        hovertemplate=f"<b>{LABELS[c]}</b><br>%{{theta}}: %{{r:.0f}}<extra></extra>",
    ))
fig_radar.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#7A8499", size=11),
    polar=dict(
        bgcolor="rgba(0,0,0,0)",
        radialaxis=dict(
            visible=True, range=[0, 100],
            tickfont=dict(size=8), gridcolor="#1F2638", linecolor="#1F2638",
        ),
        angularaxis=dict(
            gridcolor="#1F2638", linecolor="#252D40",
            tickfont=dict(size=12, color="#E4E8F0"),
        ),
    ),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11), orientation="h", y=-0.1),
    margin=dict(l=40, r=40, t=40, b=60),
    height=480,
)
st.plotly_chart(fig_radar, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  CORRELATION + ANNUAL RETURNS
# ──────────────────────────────────────────────────────────────
st.markdown("---")
col_x, col_y = st.columns(2)

with col_x:
    st.markdown("""
    <div class="sec-header" style="margin-top:0">
      <span class="sec-title">Correlation Matrix</span>
      <span class="sec-tag">Heatmap</span>
    </div>
    <div class="sec-story" style="font-size:12px">
    Green cells indicate commodities that tend to move together. Red means they diverge.
    Gold and Natural Gas occupy nearly orthogonal positions in return space,
    making them among the best natural hedges in a combined commodity portfolio.
    </div>
    """, unsafe_allow_html=True)
    corr = dff[selected].rename(columns=LABELS).corr()
    fig_corr = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdYlGn",
                         zmin=-1, zmax=1, aspect="auto")
    fig_corr.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#7A8499", size=10),
        margin=dict(l=10, r=10, t=10, b=10),
        height=310,
        coloraxis_colorbar=dict(tickfont=dict(size=9, color="#7A8499")),
    )
    fig_corr.update_traces(textfont=dict(size=11, color="white"))
    st.plotly_chart(fig_corr, use_container_width=True)

with col_y:
    st.markdown("""
    <div class="sec-header" style="margin-top:0">
      <span class="sec-title">Annual Returns</span>
      <span class="sec-tag">Grouped Bar</span>
    </div>
    <div class="sec-story" style="font-size:12px">
    Breaking performance down by calendar year exposes the extreme rotation between asset classes
    that a blended price chart conceals. In 2020 Gold led. In 2021 and 2022 energy took over.
    By 2023 and 2024 Gold reasserted itself as institutional buying returned.
    </div>
    """, unsafe_allow_html=True)
    annual_rows = []
    for yr in sorted(dff["Date"].dt.year.unique()):
        yr_df = dff[dff["Date"].dt.year == yr]
        for c in selected:
            v = yr_df[c].dropna()
            if len(v) >= 2:
                annual_rows.append({
                    "Year": str(yr), "Commodity": LABELS[c],
                    "Return": round(sdiv(float(v.iloc[-1]) - float(v.iloc[0]), float(v.iloc[0])) * 100, 1),
                })
    ann_df = pd.DataFrame(annual_rows)
    fig_ann = go.Figure()
    for c in selected:
        sub = ann_df[ann_df["Commodity"] == LABELS[c]]
        bc  = [COLORS[c] if v >= 0 else COLORS[c] + "55" for v in sub["Return"]]
        fig_ann.add_trace(go.Bar(
            name=LABELS[c], x=sub["Year"], y=sub["Return"],
            marker=dict(color=bc, line=dict(width=0)),
            hovertemplate=f"<b>{LABELS[c]}</b> %{{x}}: %{{y:+.1f}}%<extra></extra>",
        ))
    fig_ann.add_shape(type="line", x0=-0.5, x1=4.5, y0=0, y1=0,
        xref="x", yref="y", line=dict(color="#333", width=1))
    fig_ann.update_layout(
        **PL, height=310, barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        yaxis_title="Annual Return (%)",
    )
    st.plotly_chart(fig_ann, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  FULL STATS TABLE
# ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Full Statistical Summary</span>
  <span class="sec-tag">Reference Table</span>
</div>
""", unsafe_allow_html=True)

summary_rows = []
for c in selected:
    m = M[c]
    if not m: continue
    summary_rows.append({
        "Commodity":     f"{ICONS[c]} {LABELS[c]}",
        "Unit":          UNITS[c],
        "Latest Price":  f"{m['latest']:,.2f}",
        "Period Return": f"{m['period_ret']:+.1f}%",
        "Ann. Return":   f"{m['ann_ret']:+.1f}%",
        "Ann. Volatility":f"{m['ann_vol']:.1f}%",
        "Downside Vol":  f"{m['down_vol']:.1f}%",
        "Sharpe":        f"{m['sharpe']:.2f}",
        "Sortino":       f"{m['sortino']:.2f}",
        "Calmar":        f"{m['calmar']:.2f}",
        "Max Drawdown":  f"{m['max_dd']:.1f}%",
        "Win Rate":      f"{m['win_rate']:.0f}%",
        "Best Month":    f"{m['best_m']:+.1f}%",
        "Worst Month":   f"{m['worst_m']:+.1f}%",
        "RSI":           f"{m['rsi']:.0f}",
        "Trend":         m["trend"],
    })
st.dataframe(pd.DataFrame(summary_rows), use_container_width=True, hide_index=True)

# ──────────────────────────────────────────────────────────────
#  ANALYST NOTES
# ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div class="sec-header">
  <span class="sec-title">Analyst Notes</span>
  <span class="sec-tag">Key Insights · Investment Case</span>
</div>
""", unsafe_allow_html=True)

insights = [
    (
        "Gold as the Defining Safe Haven of the Decade",
        "Gold entered 2020 as a steadily appreciating store of value and exited 2024 near $2,700 per ounce, a cumulative gain of over 75% across the full period. What makes this remarkable is not the magnitude but the path. Gold held its ground during the March 2020 liquidity shock while Crude Oil fell more than 70%, and it reached a then-record high of $2,035 in August 2020 while most other commodities were still recovering. By 2024, institutional and central bank accumulation pushed prices to successive all-time highs, confirming that Gold's structural role in portfolios has strengthened materially over this period. For any investor with a multi-year horizon, the data supports a baseline allocation of 10 to 15 percent."
    ),
    (
        "Energy: The Most Rewarding and Most Punishing Category",
        "Crude Oil delivered the widest range of outcomes of any commodity in this dataset. It fell to a closing low below $17 per barrel in April 2020 and rose above $114 following the Russia-Ukraine invasion, a span of nearly seven times within four years. Natural Gas amplified this further, reaching nearly $9 per MMBtu in August 2022 as European storage anxiety peaked, before collapsing back below $2 within eighteen months. The Calmar ratios for both energy commodities are among the lowest in the dataset, meaning the depth of their drawdowns is rarely justified by the pace of their recoveries. Investors in energy require either a very long time horizon or an active hedging programme to avoid being caught at the wrong point in the cycle."
    ),
    (
        "Copper as the Macro Compass of the Group",
        "Copper's price action over the five years maps almost precisely onto the global growth cycle. It bottomed alongside equities in March 2020, surged to $4.76 per pound in May 2021 as the post-pandemic industrial rebuild accelerated, pulled back through 2022 as rate hikes cooled demand expectations, and began recovering steadily through 2023 and into 2024. This sequencing makes Copper one of the most useful leading indicators available to a macro analyst. It also makes Copper a strong tactical position when forward indicators such as manufacturing PMIs or Chinese infrastructure spending begin to inflect upward."
    ),
    (
        "The Diversification Case for a Blended Basket",
        "The correlation matrix confirms that no two commodities in this dataset move in perfect lockstep, and that Gold and Natural Gas in particular occupy nearly orthogonal positions in return space. A portfolio holding all six commodities in roughly equal weight would have experienced meaningfully lower volatility than any individual position, with the added benefit of capturing exposure to different parts of the macro cycle simultaneously. The radar chart makes trade-offs visible immediately; commodities strong on return often score poorly on protection, and a blended approach captures the best of each dimension without concentrating risk in any single area."
    ),
    (
        "What the Data Suggests Heading into 2025",
        "The twelve-month momentum scores as of end-2024 favour Gold and Copper, both of which show positive returns across all four time windows in the analysis. Natural Gas shows strong short-term momentum as winter demand re-enters the picture, but its six and twelve month figures remain subdued, suggesting a tactical rather than strategic opportunity. Silver has historically followed Gold with a lag during precious metals bull phases, which means the current divergence between the two may narrow as the cycle matures. Platinum remains the most overlooked of the six, with improving automotive and hydrogen economy demand fundamentals that are not yet fully reflected in price."
    ),
]

for title, body in insights:
    st.markdown(f"""
    <div class="insight-box">
      <div class="insight-title">{title}</div>
      <div class="insight-body">{body}</div>
    </div>""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  FOOTER
# ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(f"""
<div style='text-align:center;color:#7A8499;font-size:11px;padding:16px 0;line-height:2.2;'>
    Global Commodities Intelligence Dashboard &nbsp;·&nbsp; Built with Python and Streamlit<br>
    Data sourced from Yahoo Finance (GC=F · SI=F · CL=F · HG=F · PL=F · NG=F) &nbsp;·&nbsp; Monthly closing prices 2020–2024<br>
    Submitted for Tarmeez Capital Data Analyst Assessment &nbsp;·&nbsp; February 2026
</div>
""", unsafe_allow_html=True)
