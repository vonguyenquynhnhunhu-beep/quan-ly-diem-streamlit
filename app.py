import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="QUẢN LÝ ĐIỂM SINH VIÊN", layout="centered")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ và tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 6.5, 9.5, 7.5, 6.0, 9.0, 7.0, 7.5, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.5],
    "Cuối kỳ": [8.0, 8.5, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5],
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]
).round(2)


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

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{sv_max['Họ và tên']} ({sv_max['Tong_ket']:.2f})")
col3.metric("Thấp nhất", f"{sv_min['Họ và tên']} ({sv_min['Tong_ket']:.2f})")
col4.metric("Số SV đạt", f"{so_dat}/{len(df)}")

st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Họ và tên"].tolist())
sv = df[df["Họ và tên"] == ten_chon].iloc[0]

st.write(
    f"- **Chuyên cần:** {sv['Chuyên cần']}  \n"
    f"- **Giữa kỳ:** {sv['Giữa kỳ']}  \n"
    f"- **Cuối kỳ:** {sv['Cuối kỳ']}  \n"
    f"- **Điểm tổng kết:** {sv['Tong_ket']:.2f}  \n"
    f"- **Xếp loại:** {sv['Xep_loai']}"
)

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df["Họ và tên"], df["Tong_ket"], color="#5B9BD5")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.set_xticks([0, 2.5, 5, 7.5, 10])
ax.invert_yaxis()
plt.tight_layout()
st.pyplot(fig)

st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 32px;'>"
    "Người tạo: Võ Nguyễn Quỳnh Như - MSSV: 042308012711"
    "</p>",
    unsafe_allow_html=True,
)
