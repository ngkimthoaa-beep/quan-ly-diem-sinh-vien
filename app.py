import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==================== DỮ LIỆU ====================
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.5, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Giua_ky":   [7.5, 8.5, 6.5, 9.0, 7.0, 6.0, 8.0, 7.0, 8.5, 9.0],
    "Cuoi_ky":   [8.0, 9.0, 7.0, 9.5, 7.5, 6.5, 8.5, 7.5, 8.0, 9.5]
}

df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# ==================== GIAO DIỆN ====================
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# Thống kê
diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

st.subheader("Thống kê")
col1, col2, col3 = st.columns(3)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt", so_dat)
col3.metric("Tổng số sinh viên", len(df))

st.write(f"**Sinh viên điểm cao nhất:** {sv_cao['Ho_ten']} ({sv_cao['Tong_ket']} điểm)")
st.write(f"**Sinh viên điểm thấp nhất:** {sv_thap['Ho_ten']} ({sv_thap['Tong_ket']} điểm)")

# Selectbox chọn sinh viên
st.subheader("Tra cứu thông tin sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())

sv = df[df["Ho_ten"] == ten_sv].iloc[0]
st.write(f"**Họ tên:** {sv['Ho_ten']}")
st.write(f"**Điểm chuyên cần:** {sv['Chuyen_can']}")
st.write(f"**Điểm giữa kỳ:** {sv['Giua_ky']}")
st.write(f"**Điểm cuối kỳ:** {sv['Cuoi_ky']}")
st.write(f"**Điểm tổng kết:** {sv['Tong_ket']}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="steelblue")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.7)
st.pyplot(fig)

# Thông tin người tạo (thay bằng tên và MSSV thật của bạn)
st.markdown("---")
st.markdown("<p style='font-size:12px; text-align:center;'>Họ tên: Nguyễn Thị Kim Thoa | MSSV: 051308002940</p>", unsafe_allow_html=True)
