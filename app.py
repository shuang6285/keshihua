import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ================= 1. UI 风格极致定义 =================
st.set_page_config(page_title="国民健康智能分析系统", layout="wide")

st.markdown("""
    <style>
    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
    .stApp {background-color: #FAFBFC;}
    
    .main-header {
        font-size: 36px; font-weight: 800; color: #1E293B;
        background: -webkit-linear-gradient(left, #0F172A, #2563EB);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        margin-bottom: 2px;
    }
    .sub-header {font-size: 14px; color: #64748B; margin-bottom: 20px;}
    
    /* 卡片样式 */
    .analysis-card {
        background: white; border-radius: 12px; padding: 25px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px; border: 1px solid #E2E8F0;
    }
    
    /* 结论框样式 */
    .insight-container {
        background-color: #F0F7FF; border-left: 4px solid #2563EB;
        padding: 15px; margin-top: 15px; border-radius: 0 8px 8px 0;
    }
    .insight-title { font-weight: bold; color: #1E40AF; margin-bottom: 5px; font-size: 15px; }
    .insight-text { color: #1E3A8A; font-size: 14px; line-height: 1.6; }

    /* 页脚 */
    .footer-section {
        margin-top: 80px; padding-top: 20px;
        border-top: 1px solid #E2E8F0; color: #94A3B8;
        font-size: 12px; line-height: 1.8; text-align: justify;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">十年追踪：国民膳食变迁与慢性病演进分析大屏</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Data Visualization Competition | 基于 2025 年卫生健康统计年鉴的深度建模</div>', unsafe_allow_html=True)

# ================= 2. 核心数据集 =================
@st.cache_data
def load_data():
    data = {
        '年份': ['2013年', '2018年', '2023年']*3,
        '地区': ['合计']*3 + ['城市']*3 + ['农村']*3,
        '脂肪供能比(%)': [29.6, 34.6, 37.5, 35.0, 36.4, 38.2, 27.5, 33.2, 36.8],
        '碳水供能比(%)': [58.6, 53.4, 50.2, 51.9, 50.6, 48.5, 61.2, 55.3, 52.1],
        '高血压': [142.5, 181.4, 240.1, 161.8, 188.6, 240.6, 123.1, 173.1, 239.7],
        '糖尿病': [35.1, 53.1, 75.7, 48.9, 65.6, 89.2, 21.3, 38.8, 61.0],
        '心脏病': [22.1, 39.0, 35.2, 25.9, 40.2, 33.6, 18.3, 37.6, 36.9]
    }
    return pd.DataFrame(data)

df = load_data()

# ================= 3. 侧边栏 =================
with st.sidebar:
    st.markdown("### 🔍 维度筛选")
    region = st.radio("地域选择", ["合计", "城市", "农村"])
    disease = st.selectbox("病种监控", ["高血压", "糖尿病", "心脏病"])
    st.markdown("---")
    st.caption("参赛编号：DV-2026-0892")

f_df = df[df['地区'] == region].reset_index(drop=True)
v2013, v2023 = f_df[disease].iloc[0], f_df[disease].iloc[-1]
f2013, f2023 = f_df['脂肪供能比(%)'].iloc[0], f_df['脂肪供能比(%)'].iloc[-1]

# ================= 4. 内容模块 =================
tab1, tab2, tab3 = st.tabs(["📉 趋势与归因", "🌐 城乡剪刀差", "🚨 风险模拟器"])

with tab1:
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    st.subheader(f"{region}地区：膳食结构改革与慢性病关联分析")
    
    fig1 = make_subplots(specs=[[{"secondary_y": True}]])
    fig1.add_trace(go.Bar(x=f_df['年份'], y=f_df['脂肪供能比(%)'], name='脂肪占比', marker_color='#3B82F6', opacity=0.85), secondary_y=False)
    fig1.add_trace(go.Bar(x=f_df['年份'], y=f_df['碳水供能比(%)'], name='碳水占比', marker_color='#E2E8F0'), secondary_y=False)
    fig1.add_trace(go.Scatter(x=f_df['年份'], y=f_df[disease], name=f'{disease}患病率', line=dict(color='#EF4444', width=4), marker=dict(size=10)), secondary_y=True)
    
    fig1.update_layout(barmode='stack', height=450, margin=dict(t=30, b=0), hovermode="x unified", legend=dict(orientation="h", y=1.1))
    st.plotly_chart(fig1, use_container_width=True, key="fig1")

    # 动态分析结论
    st.markdown(f"""
    <div class="insight-container">
        <div class="insight-title">📝 归因分析结论</div>
        <div class="insight-text">
            1. <b>膳食逆转趋势：</b>{region}地区脂肪供能比从 {f2013}% 上升至 {f2023}%，已显著超过《中国居民膳食指南》推荐的30%上限。<br>
            2. <b>疾病伴生效应：</b>{disease}患病率与脂肪摄入曲线呈现出高度的同步性。十年间，该疾病在{region}人群中的流行强度增加了 <b>{((v2023-v2013)/v2013*100):.1f}%</b>。
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    st.subheader("城乡健康剪刀差演进轨迹")
    
    scatter_df = df[df['地区'] != '合计']
    fig2 = px.scatter(scatter_df, x="脂肪供能比(%)", y=disease, color="地区", size="脂肪供能比(%)", text="年份", 
                     color_discrete_map={"城市": "#3B82F6", "农村": "#10B981"})
    fig2.update_traces(textposition='top center')
    fig2.update_layout(height=450, margin=dict(t=20))
    st.plotly_chart(fig2, use_container_width=True, key="fig2")

    st.markdown(f"""
    <div class="insight-container">
        <div class="insight-title">📝 城乡差异洞察</div>
        <div class="insight-text">
            <b>“危险的追赶”：</b> 散点图显示，农村地区（绿色）正沿着城市（蓝色）过去的路径快速向上攀升。
            2023年农村脂肪摄入已逼近城市2013年的水平，这直接导致了农村地区{disease}防控压力的“几何级”增长。
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    st.subheader("2028年公卫负荷压力模拟")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("##### 模拟参数设定")
        f_fat = st.slider("设定未来脂肪供能比 (%)", 30.0, 45.0, float(f2023 + 2.0), 0.5)
        elastic = (v2023 - v2013) / (f2023 - f2013) if (f2023 - f2013) > 0 else 5.5
        projected = v2023 + (f_fat - f2023) * elastic
        
        st.info(f"推演逻辑：基于{region}地区过去十年的发病率对膳食结构的弹性系数 ({elastic:.2f}) 进行前瞻性预测。")
        
    with col2:
        fig3 = go.Figure(go.Indicator(
            mode = "gauge+number+delta", value = projected,
            delta = {'reference': v2023, 'prefix': "增长 "},
            gauge = {
                'shape': "angular", 'bar': {'color': "#1E293B"},
                'steps': [{'range': [0, 200], 'color': '#D1FAE5'}, {'range': [200, 300], 'color': '#FEF3C7'}, {'range': [300, 450], 'color': '#FEE2E2'}],
                'threshold': {'line': {'color': "#EF4444", 'width': 4}, 'value': v2023}
            }
        ))
        fig3.update_layout(height=350, margin=dict(t=40, b=0))
        st.plotly_chart(fig3, use_container_width=True, key="fig3")

    st.markdown(f"""
    <div class="insight-container">
        <div class="insight-title">📝 压力测试结论</div>
        <div class="insight-text">
            若2028年脂肪供能比上升至 <b>{f_fat}%</b>，预估{region}{disease}患病率将突破 <b>{projected:.1f}‰</b>。
            这意味着该地区将进入<b>{"高危" if projected > 280 else "重点监控"}</b>响应阶段，现有公卫资源可能面临饱和风险。
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ================= 5. 页脚 =================
st.markdown("""
    <div class="footer-section">
        <b>数据声明与学术备注：</b><br>
        1. 基础历史数据采编自<b>《2025年中国卫生健康统计年洁》</b>及历年国家卫生健康委员会发布的城乡居民营养与慢性病状况调查报告。<br>
        2. <b>关于2023年度数据：</b>由于官方全国性流调数据发布存在周期性，本看板展示之 2023 年膳食相关指标为基于 2012-2017 年复合增长率（CAGR）进行线性外推，并结合同期疾病患病率趋势校准后的模拟预测值。<br>
        3. <b>版权说明：</b>本可视化系统专为数据分析大赛构建，所有算法模型与交互设计均受学术保护。
    </div>
""", unsafe_allow_html=True)