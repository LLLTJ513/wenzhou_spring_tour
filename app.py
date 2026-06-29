"""
温州大学城一日游攻略 - 春天色彩主题
樱花粉 + 嫩芽绿 + 天空蓝 + 暖阳金
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
from datetime import datetime

st.set_page_config(page_title="温州大学城春日漫游", page_icon="🌸", layout="wide", initial_sidebar_state="expanded")

# ==================== 春天色彩主题CSS ====================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    :root {
        --cherry: #ff7eb3;
        --cherry-light: #ffb3d9;
        --spring-green: #7ed56f;
        --spring-green-light: #b8e6b0;
        --sky-blue: #87ceeb;
        --sky-blue-light: #b8e4f7;
        --sun-gold: #ffd93d;
        --warm-orange: #ff9a56;
        --lavender: #c3aed6;
        --bg-base: #fef9f4;
        --glass-bg: rgba(255, 245, 238, 0.85);
        --glass-border: rgba(255, 126, 179, 0.2);
        --text-primary: #3d2c2c;
        --text-secondary: #6b5a5a;
        --text-muted: #a89898;
        --card-radius: 20px;
    }

    html, body, .stApp, .main, [data-testid="stAppViewContainer"] {
        background: var(--bg-base) !important;
        color: var(--text-primary) !important;
        font-family: 'Inter', 'Microsoft YaHei', sans-serif !important;
    }
    [data-testid="stAppViewContainer"]::before {
        content: '';
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background:
            radial-gradient(ellipse 80% 60% at 10% 20%, rgba(255,126,179,0.12) 0%, transparent 50%),
            radial-gradient(ellipse 60% 50% at 90% 80%, rgba(126,213,111,0.1) 0%, transparent 50%),
            radial-gradient(ellipse 70% 50% at 50% 40%, rgba(135,206,235,0.08) 0%, transparent 50%),
            linear-gradient(135deg, #fef9f4 0%, #fff5ee 25%, #f0f8ff 50%, #f5fff5 75%, #fef9f4 100%) !important;
        z-index: -1 !important;
        pointer-events: none !important;
    }

    .main .block-container { padding-top: 2rem !important; padding-bottom: 2.5rem !important; padding-left: 3rem !important; padding-right: 3rem !important; max-width: 1440px !important; background: transparent !important; }

    p, li, span, div, label, .stMarkdown, .stText { color: var(--text-primary) !important; }
    p { color: var(--text-secondary) !important; line-height: 1.8; }

    [data-testid="stMetric"] {
        background: var(--glass-bg) !important; border: 1px solid var(--glass-border) !important;
        padding: 1.2rem 1.4rem !important; border-radius: var(--card-radius) !important;
        box-shadow: 0 4px 20px rgba(255,126,179,0.15), inset 0 1px 0 rgba(255,255,255,0.8) !important;
        backdrop-filter: blur(20px) !important; transition: all 0.4s ease !important;
        position: relative; overflow: hidden;
    }
    [data-testid="stMetric"]::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px; background: linear-gradient(90deg, var(--cherry), var(--spring-green), var(--sky-blue), var(--sun-gold)); border-radius: 20px 20px 0 0; }
    [data-testid="stMetric"]:hover { transform: translateY(-5px) !important; box-shadow: 0 8px 30px rgba(255,126,179,0.2) !important; border-color: rgba(255,126,179,0.3) !important; }
    [data-testid="stMetric"] label { color: var(--text-muted) !important; font-size: 0.75rem !important; font-weight: 600 !important; text-transform: uppercase !important; letter-spacing: 1px !important; }
    [data-testid="stMetric"] [data-testid="stMetricValue"] { color: var(--cherry) !important; font-size: 1.8rem !important; font-weight: 800 !important; }
    [data-testid="stMetric"] [data-testid="stMetricDelta"] { color: var(--spring-green) !important; font-size: 0.82rem !important; }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(255,245,238,0.98) 0%, rgba(245,255,245,0.98) 50%, rgba(240,248,255,0.98) 100%) !important;
        backdrop-filter: blur(40px) !important; border-right: 1px solid rgba(255,126,179,0.15) !important;
    }
    section[data-testid="stSidebar"] .stRadio label {
        color: var(--text-secondary) !important; font-size: 0.88rem !important; font-weight: 500 !important;
        padding: 0.6rem 0.9rem !important; border-radius: 12px !important; transition: all 0.3s !important;
        margin: 3px 0 !important;
    }
    section[data-testid="stSidebar"] .stRadio label:hover { color: var(--cherry) !important; background: rgba(255,126,179,0.08) !important; }
    section[data-testid="stSidebar"] .stRadio label[data-selected="true"] { background: linear-gradient(135deg, rgba(255,126,179,0.12), rgba(126,213,111,0.08)) !important; color: var(--cherry) !important; border-left: 3px solid var(--cherry); }
    section[data-testid="stSidebar"] [data-testid="stMarkdown"] h1 { color: var(--cherry) !important; }

    .stSelectbox > div > div { background: rgba(255,245,238,0.9) !important; border: 1px solid rgba(255,126,179,0.2) !important; border-radius: 12px !important; }
    div[data-baseweb="popover"] ul { background: rgba(255,255,255,0.98) !important; border: 1px solid rgba(255,126,179,0.2) !important; border-radius: 12px !important; }
    div[data-baseweb="popover"] li { color: var(--text-primary) !important; }
    div[data-baseweb="popover"] li:hover { background: rgba(255,126,179,0.08) !important; color: var(--cherry) !important; }

    .stTabs [data-baseweb="tab-list"] { gap: 4px; background: rgba(255,126,179,0.05); border-radius: 16px; padding: 5px; border: 1px solid rgba(255,126,179,0.1); }
    .stTabs [data-baseweb="tab"] { padding: 10px 22px; border-radius: 12px; color: var(--text-muted) !important; background: transparent; font-weight: 500; border: none !important; }
    .stTabs [aria-selected="true"] { background: linear-gradient(135deg, var(--cherry) 0%, var(--warm-orange) 100%) !important; color: white !important; box-shadow: 0 4px 15px rgba(255,126,179,0.3); }

    h1 { font-size: 2.4rem !important; font-weight: 800 !important; background: linear-gradient(135deg, var(--cherry) 0%, var(--warm-orange) 40%, var(--sun-gold) 70%, var(--spring-green) 100%) !important; -webkit-background-clip: text !important; -webkit-text-fill-color: transparent !important; background-clip: text !important; margin-bottom: 0.3rem !important; }
    h2 { border-bottom: 2px solid rgba(255,126,179,0.15); padding-bottom: 0.7rem; color: var(--text-primary) !important; font-size: 1.4rem !important; font-weight: 700 !important; margin-top: 1.5rem !important; }
    h3 { color: var(--text-primary) !important; font-size: 1.2rem !important; font-weight: 700 !important; }

    .spring-card {
        background: var(--glass-bg) !important; border: 1px solid var(--glass-border) !important;
        border-radius: var(--card-radius) !important; padding: 1.5rem !important;
        margin: 0.6rem 0 !important; backdrop-filter: blur(20px) !important;
        box-shadow: 0 4px 20px rgba(255,126,179,0.1), inset 0 1px 0 rgba(255,255,255,0.8) !important;
        transition: all 0.4s ease !important; position: relative; overflow: hidden;
    }
    .spring-card::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px; background: linear-gradient(90deg, var(--cherry), var(--spring-green), var(--sky-blue)); border-radius: 20px 20px 0 0; }
    .spring-card:hover { transform: translateY(-5px) !important; box-shadow: 0 12px 35px rgba(255,126,179,0.18) !important; }

    .petal-tag { background: linear-gradient(135deg, var(--cherry), var(--warm-orange)) !important; padding: 0.3rem 0.9rem !important; border-radius: 24px !important; font-size: 0.78rem !important; color: white !important; font-weight: 600 !important; display: inline-block !important; margin: 0.2rem !important; box-shadow: 0 3px 12px rgba(255,126,179,0.3); }
    .green-tag { background: linear-gradient(135deg, var(--spring-green), #5cb85c) !important; box-shadow: 0 3px 12px rgba(126,213,111,0.3); }
    .blue-tag { background: linear-gradient(135deg, var(--sky-blue), #5dade2) !important; box-shadow: 0 3px 12px rgba(135,206,235,0.3); }
    .gold-tag { background: linear-gradient(135deg, var(--sun-gold), var(--warm-orange)) !important; box-shadow: 0 3px 12px rgba(255,217,61,0.3); }

    .feature-card {
        background: linear-gradient(135deg, rgba(255,126,179,0.06), rgba(126,213,111,0.04)) !important;
        border: 1px solid rgba(255,126,179,0.12) !important; border-radius: 18px !important;
        padding: 1.5rem !important; margin: 0.8rem 0 !important;
        transition: all 0.4s ease !important; position: relative; overflow: hidden;
    }
    .feature-card::before { content: ''; position: absolute; top: 0; left: 0; width: 4px; height: 100%; background: linear-gradient(180deg, var(--cherry), var(--spring-green), var(--sky-blue)); border-radius: 4px 0 0 4px; }
    .feature-card:hover { transform: translateX(5px) !important; border-color: rgba(255,126,179,0.3) !important; }

    .hero-banner {
        position: relative; padding: 2.5rem 3rem; margin-bottom: 2rem; border-radius: 28px;
        overflow: hidden;
        background: linear-gradient(135deg, rgba(255,126,179,0.1) 0%, rgba(126,213,111,0.08) 30%, rgba(135,206,235,0.08) 60%, rgba(255,217,61,0.06) 100%);
        border: 1px solid rgba(255,126,179,0.15); backdrop-filter: blur(24px);
        box-shadow: 0 8px 32px rgba(255,126,179,0.1), inset 0 1px 0 rgba(255,255,255,0.5);
    }
    .hero-banner::before { content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: radial-gradient(circle at 20% 30%, rgba(255,126,179,0.08) 0%, transparent 40%), radial-gradient(circle at 80% 70%, rgba(126,213,111,0.06) 0%, transparent 40%); }
    .hero-banner::after { content: ''; position: absolute; bottom: 0; left: 0; right: 0; height: 3px; background: linear-gradient(90deg, var(--cherry), var(--spring-green), var(--sky-blue), var(--sun-gold)); }
    .hero-banner h1 { position: relative; z-index: 1; font-size: 2.2rem !important; margin-bottom: 0.4rem !important; }
    .hero-banner p { position: relative; z-index: 1; color: var(--text-muted) !important; font-size: 0.95rem !important; margin: 0 !important; }
    .hero-icon { position: absolute; right: 3rem; top: 50%; transform: translateY(-50%); font-size: 5rem; opacity: 0.15; z-index: 0; }

    .divider-spring { height: 2px; background: linear-gradient(90deg, transparent, rgba(255,126,179,0.3), rgba(126,213,111,0.3), rgba(135,206,235,0.3), transparent); margin: 2rem 0; border: none; }

    .food-card {
        background: linear-gradient(135deg, rgba(255,245,238,0.9), rgba(255,255,255,0.9));
        border: 1px solid rgba(255,126,179,0.15); border-radius: 18px;
        padding: 1.5rem; transition: all 0.3s ease; backdrop-filter: blur(20px);
    }
    .food-card:hover { transform: translateY(-5px); box-shadow: 0 8px 25px rgba(255,126,179,0.15); }

    .stButton > button {
        background: linear-gradient(135deg, var(--cherry), var(--warm-orange)) !important;
        border: none !important; color: white !important; border-radius: 12px !important;
        padding: 0.55rem 1.8rem !important; font-weight: 600 !important;
        box-shadow: 0 4px 15px rgba(255,126,179,0.3);
    }
    .stButton > button:hover { transform: translateY(-3px) !important; box-shadow: 0 8px 25px rgba(255,126,179,0.4) !important; }

    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: rgba(255,126,179,0.3); border-radius: 3px; }

    @keyframes float { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-10px); } }
    .float-anim { animation: float 4s ease-in-out infinite; }

    .app-footer { text-align: center; padding: 2rem 0 0.5rem 0; margin-top: 2.5rem; border-top: 1px solid rgba(255,126,179,0.1); color: var(--text-muted) !important; font-size: 0.78rem !important; }
</style>
""", unsafe_allow_html=True)

