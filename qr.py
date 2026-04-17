import streamlit as st
import pandas as pd
import pydeck as pdk
import numpy as np
import time
import qrcode
import io
from PIL import Image

# 1. CẤU HÌNH TRANG & GIAO DIỆN
st.set_page_config(page_title="AgriLoop Management System", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# SIDEBAR ĐIỀU HƯỚNG
st.sidebar.title("🌱 AgriLoop Hub")
app_mode = st.sidebar.radio("CHỨNG MINH GIẢI PHÁP:", 
    ["1. Luồng vận hành (Workflow)", 
     "2. Kết nối Cung - Cầu Pro", 
     "3. Bản đồ Tối ưu Vận chuyển",
     "4. Số hóa & Truy xuất QR"])

# --- TAB 1: LUỒNG VẬN HÀNH ---
if app_mode == "1. Luồng vận hành (Workflow)":
    st.header("🧠 Kiến trúc vận hành hệ thống")
    st.graphviz_chart('''
        digraph {
            rankdir=LR;
            node [shape=box, style=filled, color="#E1F5FE", fontname="Arial"];
            F [label="Nông dân", fillcolor="#C8E6C9"];
            M [label="Matching Engine", fillcolor="#BBDEFB"];
            P [label="Pooling Logistics", fillcolor="#BBDEFB"];
            T [label="Tài xế", fillcolor="#FFF9C4"];
            B [label="Nhà máy", fillcolor="#FFCCBC"];
            F -> M -> P -> T -> B;
            B -> F [label="Thanh toán & Số hóa", style=dotted];
        }
    ''')
    st.info("Sơ đồ thể hiện cách dữ liệu chảy xuyên suốt từ Nông dân đến Nhà máy qua bộ não AgriLoop.")

# --- TAB 2: KHỚP LỆNH PRO ---
elif app_mode == "2. Kết nối Cung - Cầu Pro":
    st.header("🤖 Thuật toán Khớp lệnh & Tối ưu lợi ích")
    col1, col2 = st.columns(2)
    with col1:
        st.write("**📦 Nguồn cung (Nông dân)**")
        farmers_df = pd.DataFrame({
            'Nông dân': ['Hân', 'An', 'Bình', 'Chi'],
            'Sản phẩm': ['Vỏ trấu', 'Rơm rạ', 'Vỏ trấu', 'Vỏ trấu'],
            'Khối lượng (Tấn)': [5, 10, 3, 7]
        })
        st.table(farmers_df)
    with col2:
        st.write("**🏭 Nhu cầu (Nhà máy)**")
        st.table(pd.DataFrame({'Nhà máy': ['Bio-Fuel X'], 'Cần mua': ['Vỏ trấu'], 'Số lượng': [20]}))

    if st.button("🚀 KÍCH HOẠT MATCHING"):
        with st.spinner('Đang khớp lệnh tối ưu...'):
            time.sleep(1)
            st.success("🎉 Đã tìm thấy phương án tối ưu: Ghép 3 đơn hàng vỏ trấu!")
            m1, m2, m3 = st.columns(3)
            m1.metric("Tổng lượng gom", "15 Tấn", "Vỏ trấu")
            m2.metric("Chi phí vận tải", "-25%", "Tiết kiệm")
            m3.metric("Matching Score", "98/100", "Rất cao")
            st.code("Lộ trình đề xuất: Farm Hân -> Farm Bình -> Farm Chi -> Nhà máy Bio-Fuel X", language="text")

# --- TAB 3: BẢN ĐỒ ---
elif app_mode == "3. Bản đồ Tối ưu Vận chuyển":
    st.header("📍 Mô phỏng lộ trình điều hướng GPS")
    view_state = pdk.ViewState(latitude=10.76, longitude=106.66, zoom=12, pitch=45)
    arc_data = pd.DataFrame({
        's_lon': [106.67, 106.65, 106.64], 's_lat': [10.77, 10.75, 10.74],
        't_lon': [106.66, 106.66, 106.66], 't_lat': [10.76, 10.76, 10.76]
    })
    layer = pdk.Layer("ArcLayer", arc_data, get_source_position="[s_lon, s_lat]", get_target_position="[t_lon, t_lat]", get_source_color=[40, 167, 69], get_target_color=[220, 53, 69], get_width=5)
    st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view_state))
    st.write("Các đường Arc thể hiện việc gom hàng từ nhiều điểm về một đầu mối duy nhất.")

# --- TAB 4: TRUY XUẤT QR ---
elif app_mode == "4. Số hóa & Truy xuất QR":
    st.header("🆔 Số hóa & Truy xuất nguồn gốc (QR)")
    c1, c2 = st.columns([1, 2])
    with c1:
        bid = st.text_input("Nhập mã lô hàng:", "AL-2026-001")
        if st.button("Tạo QR Code"):
            qr = qrcode.make(f"AgriLoop Traceability: {bid} | Origin: Farm Han | Quality: A")
            buf = io.BytesIO()
            qr.save(buf, format="PNG")
            st.image(buf, caption=f"Mã QR định danh lô {bid}", width=200)
    with c2:
        st.write("**📜 Nhật ký hành trình lô hàng**")
        history = pd.DataFrame([
            {"Thời gian": "17/04/2026 08:00", "Sự kiện": "Thu gom tại Farm Hân", "Trạng thái": "✅ GPS Verified"},
            {"Thời gian": "17/04/2026 14:00", "Sự kiện": "Vận chuyển bởi Tài xế An", "Trạng thái": "🚚 In Transit"},
            {"Thời gian": "17/04/2026 16:00", "Sự kiện": "Nhập kho Bio-Fuel X", "Trạng thái": "🏁 Completed"}
        ])
        st.table(history)
