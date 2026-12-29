import os
import streamlit as st
from openai import OpenAI

# ----------------- CẤU HÌNH GIAO DIỆN STREAMLIT -----------------
st.set_page_config(
    page_title="VlogCraft AI - Kịch Bản Video Đỉnh Cao",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 VlogCraft AI - Trợ Lý Kịch Bản Cho Nhà Sáng Tạo")
st.caption("Tạo ý tưởng, kịch bản chi tiết từng cảnh (Visual + Sound ASMR) và tiêu đề giật gân chỉ trong 10 giây.")

# ----------------- SIDEBAR CẤU HÌNH -----------------
with st.sidebar:
    st.header("⚙️ Thiết Lập")
    # Cho phép người dùng nhập API key hoặc dùng key mặc định từ biến môi trường
    api_key_input = st.text_input(
        "Nhập OpenAI API Key:",
        type="password",
        value=os.getenv("OPENAI_API_KEY", "")
    )

    st.divider()
    st.markdown("### 💎 Nâng cấp tài khoản")
    st.info("Bản dùng thử: 3 lượt/ngày.\nNâng cấp VIP: 99.000đ/tháng.")

# ----------------- FORM NHẬP LIỆU CỦA CREATOR -----------------
col1, col2 = st.columns([1, 1])

with col1:
    topic = st.text_input("🎯 Chủ đề video của bạn:", placeholder="Ví dụ: Dạo quanh chợ đêm ẩm thực Hà Nội...")
    platform = st.selectbox("📱 Nền tảng phát hành:", ["YouTube Video dài (10-15p)", "YouTube Shorts / TikTok (dưới 60s)", "Facebook Reels"])

with col2:
    style = st.selectbox(
        "🎨 Phong cách video:", 
        [
            "ASMR / Tạp âm thực tế (Không lời thoại)", 
            "POV Điện ảnh (Cinematic POV + Chữ trên màn hình)", 
            "Kể chuyện hài hước / Giật gân", 
            "Hướng dẫn trải nghiệm chi tiết"
        ]
    )
    target_audience = st.text_input("👥 Khán giả mục tiêu:", value="Người trẻ thích du lịch, thích thư giãn")

generate_btn = st.button("🚀 Tạo Kịch Bản Chi Tiết Ngay", use_container_width=True)

# ----------------- XỬ LÝ GENERATE KỊCH BẢN -----------------
if generate_btn:
    if not api_key_input:
        st.error("⚠️ Vui lòng nhập OpenAI API Key ở thanh bên trái để khởi chạy.")
    elif not topic.strip():
        st.warning("⚠️ Vui lòng nhập chủ đề video!")
    else:
        client = OpenAI(api_key=api_key_input)

        system_prompt = (
            "Bạn là một Đạo diễn & Chuyên gia Tối ưu Video triệu view trên YouTube/TikTok. "
            "Nhiệm vụ của bạn là viết kịch bản chi tiết, giữ chân người xem từ 3 giây đầu tiên đến cuối cùng."
        )

        user_prompt = f"""
Hãy lên kế hoạch sản xuất video hoàn chỉnh cho chủ đề sau:
- Chủ đề: {topic}
- Nền tảng: {platform}
- Phong cách: {style}
- Khán giả mục tiêu: {target_audience}

Yêu cầu xuất ra cấu trúc rõ ràng:
1. TOP 5 TIÊU ĐỀ HẤP DẪN & Ý TƯỞNG THUMBNAIL (Tập trung CTR cao).
2. KỊCH BẢN CHI TIẾT TỪNG PHÂN CẢNH (Bảng gồm: Thời lượng | Hình ảnh (Visual/Góc quay) | Âm thanh/ASMR (Sound Cues) | Chữ hiển thị trên màn hình (On-screen text)).
3. CHIẾN LƯỢC GIỮ CHÂN KHÁN GIẢ (Hook 3 giây đầu, cao trào ở đâu để không bị chán).
4. HASHTAG VÀ MÔ TẢ CHUẨN SEO.
"""

        with st.spinner("🤖 AI đang tư duy và dựng storyboard cho bạn..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",  # Chi phí siêu rẻ, tốc độ phản hồi nhanh
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7
                )

                result = response.choices[0].message.content
                st.success("✅ Đã hoàn thành kịch bản!")
                st.markdown(result)

                # Nút tải về kịch bản dạng Text
                st.download_button(
                    label="📥 Tải kịch bản về máy (.txt)",
                    data=result,
                    file_name=f"kich_ban_{topic[:20]}.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Đã xảy ra lỗi: {str(e)}")