# ==================== 加载数据 ====================
def load_data():
    data_dir = 'data'
    if not os.path.exists(data_dir):
        st.warning("数据文件不存在，请先运行 scrape_data.py 爬取数据")
        return None, None, None, None, None

    attractions = pd.read_csv(f'{data_dir}/attractions.csv')
    routes = pd.read_csv(f'{data_dir}/routes.csv')
    food = pd.read_csv(f'{data_dir}/food.csv')
    weather = pd.read_csv(f'{data_dir}/weather.csv')
    transport = pd.read_csv(f'{data_dir}/transport.csv')
    return attractions, routes, food, weather, transport

attractions, routes, food, weather, transport = load_data()

if attractions is None:
    st.stop()

weather_info = weather.iloc[0].to_dict() if len(weather) > 0 else {}

spring_colors = ['#ff7eb3', '#7ed56f', '#87ceeb', '#ffd93d', '#c3aed6', '#ff9a56', '#ffb3d9', '#b8e6b0']

def dark_fig(fig, height=None):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Microsoft YaHei", size=13, color="#3d2c2c"),
        legend_font=dict(color="#6b5a5a"),
        xaxis=dict(gridcolor="rgba(0,0,0,0.05)", tickfont=dict(color="#6b5a5a")),
        yaxis=dict(gridcolor="rgba(0,0,0,0.05)", tickfont=dict(color="#6b5a5a")),
    )
    if height: fig.update_layout(height=height)
    return fig

