import streamlit as st
import pandas as pd

# 頁面基本設定
st.set_page_config(
    page_title="750萬理財房貸三軌戰略系統",
    page_icon="📈",
    layout="wide"
)

# 自訂 CSS 樣式
st.markdown("""
<style>
    .metric-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .stButton>button {
        width: 100%;
        background-color: #1E88E5;
        color: white;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.title("🏛️ 750萬理財房貸「三軌黃金戰略」決策 App")
st.caption("50% 00631L (正二) | 30% 00662 (NASDAQ) | 20% 00757 (FANG+) | 雙 0 稅務防護罩")

# 側邊欄：基礎數據與資產狀態設定
st.sidebar.header("⚙️ 房貸與資產現況設定")
mortgage_rate = st.sidebar.number_input("理財房貸年利率 (%)", value=2.4, step=0.1) / 100

st.sidebar.subheader("💰 四大資金池目前已動用金額")
used_pool1 = st.sidebar.number_input("池一：首批試探倉 (上限 150萬)", value=1500000, step=50000)
used_pool2 = st.sidebar.number_input("池二：常規扣款池 (上限 150萬)", value=125000, step=125000)
used_pool3 = st.sidebar.number_input("池三：重砲加碼池 (上限 300萬)", value=0, step=50000)
used_pool4 = st.sidebar.number_input("池四：海嘯預備金 (上限 150萬)", value=0, step=50000)

total_borrowed = used_pool1 + used_pool2 + used_pool3 + used_pool4
monthly_interest = total_borrowed * (mortgage_rate / 12)

# --- 頂部儀表板 KPI ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("當前房貸總借額", f"${total_borrowed:,.0f} 元", f"上限 750 萬 ({total_borrowed/7500000*100:.1f}%)")
with col2:
    st.metric("當月硬性利息支出", f"${monthly_interest:,.0f} 元", "按日計息/隨借隨還", delta_color="inverse")
with col3:
    st.metric("剩餘可用房貸額度", f"${7500000 - total_borrowed:,.0f} 元", "低檔加碼預備金")
with col4:
    safe_status = "🟢 安全 (≤80%)" if total_borrowed <= 6000000 else "🔴 警戒 (>80%)"
    st.metric("風控安全狀態", safe_status, "上限 600 萬 (80%防線)")

st.divider()

# --- 分頁功能 ---
tab1, tab2, tab3 = st.tabs(["📊 當月下單算牌器", "🏦 資金池進度監控", "🎯 獲利還款里程碑"])

# TAB 1: 當月下單算牌器
with tab1:
    st.header("🎯 當月下單金額精算 (5:3:2 矩陣)")
    st.write("請選擇當前市場技術指標觸發的 Zone：")
    
    zone = st.radio(
        "選擇市場回檔級距：",
        [
            "Zone 1：常態高檔 (未觸月線) ➔ 常規 12.5 萬",
            "Zone 2：微幅修正 (拉回 -3% ~ -5% / 觸及月線 20MA) ➔ 加碼 25 萬",
            "Zone 3：中度拉回 (拉回 -6% ~ -10% / 觸及季線 60MA) ➔ 加碼 50 萬",
            "Zone 4：深度洗盤 (拉回 -11% ~ -15% / 觸及半年線 120MA) ➔ 加碼 100 萬",
            "Zone 5：進入熊市 (拉回 -16% ~ -25% / 跌破半年線) ➔ 池三清空",
        ]
    )

    # 基礎金額計算
    base_00631L = 62500
    base_00662 = 37500
    base_00757 = 25000
    
    add_amount = 0
    pool_source = "池二 (常規池)"

    if "Zone 1" in zone:
        add_amount = 0
    elif "Zone 2" in zone:
        add_amount = 250000
        pool_source = "池二 12.5萬 + 池三 25萬"
    elif "Zone 3" in zone:
        add_amount = 500000
        pool_source = "池二 12.5萬 + 池三 50萬"
    elif "Zone 4" in zone:
        add_amount = 1000000
        pool_source = "池二 12.5萬 + 池三 100萬"
    elif "Zone 5" in zone:
        add_amount = 3000000 - used_pool3
        pool_source = "池三剩餘預備金全數打光"

    add_00631L = add_amount * 0.50
    add_00662 = add_amount * 0.30
    add_00757 = add_amount * 0.20

    total_00631L = base_00631L + add_00631L
    total_00662 = base_00662 + add_00662
    total_00757 = base_00757 + add_00757
    grand_total = total_00631L + total_00662 + total_00757

    st.subheader("💡 當月精確下單指令卡")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info(f"### 00631L (台指正二)\n## **${total_00631L:,.0f} 元**\n(常規 $62,500 + 加碼 ${add_00631L:,.0f})")
    with c2:
        st.info(f"### 00662 (NASDAQ-100)\n## **${total_00662:,.0f} 元**\n(常規 $37,500 + 加碼 ${add_00662:,.0f})")
    with c3:
        st.info(f"### 00757 (統一 FANG+)\n## **${total_00757:,.0f} 元**\n(常規 $25,000 + 加碼 ${add_00757:,.0f})")

    st.success(f"📌 **當月應自理財房貸撥款總金額：${grand_total:,.0f} 元**（動用來源：{pool_source}）")

# TAB 2: 資金池進度監控
with tab2:
    st.header("🏦 四大戰術資金池即時狀態")
    
    pools = [
        ("池一：首批試探倉", used_pool1, 1500000, "開局一次性建倉"),
        ("池二：常規扣款池", used_pool2, 1500000, "每月 12.5 萬分 12 期"),
        ("池三：重砲加碼池", used_pool3, 3000000, "Zone 2~5 觸發使用"),
        ("池四：海嘯預備金", used_pool4, 1500000, "回檔 >25% 金融海嘯啟動")
    ]
    
    for name, used, cap, desc in pools:
        col_a, col_b = st.columns([3, 1])
        with col_a:
            st.write(f"**{name}** ({desc})")
            st.progress(min(used / cap, 1.0))
        with col_b:
            st.write(f"${used:,.0f} / ${cap:,.0f}")

# TAB 3: 獲利還款里程碑
with tab3:
    st.header("🎯 賣股償還房貸本金里程碑")
    
    current_portfolio = st.number_input("請輸入當前股票總市值 (元)：", value=int(total_borrowed * 1.2), step=100000)
    profit = current_portfolio - total_borrowed
    
    st.metric("目前帳面總獲利", f"${profit:,.0f} 元", f"報酬率 {(profit/total_borrowed*100) if total_borrowed > 0 else 0:.1f}%")
    
    st.subheader("🚩 還款計畫階段執行指引")
    
    # 里程碑 1
    m1_target = 3000000
    if profit >= m1_target:
        st.success("✅ **【里程碑 1 已達成！】** 建議處分 **150 萬元 00757** 歸還房貸本金！\n👉 **效果：** 每月利息立刻**永久減少約 $3,000 元**！")
    else:
        st.warning(f"⏳ **【里程碑 1（淨賺 300 萬）】** 還差 ${m1_target - profit:,.0f} 元 達標。（達標後賣出 150 萬 00757 還本金，月省 $3,000 利息）")
        
    # 里程碑 2
    m2_target = 6000000
    if profit >= m2_target:
        st.success("✅ **【里程碑 2 已達成！】** 建議處分 **250 萬元 00631L** 歸還房貸本金！\n👉 **效果：** 每月利息再**少 $5,000 元**（房貸本金降至 350 萬）！")
    else:
        st.info(f"⏳ **【里程碑 2（淨賺 600 萬）】** 還差 ${m2_target - profit:,.0f} 元 达標。")

    # 里程碑 3
    m3_target = 9000000
    if profit >= m3_target:
        st.balloons()
        st.success("🎉 **【里程碑 3 完全解鎖！】** 750 萬房貸可全數清償完畢！解鎖完全無負債、無利息的自由人生！")
    else:
        st.info(f"⏳ **【終極里程碑 3（淨賺 900 萬）】** 房貸 100% 完全清償歸零。")
      
