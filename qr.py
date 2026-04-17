import streamlit as st
import qrcode
from PIL import Image
import io

# Thêm "4. Truy xuất nguồn gốc" vào danh sách app_mode ở Sidebar
# app_mode = st.sidebar.radio(..., ["..., "4. Truy xuất nguồn gốc"])

if app_mode == "4. Truy xuất nguồn gốc":
    st.subheader("🆔 Truy xuất nguồn gốc bằng Hộ chiếu số (Digital Passport)")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        batch_id = st.text_input("Nhập mã lô hàng:", "AL-2026-001")
        if st.button("Tạo mã QR truy xuất"):
            # Tạo QR code chứa link hoặc thông tin lô hàng
            qr_data = f"AgriLoop Traceability: {batch_id}\nOrigin: Farm Hân\nQuality: Grade A"
            qr = qrcode.make(qr_data)
            
            # Chuyển ảnh sang dạng Streamlit hiển thị được
            buf = io.BytesIO()
            qr.save(buf)
            st.image(buf, caption=f"Mã QR của lô hàng {batch_id}", width=200)
    
    with col2:
        st.write("### 📜 Nhật ký hành trình (Digital Ledger)")
        # Giả lập dòng thời gian
        history = [
            {"Thời gian": "17/04/2026 08:00", "Sự kiện": "Thu gom tại Farm Hân", "Trạng thái": "✅ Đã xác thực GPS"},
            {"Thời gian": "17/04/2026 10:30", "Sự kiện": "Kiểm định tại điểm tập kết", "Trạng thái": "✅ Độ ẩm < 15%"},
            {"Thời gian": "17/04/2026 14:00", "Sự kiện": "Vận chuyển bởi Tài xế An", "Trạng thái": "🚚 Đang di chuyển"},
            {"Thời gian": "17/04/2026 16:00", "Sự kiện": "Nhập kho Nhà máy Bio-Fuel X", "Trạng thái": "🏁 Hoàn thành"}
        ]
        st.table(pd.DataFrame(history))
        
    st.warning("💡 Dữ liệu này được lưu trữ bất biến, giúp nhà máy dễ dàng truy xuất để làm báo cáo phát thải Carbon (ESG).")