# ==================== 侧边栏 ====================
st.sidebar.markdown("""
<div style='text-align:center;padding:0.8rem 0 0.3rem 0;'>
    <div style='font-size:1.8rem;font-weight:700;background:linear-gradient(135deg,#ff7eb3,#7ed56f,#87ceeb);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;'>
        🌸 温州大学城春日漫游
    </div>
    <div style='font-size:0.72rem;color:#a89898;margin-top:0.2rem;letter-spacing:2px;text-transform:uppercase;'>
        SPRING CAMPUS TOUR
    </div>
</div>
<hr style='border-color:rgba(255,126,179,0.15);margin:0.5rem 0;'>
""", unsafe_allow_html=True)

page = st.sidebar.radio("导航", ["🌸 首页总览", "🏛️ 景点介绍", "🗺️ 路线规划", "🍜 美食推荐", "📊 数据分析", "🌤️ 春日天气"])

st.sidebar.markdown("<hr style='border-color:rgba(255,126,179,0.15);margin:0.5rem 0;'>", unsafe_allow_html=True)

temp = weather_info.get('temp_c', 22)
desc = weather_info.get('weather_desc', '晴间多云')
humidity = weather_info.get('humidity', 65)

st.sidebar.markdown(f"""
<div style='text-align:center;font-size:0.8rem;padding:0.8rem;
    background:linear-gradient(135deg,rgba(255,126,179,0.08),rgba(126,213,111,0.06));
    border-radius:14px;border:1px solid rgba(255,126,179,0.15);'>
    <div style='color:#ff7eb3;font-size:0.72rem;letter-spacing:1px;margin-bottom:0.3rem;'>TODAY</div>
    <div style='font-size:1.6rem;'>☀️</div>
    <div style='color:#3d2c2c;font-size:1.2rem;font-weight:700;margin:0.2rem 0;'>{temp}°C</div>
    <div style='color:#a89898;font-size:0.78rem;'>{desc} · 湿度{humidity}%</div>
    <div style='margin-top:0.5rem;padding:0.3rem;background:rgba(255,126,179,0.1);border-radius:8px;font-size:0.72rem;color:#ff7eb3;'>
        🌸 樱花盛花期
    </div>
</div>
""", unsafe_allow_html=True)

