import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu
data = {
    'Họ tên': ['Phạm Bảo Trang', 'Mai Thùy Trang', 'Nguyễn Bảo Trâm', 'Võ Ngọc Bảo Trâm', 'Lâm Thị Thanh Tuyền', 'Nguyễn Minh Tiến',#1. Tạo frame
import pandas as pd

data = {
    'Ho_ten': ['],
    'Chuyen_can': [8.0, 9.0, 7.0, 9.5, 8.5, 6.0, 9.0, 7.5, 8.0, 9.0],Phạm Bảo Trang', 'Mai Thùy Trang', 'Nguyễn Bảo Trâm', 'Võ Ngọc Bảo Trâm', 'Lâm Thị Thanh Tuyền', 'Nguyễn Minh Tiến', 'Trần Trọng Phúc Tri', 'Lê Phước Anh Tuấn', 'Nguyễn Thị Yến Ni', 'Nguyễn Kiều Oanh'
    'Giua_ky': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 8.5],
    'Cuoi_ky': [8.0, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 8.0, 8.5]
}

df = pd.DataFrame(data)
print("Bảng điểm ban đầu:")
display(df) #1. Tạo frame
import pandas as pd

data = {
    'Ho_ten': ['],
    'Chuyen_can': [8.0, 9.0, 7.0, 9.5, 8.5, 6.0, 9.0, 7.5, 8.0, 9.0],Phạm Bảo Trang', 'Mai Thùy Trang', 'Nguyễn Bảo Trâm', 'Võ Ngọc Bảo Trâm', 'Lâm Thị Thanh Tuyền', 'Nguyễn Minh Tiến', 'Trần Trọng Phúc Tri', 'Lê Phước Anh Tuấn', 'Nguyễn Thị Yến Ni', 'Nguyễn Kiều Oanh'
    'Giua_ky': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 8.5],
    'Cuoi_ky': [8.0, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 8.0, 8.5]
}

df = pd.DataFrame(data)
print("Bảng điểm ban đầu:")
display(df)],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.5, 6.0, 9.0, 7.5, 8.0, 9.0],
    'Giữa kỳ': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 8.5],
    'Cuối kỳ': [8.0, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 8.0, 8.5]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết & 3. Xếp loại
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, use_container_width=True)

# 4. Hiển thị thông tin thống kê
st.subheader("2. Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (>= 5.0)", f"{so_dat} / {len(df)}")

st.write(f"- **Sinh viên điểm cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
st.write(f"- **Sinh viên điểm thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 5. Selectbox chọn sinh viên
st.subheader("3. Tra cứu điểm từng sinh viên")
ten_chon = st.selectbox("Chọn sinh viên cần xem:", df['Họ tên'])
sv_info = df[df['Họ tên'] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_info['Chuyên cần'])
c2.metric("Giữa kỳ", sv_info['Giữa kỳ'])
c3.metric("Cuối kỳ", sv_info['Cuối kỳ'])
c4.metric("Tổng kết", sv_info['Tổng kết'])
c5.metric("Xếp loại", sv_info['Xếp loại'])

# 6. Biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df['Họ tên'], df['Tổng kết'], color='#5D9CEC')
ax.set_title('Biểu đồ điểm tổng kết của 10 sinh viên', fontsize=13, fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Họ tên')
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis='x', linestyle='--', alpha=0.6)
st.pyplot(fig)

# Thông tin người tạo ở cuối trang
st.divider()
st.caption("Thực hiện bởi: Phạm Bảo Trang - MSSV: [Điền MSSV của em vào đây]")
