# QUAN LY DIEM SINH VIEN BANG STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cau hinh trang web
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 2. Tao du lieu sinh vien
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],

    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 9],

    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 10],

    "Cuoi_ky": [8, 9, 7, 8, 9, 7, 8, 8, 9, 9]
}

df = pd.DataFrame(data)

# 3. Tinh diem tong ket
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

# 4. Xep loai sinh vien
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. Tieu de website
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")

st.write("Ứng dụng quản lý và thống kê điểm học tập của sinh viên.")

# 6. Hien thi bang diem
st.subheader("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(
    bang_diem,
    use_container_width=True,
    hide_index=True
)

# 7. Thong ke diem
st.subheader("2. Thống kê kết quả học tập")

diem_tb = df["Tong_ket"].mean()

sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]

sv_dat = (df["Tong_ket"] >= 5).sum()

# Chia thanh 4 cot
cot1, cot2, cot3, cot4 = st.columns(4)

cot1.metric("Điểm trung bình", round(diem_tb, 2))

cot2.metric(
    "Điểm cao nhất",
    f'{sv_max["Tong_ket"]:.2f}'
)

cot3.metric(
    "Điểm thấp nhất",
    f'{sv_min["Tong_ket"]:.2f}'
)

cot4.metric("Số sinh viên đạt", sv_dat)

st.write("**Sinh viên có điểm cao nhất:**",
         sv_max["Ho_ten"])

st.write("**Sinh viên có điểm thấp nhất:**",
         sv_min["Ho_ten"])

# 8. Chon sinh vien bang Selectbox
st.subheader("3. Tra cứu điểm sinh viên")

ten = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

# Lay thong tin sinh vien duoc chon
sv = df[df["Ho_ten"] == ten].iloc[0]

st.write("### Thông tin sinh viên:", ten)

st.write("Điểm chuyên cần:", sv["Chuyen_can"])

st.write("Điểm giữa kỳ:", sv["Giua_ky"])

st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])

st.write("Điểm tổng kết:", round(sv["Tong_ket"], 2))

st.write("Xếp loại:", sv["Xep_loai"])

# 9. Ve bieu do
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")

ax.set_xlabel("Điểm tổng kết")

ax.set_ylabel("Họ tên sinh viên")

ax.set_xlim(0, 10)

fig.tight_layout()

st.pyplot(fig)

plt.close(fig)

# 10. Thong tin nguoi tao
st.markdown("---")

st.caption("Người tạo ứng dụng: [Họ và tên của bạn]")

st.caption("MSSV: [Mã số sinh viên của bạn]")