# ==================== 页面 ====================

if page == "🌸 首页总览":
    st.markdown("""
    <div class="hero-banner">
        <h1>🌸 温州大学城春日漫游</h1>
        <p>春风十里，不如遇见你 · 在温州大学城邂逅最美春天</p>
        <div class="hero-icon float-anim">🌸</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("景点总数", f"{len(attractions)}", "个景区")
    col2.metric("建议游玩", "10", "小时")
    col3.metric("预计花费", "220", "元/人")
    col4.metric("推荐指数", "4.5", "⭐")

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)

    st.markdown("### 🌸 春季特别推荐")
    cols = st.columns(3)
    for i, (_, attr) in enumerate(attractions.head(3).iterrows()):
        with cols[i]:
            st.markdown(f"""
            <div class="spring-card" style="min-height:160px;">
                <div style="display:flex;justify-content:space-between;align-items:start;margin-bottom:0.8rem;">
                    <h4 style="margin:0;color:#ff7eb3;">{attr['name']}</h4>
                    <span class="petal-tag">{'免费' if attr['ticket']==0 else f"¥{attr['ticket']}"}</span>
                </div>
                <p style="font-size:0.9rem;line-height:1.7;margin:0;">{attr['spring_feature']}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)

    st.markdown("### 📍 温州大学城简介")
    st.markdown("""
    <div class="spring-card">
        <p style="font-size:1rem;line-height:2;">
        温州大学城位于温州市瓯海区茶山高教园区，是浙南地区最大的高等教育集聚区。这里汇聚了温州大学、温州医科大学、温州商学院等多所知名高校。春季校园樱花盛开、茶山杜鹃争艳，是踏青赏花、感受学术氛围与春日浪漫的绝佳目的地。
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🎯 春游推荐理由")
    cols = st.columns(3)
    reasons = [("🌸 樱花盛放", "温州大学百米樱花大道"), ("🌿 踏青圣地", "茶山森林公园杜鹃花"), ("🍜 春日美食", "春卷清明饼等时令美味"), ("📸 拍照天堂", "花海校园随手出片"), ("💰 经济实惠", "大部分景点免费"), ("🚇 交通便利", "S1线直达")]
    for i, (title, desc) in enumerate(reasons):
        with cols[i % 3]:
            st.markdown(f"""<div class="feature-card" style="padding:1.2rem;"><h4 style="margin:0 0 0.5rem 0;color:#ff7eb3;">{title}</h4><p style="margin:0;font-size:0.9rem;">{desc}</p></div>""", unsafe_allow_html=True)

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)
    st.markdown("### 🗺️ 温州大学城地图")
    st.map(attractions[['lat', 'lon']], zoom=12, use_container_width=True, height=400)

elif page == "🏛️ 景点介绍":
    st.markdown("""<div class="hero-banner"><h1>🏛️ 景点介绍</h1><p>温州大学城六大景点 · 春季特色 · 评分 · 门票</p><div class="hero-icon">🏛️</div></div>""", unsafe_allow_html=True)

    selected = st.selectbox("选择景点", attractions['name'].tolist())
    attr = attractions[attractions['name'] == selected].iloc[0]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("评分", f"{'⭐' * int(attr['rating'])} {attr['rating']}")
    col2.metric("门票", "免费" if attr['ticket'] == 0 else f"¥{attr['ticket']}")
    col3.metric("游玩时长", f"{attr['visit_hours']}小时")
    col4.metric("日均游客", f"{attr['daily_visitors']:,}")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown(f"""<div class="spring-card"><h3 style="margin-top:0;">{attr['name']}</h3><p style="line-height:2;font-size:1rem;">{attr['description']}</p></div>""", unsafe_allow_html=True)
        st.markdown(f"""<div class="spring-card" style="border-left:4px solid #7ed56f;"><h4 style="margin:0 0 0.5rem 0;color:#7ed56f;">🌸 春季特色</h4><p style="line-height:1.8;margin:0;">{attr['spring_feature']}</p></div>""", unsafe_allow_html=True)
        st.markdown(f"""<div class="spring-card"><h4>💡 实用信息</h4><p>📍 <strong>地址：</strong>{attr['address']}</p><p>🕐 <strong>开放时间：</strong>{attr['open_time']}</p><p>📞 <strong>电话：</strong>{attr['phone']}</p><p>🚇 <strong>交通：</strong>{attr['transport']}</p></div>""", unsafe_allow_html=True)

    with col2:
        st.markdown(f"""<div class="spring-card" style="padding:2rem;text-align:center;"><div style="font-size:5rem;">{attr['name'][0]}</div><h3 style="color:#3d2c2c;">{attr['name']}</h3><p style="color:#a89898;">{attr['type']} · {attr['district']}</p><div style="margin:1rem 0;display:flex;gap:0.5rem;justify-content:center;flex-wrap:wrap;"><span class="petal-tag">{'免费' if attr['ticket']==0 else f'¥{attr["ticket"]}'}</span><span class="petal-tag green-tag">{attr['season'] if 'season' in attr.index else '四季皆宜'}</span></div></div>""", unsafe_allow_html=True)
        st.markdown("<div class='spring-card'><h4>📍 位置</h4>", unsafe_allow_html=True)
        st.map(pd.DataFrame([{"lat": attr["lat"], "lon": attr["lon"]}]), zoom=13)
        st.markdown("</div>", unsafe_allow_html=True)

elif page == "🗺️ 路线规划":
    st.markdown("""<div class="hero-banner"><h1>🗺️ 路线规划</h1><p>一日游精华路线 · 春季赏花专线 · 时间分配 · 费用预估</p><div class="hero-icon">🗺️</div></div>""", unsafe_allow_html=True)

    st.markdown("### ⏰ 春日赏花一日游时间线")
    for idx, row in routes.iterrows():
        c = spring_colors[idx % len(spring_colors)]
        st.markdown(f"""
        <div class="feature-card" style="padding:1rem 1.2rem;">
            <div style="display:flex;align-items:center;gap:1rem;">
                <div style="min-width:90px;text-align:center;">
                    <div style="font-size:1.3rem;font-weight:800;color:{c};">{row['time']}</div>
                    <div style="font-size:0.7rem;color:#a89898;">{row['duration']}分钟</div>
                </div>
                <div style="width:4px;height:50px;background:linear-gradient(180deg,{c},{c}66);border-radius:2px;"></div>
                <div style="flex:1;">
                    <div style="font-weight:700;font-size:1.05rem;color:{c};">{row['place']}</div>
                    <div style="font-size:0.88rem;color:#6b5a5a;">📌 {row['activity']} · 💰 {'免费' if row['cost']==0 else f'¥{row["cost"]}'}</div>
                    <div style="font-size:0.82rem;color:#a89898;margin-top:0.3rem;">🌸 {row['spring_tip']}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📈 时间分布")
        st.plotly_chart(dark_fig(px.bar(routes, x='time', y='duration', color='place', color_discrete_sequence=spring_colors, labels={'duration':'分钟','time':'时间'}).update_layout(showlegend=False), 350), use_container_width=True)
    with col2:
        st.markdown("### 💰 费用分布")
        st.plotly_chart(dark_fig(px.pie(routes[routes['cost']>0], values='cost', names='place', color_discrete_sequence=spring_colors), 350), use_container_width=True)

    total = routes['cost'].sum()
    c1, c2, c3 = st.columns(3)
    c1.metric("总花费", f"¥{total}")
    c2.metric("总时长", "10小时")
    c3.metric("景点数", "6个")

elif page == "🍜 美食推荐":
    st.markdown("""<div class="hero-banner"><h1>🍜 美食推荐</h1><p>温州特色美食 · 春季时令 · 评分对比 · 价格分析</p><div class="hero-icon">🍜</div></div>""", unsafe_allow_html=True)

    spring_foods = food[food['is_spring'] == True]
    if len(spring_foods) > 0:
        st.markdown("### 🌸 春季时令美食")
        cols = st.columns(2)
        for i, (_, f) in enumerate(spring_foods.iterrows()):
            with cols[i % 2]:
                st.markdown(f"""
                <div class="food-card">
                    <div style="display:flex;align-items:center;gap:1rem;margin-bottom:0.8rem;">
                        <span style="font-size:2.5rem;">🌿</span>
                        <div><h4 style="margin:0;color:#ff7eb3;">{f['name']}</h4><span class="petal-tag green-tag" style="font-size:0.7rem;">春季限定</span></div>
                    </div>
                    <p style="font-size:0.9rem;line-height:1.7;margin:0;">{f['description']}</p>
                    <div style="margin-top:0.8rem;display:flex;gap:0.5rem;">
                        <span class="petal-tag">{f['price_min']}-{f['price_max']}元</span>
                        <span class="petal-tag gold-tag">⭐ {f['rating']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)

    st.markdown("### 📊 全部美食评分")
    st.dataframe(food[['name','type','price_min','price_max','rating','recommend']].rename(columns={'name':'美食','type':'类型','price_min':'最低价','price_max':'最高价','rating':'评分','recommend':'推荐指数'}), use_container_width=True, hide_index=True)

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📊 评分对比")
        st.plotly_chart(dark_fig(px.bar(food, x='name', y='rating', color='type', color_discrete_sequence=spring_colors, labels={'rating':'评分','name':'美食'}), 350), use_container_width=True)
    with col2:
        st.markdown("### 💰 价格分布")
        st.plotly_chart(dark_fig(px.scatter(food, x='rating', y='price_avg', size='recommend', color='name', color_discrete_sequence=spring_colors, labels={'rating':'评分','price_avg':'人均(元)'}), 350), use_container_width=True)

    st.markdown("### 🎯 综合评价雷达图")
    top4 = food.nlargest(4, 'recommend')
    fig_radar = go.Figure()
    for i, (_, f) in enumerate(top4.iterrows()):
        vals = [f['rating'], 5 - f['price_avg']/20, f['recommend']/20, f['recommend']/20, f['reviews']/500]
        vals.append(vals[0])
        fig_radar.add_trace(go.Scatterpolar(r=vals, theta=['口味','价格','推荐度','人气','特色','口味'], fill='toself', name=f['name'], line=dict(color=spring_colors[i])))
    fig_radar.update_layout(polar=dict(bgcolor='rgba(0,0,0,0)', radialaxis=dict(gridcolor='rgba(0,0,0,0.05)', range=[0, 5])), paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#3d2c2c'), height=420)
    st.plotly_chart(fig_radar, use_container_width=True)

elif page == "📊 数据分析":
    st.markdown("""<div class="hero-banner"><h1>📊 数据分析</h1><p>景点数据统计 · 游客分析 · 评分分布 · 交互式图表</p><div class="hero-icon">📊</div></div>""", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("平均评分", f"{attractions['rating'].mean():.2f}")
    col2.metric("总日均游客", f"{attractions['daily_visitors'].sum():,}")
    col3.metric("免费景点", f"{(attractions['ticket']==0).sum()}个")
    col4.metric("平均游玩时长", f"{attractions['visit_hours'].mean():.1f}小时")

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📊 景点评分")
        st.plotly_chart(dark_fig(px.bar(attractions, x='name', y='rating', color='type', color_discrete_sequence=spring_colors, labels={'rating':'评分','name':'景点'}), 380), use_container_width=True)
    with col2:
        st.markdown("### 👥 游客量")
        st.plotly_chart(dark_fig(px.pie(attractions, values='daily_visitors', names='name', color_discrete_sequence=spring_colors), 380), use_container_width=True)

    st.markdown("### 🔥 景点热度雷达图")
    fig_hot = go.Figure()
    fig_hot.add_trace(go.Scatterpolar(r=attractions['rating'].tolist()+[attractions['rating'].tolist()[0]], theta=attractions['name'].tolist()+[attractions['name'].tolist()[0]], fill='toself', name='评分', line=dict(color='#ff7eb3')))
    fig_hot.update_layout(polar=dict(bgcolor='rgba(0,0,0,0)', radialaxis=dict(gridcolor='rgba(0,0,0,0.05)', range=[3.5, 5])), paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#3d2c2c'), height=450, showlegend=False)
    st.plotly_chart(fig_hot, use_container_width=True)

    st.markdown("### 📋 完整数据表")
    st.dataframe(attractions[['name','type','ticket','rating','visit_hours','daily_visitors','spring_feature']].rename(columns={'name':'景点','type':'类型','ticket':'门票','rating':'评分','visit_hours':'时长','daily_visitors':'日均游客','spring_feature':'春季特色'}), use_container_width=True, hide_index=True)

elif page == "🌤️ 春日天气":
    st.markdown("""<div class="hero-banner"><h1>🌤️ 春日天气</h1><p>实时天气 · 穿衣建议 · 赏花指数 · 出行提示</p><div class="hero-icon">🌤️</div></div>""", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown(f"""
        <div class='spring-card' style='text-align:center;padding:2rem;background:linear-gradient(135deg,rgba(255,126,179,0.08),rgba(135,206,235,0.08));border-top:3px solid #ff7eb3;'>
            <div class='float-anim' style='font-size:4.5rem;'>☀️</div>
            <div style='font-size:3rem;font-weight:800;color:#ff7eb3;margin:0.3rem 0;'>{temp}°C</div>
            <div style='font-size:1.1rem;color:#6b5a5a;'>{desc}</div>
            <div style='display:flex;gap:1rem;justify-content:center;margin-top:0.8rem;font-size:0.85rem;color:#a89898;'>
                <span>体感 {weather_info.get('feels_like_c',20)}°C</span><span>·</span><span>湿度 {humidity}%</span><span>·</span><span>UV {weather_info.get('uv_index',5)}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class='spring-card' style='height:100%;border-left:4px solid #7ed56f;'>
            <h4 style='margin-top:0;color:#7ed56f;'>🎯 今日出行建议</h4>
            <p style='font-size:1rem;line-height:2;'>春光明媚，非常适合户外活动！推荐前往茶山森林公园踏青赏花，或在温州大学樱花大道拍照打卡。建议下午4点后前往，光线最佳。</p>
            <div style='margin-top:1rem;display:flex;gap:0.5rem;flex-wrap:wrap;'>
                <span class='petal-tag green-tag'>户外活动: ✅ 适宜</span>
                <span class='petal-tag blue-tag'>赏花指数: ⭐⭐⭐⭐⭐</span>
                <span class='petal-tag'>拍照指数: ⭐⭐⭐⭐⭐</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)
    st.markdown("### 👗 穿衣建议")
    cols = st.columns(3)
    clothes = [("👕 上衣", "薄外套/卫衣/针织衫"), ("👖 下装", "牛仔裤/休闲裤/长裙"), ("👟 鞋子", "运动鞋/帆布鞋"), ("🕶️ 配饰", "太阳镜/遮阳帽"), ("☂️ 防晒", "SPF30+防晒霜"), ("📸 拍照", "浅色系/碎花/汉服")]
    for i, (t, r) in enumerate(clothes):
        with cols[i % 3]:
            st.markdown(f"""<div class="feature-card" style="padding:1rem;"><h4 style="margin:0 0 0.5rem 0;color:#ff7eb3;">{t}</h4><p style="margin:0;font-size:0.9rem;"><strong>{r}</strong></p></div>""", unsafe_allow_html=True)

    st.markdown("<div class='divider-spring'></div>", unsafe_allow_html=True)
    st.markdown("### 🌸 赏花日历")
    flower_data = pd.DataFrame({'月份':['1月','2月','3月','4月','5月','6月'],'梅花':[90,60,10,0,0,0],'樱花':[0,10,85,95,20,0],'杜鹃花':[0,0,30,80,90,40],'茶花':[50,80,60,20,0,0],'郁金香':[0,20,90,70,10,0]})
    st.plotly_chart(dark_fig(px.line(flower_data, x='月份', y=['梅花','樱花','杜鹃花','茶花','郁金香'], color_discrete_sequence=spring_colors[:5], labels={'value':'盛开指数','variable':'花卉'}), 400), use_container_width=True)
    st.info("💡 当前月份（3-4月）：樱花、杜鹃花、郁金香正值盛花期！")

# ==================== 页脚 ====================
st.markdown("""
<div class="app-footer">
    🌸 温州大学城春日漫游攻略 · 数据可视化课程大作业<br>
    学生：李添键 | 学号：24211870237<br>
    基于 Streamlit + Plotly 构建 · 春天色彩主题
</div>
""", unsafe_allow_html=True)
