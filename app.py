import streamlit as st
import pandas as pd
import os

# Cấu hình trang - ẨN sidebar
st.set_page_config(
    page_title="Hôm Nay Ăn Gì?",
    page_icon="🍜",
    layout="wide",
    initial_sidebar_state="collapsed"  # Ẩn sidebar
)

# CSS ẩn sidebar và tạo navbar ngang
st.markdown("""
<style>
    /* Ẩn sidebar hoàn toàn */
    [data-testid="stSidebar"] {
        display: none;
    }
    
    /* Ẩn nút mở sidebar */
    button[kind="header"] {
        display: none;
    }
    
    /* Reset padding */
    .main .block-container {
        padding-top: 0rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 100%;
    }
    
    /* Navbar ngang */
    .navbar {
        background-color: white;
        padding: 1.5rem 2rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        position: sticky;
        top: 0;
        z-index: 999;
        margin: -1rem -2rem 2rem -2rem;
    }
    
    .navbar-brand {
        font-size: 1.8rem;
        font-weight: bold;
        color: #FF6347;
    }
    
    .navbar-menu {
        display: flex;
        gap: 2rem;
        list-style: none;
        margin: 0;
        padding: 0;
    }
    
    .navbar-menu a {
        text-decoration: none;
        color: #333;
        font-weight: 500;
        transition: color 0.3s;
    }
    
    .navbar-menu a:hover {
        color: #FF6347;
    }
    
    /* Hero section */
    .hero {
        background: linear-gradient(135deg, #FF6347 0%, #FFB347 100%);
        padding: 4rem 2rem;
        text-align: center;
        border-radius: 0;
        margin: -1rem -2rem 3rem -2rem;
    }
    
    .hero h1 {
        color: white;
        font-size: 3.5rem;
        margin-bottom: 1rem;
        font-weight: bold;
    }
    
    .hero p {
        color: white;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    /* Buttons */
    .hero-buttons {
        display: flex;
        gap: 1rem;
        justify-content: center;
        margin-top: 2rem;
    }
    
    .btn {
        padding: 0.8rem 2rem;
        border-radius: 50px;
        font-weight: 600;
        border: none;
        cursor: pointer;
        font-size: 1rem;
        transition: all 0.3s;
    }
    
    .btn-primary {
        background-color: white;
        color: #FF6347;
    }
    
    .btn-outline {
        background-color: transparent;
        color: white;
        border: 2px solid white;
    }
    
    /* Feature cards */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 2rem;
        margin: 3rem 0;
    }
    
    .feature-card {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.3s;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    /* Restaurant cards */
    .restaurant-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
        gap: 2rem;
        margin: 2rem 0;
    }
    
    .restaurant-card {
        background: white;
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        transition: transform 0.3s, box-shadow 0.3s;
    }
    
    .restaurant-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 8px 24px rgba(0,0,0,0.15);
    }
    
    .restaurant-image {
        width: 100%;
        height: 200px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 4rem;
    }
    
    .restaurant-content {
        padding: 1.5rem;
    }
    
    .restaurant-name {
        font-size: 1.3rem;
        font-weight: bold;
        color: #333;
        margin-bottom: 0.8rem;
    }
    
    .restaurant-meta {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
        margin: 0.5rem 0;
        font-size: 0.9rem;
        color: #666;
    }
    
    .restaurant-meta span {
        display: flex;
        align-items: center;
        gap: 0.3rem;
    }
    
    /* Filter section */
    .filter-section {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 2rem 0;
    }
    
    .filter-group {
        margin: 1.5rem 0;
    }
    
    .filter-label {
        font-weight: 600;
        color: #333;
        margin-bottom: 0.8rem;
        display: block;
    }
    
    .filter-buttons {
        display: flex;
        gap: 0.8rem;
        flex-wrap: wrap;
    }
    
    .filter-btn {
        padding: 0.6rem 1.2rem;
        border-radius: 25px;
        border: 2px solid #e0e0e0;
        background: white;
        color: #666;
        cursor: pointer;
        transition: all 0.3s;
        font-size: 0.95rem;
    }
    
    .filter-btn:hover {
        border-color: #FF6347;
        color: #FF6347;
    }
    
    .filter-btn.active {
        background: #FF6347;
        color: white;
        border-color: #FF6347;
    }
    
    /* Page header */
    .page-header {
        background: linear-gradient(135deg, #FF6347 0%, #FFB347 100%);
        padding: 3rem 2rem;
        text-align: center;
        margin: -1rem -2rem 3rem -2rem;
    }
    
    .page-header h1 {
        color: white;
        font-size: 2.5rem;
        margin: 0;
    }
    
    .page-header p {
        color: white;
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }
    
    /* Footer */
    .footer {
        background: #2c3e50;
        color: white;
        text-align: center;
        padding: 2rem;
        margin: 4rem -2rem -1rem -2rem;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_excel('Du_Lieu_Quan_An.xlsx', sheet_name='Danh_Sach_Quan')
        return df
    except:
        return None

# Navbar
def show_navbar():
    st.markdown("""
    <div class="navbar">
        <div class="navbar-brand">HÔM NAY ĂN GÌ?</div>
        <ul class="navbar-menu">
            <li><a href="#trang-chu">Trang chủ</a></li>
            <li><a href="#tim-quan">Tìm quán</a></li>
            <li><a href="#thong-ke">Thống kê</a></li>
            <li><a href="#ve-du-an">Về dự án</a></li>
            <li><a href="#nhom">Nhóm</a></li>
            <li><a href="#dong-gop">Đóng góp</a></li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Session state cho navigation
if 'page' not in st.session_state:
    st.session_state.page = 'Trang chủ'

# Navbar
show_navbar()

# Tạo menu navigation bằng buttons
col1, col2, col3, col4, col5, col6 = st.columns(6)
with col1:
    if st.button("🏠 Trang chủ", use_container_width=True):
        st.session_state.page = 'Trang chủ'
with col2:
    if st.button("🔍 Tìm quán", use_container_width=True):
        st.session_state.page = 'Tìm quán'
with col3:
    if st.button("📊 Thống kê", use_container_width=True):
        st.session_state.page = 'Thống kê'
with col4:
    if st.button("💡 Về dự án", use_container_width=True):
        st.session_state.page = 'Về dự án'
with col5:
    if st.button("👥 Nhóm", use_container_width=True):
        st.session_state.page = 'Nhóm'
with col6:
    if st.button("📩 Đóng góp", use_container_width=True):
        st.session_state.page = 'Đóng góp'

st.markdown("<br>", unsafe_allow_html=True)

# Load dữ liệu
df = load_data()

# TRANG CHỦ
if st.session_state.page == 'Trang chủ':
    # Hero section
    st.markdown("""
    <div class="hero">
        <h1>🍜 HÔM NAY ĂN GÌ?</h1>
        <p style="font-size: 1.3rem;">Web hỗ trợ sinh viên lựa chọn quán ăn quanh khu vực Chùa Láng</p>
        <p>"Hôm Nay Ăn Gì?" là nền tảng giúp sinh viên, đặc biệt là sinh viên Ngoại Thương,<br>
        nhanh chóng tìm được quán ăn phù hợp trong bán kính 1–2km quanh Chùa Láng<br>
        dựa trên giá cả, thời gian, khoảng cách và trải nghiệm thực tế từ sinh viên.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Tính năng nổi bật
    st.markdown("<h2 style='text-align: center; margin: 3rem 0 2rem 0;'>Tính năng nổi bật</h2>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    features = [
        {"icon": "🔍", "title": "Tìm kiếm thông minh", "desc": "Lọc quán theo giá, khoảng cách, loại món và thời gian ăn."},
        {"icon": "📍", "title": "Bản đồ vị trí", "desc": "Xem vị trí quán ăn và khoảng cách từ Chùa Láng."},
        {"icon": "⭐", "title": "Review thực tế", "desc": "Đánh giá trực tiếp từ sinh viên, không quảng cáo."},
        {"icon": "⏱", "title": "Gợi ý theo thời gian", "desc": "Gợi ý quán cho bữa sáng, trưa, tối, ăn vặt."}
    ]
    
    for col, feature in zip([col1, col2, col3, col4], features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{feature['icon']}</div>
                <h3>{feature['title']}</h3>
                <p>{feature['desc']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Giới thiệu nhanh
    st.markdown("<h2 style='text-align: center; margin: 4rem 0 2rem 0;'>Giới thiệu nhanh</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("""
        <div style='text-align: center;'>
            ✅ Hỗ trợ tìm quán ăn nhanh chóng<br><br>
            ✅ Dữ liệu do sinh viên tự thu thập và đánh giá
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='text-align: center;'>
            ✅ Phù hợp ngân sách sinh viên<br><br>
            ✅ Giao diện đơn giản, dễ sử dụng
        </div>
        """, unsafe_allow_html=True)

# TÌM QUÁN
elif st.session_state.page == 'Tìm quán':
    st.markdown("""
    <div class="page-header">
        <h1>🍜 Tìm quán ăn</h1>
        <p>Khám phá hơn 50+ quán ăn xung quanh Chùa Láng</p>
    </div>
    """, unsafe_allow_html=True)
    
    if df is not None:
        # Search box
        st.text_input("🔍 Tìm kiếm món ăn hoặc quán...", key="search", placeholder="VD: Phở, Cơm tấm...")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Filters
        st.markdown("### Bộ lọc")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("**📍 Khoảng cách**")
            distance = st.radio("", ["Tất cả", "<500m", "500m-1km", "1-2km"], label_visibility="collapsed", key="distance")
        
        with col2:
            st.markdown("**💰 Mức giá**")
            price = st.radio("", ["Tất cả", "<30k", "30-50k", ">50k"], label_visibility="collapsed", key="price")
        
        with col3:
            st.markdown("**🍜 Loại món**")
            food_types = set()
            for types in df['Loai_Mon']:
                for t in str(types).split(','):
                    food_types.add(t.strip())
            food_type = st.selectbox("", ["Tất cả"] + sorted(list(food_types)), label_visibility="collapsed")
        
        with col4:
            st.markdown("**⏰ Thời gian**")
            meal = st.radio("", ["Tất cả", "Sáng", "Trưa", "Tối", "Khuya"], label_visibility="collapsed", key="meal")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Filter data
        filtered_df = df.copy()
        
        if distance != "Tất cả":
            if distance == "<500m":
                filtered_df = filtered_df[filtered_df['Khoang_Cach_km'] < 0.5]
            elif distance == "500m-1km":
                filtered_df = filtered_df[(filtered_df['Khoang_Cach_km'] >= 0.5) & (filtered_df['Khoang_Cach_km'] < 1)]
            else:
                filtered_df = filtered_df[(filtered_df['Khoang_Cach_km'] >= 1) & (filtered_df['Khoang_Cach_km'] <= 2)]
        
        if price != "Tất cả":
            if price == "<30k":
                filtered_df = filtered_df[filtered_df['Gia_Trung_Binh'] < 30]
            elif price == "30-50k":
                filtered_df = filtered_df[(filtered_df['Gia_Trung_Binh'] >= 30) & (filtered_df['Gia_Trung_Binh'] <= 50)]
            else:
                filtered_df = filtered_df[filtered_df['Gia_Trung_Binh'] > 50]
        
        if food_type != "Tất cả":
            filtered_df = filtered_df[filtered_df['Loai_Mon'].str.contains(food_type, na=False)]
        
        if meal != "Tất cả":
            filtered_df = filtered_df[filtered_df['Bua_An'].str.contains(meal, na=False)]
        
        # Display results
        st.markdown(f"### 📋 Tìm thấy {len(filtered_df)} quán phù hợp")
        
        if len(filtered_df) == 0:
            st.warning("Không tìm thấy quán ăn phù hợp. Hãy thử điều chỉnh bộ lọc!")
        else:
            # Restaurant grid
            cols = st.columns(3)
            for idx, (_, row) in enumerate(filtered_df.iterrows()):
                with cols[idx % 3]:
                    # Emoji cho loại món
                    emoji_map = {
                        "Cơm": "🍚", "Phở": "🍜", "Bún": "🥘", "Mì": "🍝",
                        "Bánh mì": "🥖", "Trà sữa": "🧋", "Lẩu": "🍲",
                        "Nướng": "🍗", "Xôi": "🍚", "Chè": "🍨", "Gà": "🍗"
                    }
                    
                    food_types = str(row['Loai_Mon']).split(',')
                    emoji = emoji_map.get(food_types[0].strip(), "🍽️")
                    
                    st.markdown(f"""
                    <div class="restaurant-card">
                        <div class="restaurant-image">{emoji}</div>
                        <div class="restaurant-content">
                            <div class="restaurant-name">{row['Ten_Quan']}</div>
                            <div class="restaurant-meta">
                                <span>📍 {row['Khoang_Cach_km']}km</span>
                                <span>💵 {int(row['Gia_Tu'])}-{int(row['Gia_Den'])}k</span>
                                <span>⭐ {row['Danh_Gia_Sao']}</span>
                            </div>
                            <p style="color: #666; margin: 0.5rem 0; font-size: 0.9rem;">{row['Loai_Mon']}</p>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
    else:
        st.error("⚠️ Không tìm thấy file dữ liệu Excel!")

# THỐNG KÊ
elif st.session_state.page == 'Thống kê':
    st.markdown("""
    <div class="page-header">
        <h1>📊 Thống kê</h1>
        <p>Tổng quan dữ liệu quán ăn</p>
    </div>
    """, unsafe_allow_html=True)
    
    if df is not None:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🏪 Tổng số quán", len(df))
        with col2:
            st.metric("💵 Giá TB", f"{int(df['Gia_Trung_Binh'].mean())}k")
        with col3:
            st.metric("⭐ Đánh giá TB", f"{df['Danh_Gia_Sao'].mean():.1f}/5")
        with col4:
            st.metric("📍 KC TB", f"{df['Khoang_Cach_km'].mean():.1f}km")
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🍜 Phân bố loại món")
            food_counts = {}
            for foods in df['Loai_Mon']:
                for food in str(foods).split(','):
                    food = food.strip()
                    food_counts[food] = food_counts.get(food, 0) + 1
            
            import plotly.express as px
            fig = px.pie(values=list(food_counts.values()), names=list(food_counts.keys()))
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 💰 Phân bố giá")
            fig = px.histogram(df, x='Gia_Trung_Binh', nbins=10)
            fig.update_layout(xaxis_title="Giá (nghìn đồng)", yaxis_title="Số lượng")
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("⚠️ Không tìm thấy file dữ liệu!")

# VỀ DỰ ÁN
elif st.session_state.page == 'Về dự án':
    st.markdown("""
    <div class="page-header">
        <h1>💡 Về dự án</h1>
        <p>Hôm Nay Ăn Gì? - Dự án của sinh viên, vì sinh viên</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ## 📖 Giới thiệu dự án
    
    **"Hôm Nay Ăn Gì?"** được xây dựng nhằm hỗ trợ sinh viên lựa chọn quán ăn phù hợp quanh khu vực Chùa Láng. 
    Dự án xuất phát từ nhu cầu thực tế của sinh viên khi mới nhập học, gặp khó khăn trong việc tìm địa điểm 
    ăn uống phù hợp với ngân sách và thời gian.
    
    ## 🎯 Mục tiêu
    
    - Xây dựng web hỗ trợ sinh viên tìm quán trong bán kính 1–2km
    - Cho phép lọc theo giá, loại món, thời gian
    - Cung cấp thông tin ngắn gọn, tập trung trải nghiệm thật
    - Áp dụng kiến thức Python vào sản phẩm thực tế
    
    ## 👥 Đối tượng
    
    Sinh viên Ngoại Thương và sinh viên khu vực Chùa Láng.
    
    ## 🛠️ Công nghệ sử dụng
    
    - Python (Streamlit)
    - Excel để quản lý dữ liệu
    - Pandas để xử lý dữ liệu
    - Plotly để visualize
    """)

# NHÓM
elif st.session_state.page == 'Nhóm':
    st.markdown("""
    <div class="page-header">
        <h1>👥 Nhóm thực hiện</h1>
        <p>Những người đứng sau dự án Hôm Nay Ăn Gì?</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    team = [
        {"name": "Nguyễn Văn A", "role": "Data Collection", "desc": "Thu thập và xử lý dữ liệu quán ăn"},
        {"name": "Trần Thị B", "role": "Web Development", "desc": "Phát triển giao diện và tính năng"},
        {"name": "Lê Văn C", "role": "Content & Design", "desc": "Thiết kế UI/UX và nội dung"},
        {"name": "Phạm Thị D", "role": "Research & Analysis", "desc": "Nghiên cứu và phân tích dữ liệu"}
    ]
    
    cols = st.columns(4)
    for col, member in zip(cols, team):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">👤</div>
                <h3>{member['name']}</h3>
                <p style="color: #FF6347; font-weight: 600;">{member['role']}</p>
                <p style="font-size: 0.9rem; color: #666;">{member['desc']}</p>
            </div>
            """, unsafe_allow_html=True)

# ĐÓNG GÓP
elif st.session_state.page == 'Đóng góp':
    st.markdown("""
    <div class="page-header">
        <h1>📩 Đóng góp dữ liệu</h1>
        <p>Giúp chúng mình cải thiện dữ liệu quán ăn</p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("contribute_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("🏪 Tên quán *", placeholder="VD: Phở Bò Hà Nội")
            address = st.text_input("📍 Địa chỉ *", placeholder="VD: 123 Láng Hạ, Đống Đa")
            distance = st.number_input("🚶 Khoảng cách (km) *", 0.1, 5.0, 0.5, 0.1)
        
        with col2:
            price_from = st.number_input("💰 Giá từ (k) *", 5, 500, 20, 5)
            price_to = st.number_input("💰 Giá đến (k) *", 5, 500, 50, 5)
            rating = st.slider("⭐ Đánh giá *", 1.0, 5.0, 4.0, 0.5)
        
        food_types = st.multiselect(
            "🍜 Loại món *",
            ["Cơm", "Phở", "Bún", "Mì", "Bánh mì", "Trà sữa", "Đồ ăn vặt", "Lẩu", "Nướng", "Xôi", "Chè", "Gà"]
        )
        
        meals = st.multiselect("⏰ Bữa ăn *", ["Sáng", "Trưa", "Tối", "Khuya"])
        
        review = st.text_area("💬 Đánh giá ngắn *", placeholder="Chia sẻ trải nghiệm của bạn...")
        
        submitted = st.form_submit_button("📤 Gửi đánh giá", use_container_width=True)
        
        if submitted:
            if name and address and food_types and meals and review:
                st.success("✅ Cảm ơn bạn đã đóng góp! Dữ liệu sẽ được xem xét và cập nhật sớm.")
                st.balloons()
            else:
                st.error("⚠️ Vui lòng điền đầy đủ các thông tin bắt buộc (*)")

# Footer
st.markdown("""
<div class="footer">
    <p>© 2024 Hôm Nay Ăn Gì? - Dự án của sinh viên Ngoại Thương</p>
    <p>Được xây dựng với ❤️ và cộng đồng sinh viên</p>
</div>
""", unsafe_allow_html=True)
