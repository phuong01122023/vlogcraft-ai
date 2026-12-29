from google import genai
from groq import Groq
import streamlit as st

st.set_page_config(page_title="VlogCraft AI", page_icon="🎬", layout="wide")

# -------------------- SIDEBAR --------------------
with st.sidebar:
  st.header("⚙️ Thiết Lập")

  groq_key = st.secrets.get("GROQ_API_KEY", "").strip()
  gemini_key = st.secrets.get("GEMINI_API_KEY", "").strip()

  if groq_key or gemini_key:
    st.success("🔒 Đã kết nối AI Miễn Phí (Groq & Gemini)")
  else:
    custom_key = st.text_input(
        "Nhập Gemini hoặc Groq API Key:", type="password"
    )
    if custom_key.startswith("gsk_"):
      groq_key = custom_key.strip()
    elif custom_key.startswith("AIza"):
      gemini_key = custom_key.strip()

  st.divider()
  st.subheader("💎 Nâng cấp tài khoản")
  st.info("Bản miễn phí siêu tốc: Không giới hạn ý tưởng. Nâng cấp VIP: 99.000đ/tháng.")

# -------------------- GIAO DIỆN CHÍNH --------------------
st.title("🎬 VlogCraft AI - Trợ Lý Kịch Bản Cho Nhà Sáng Tạo")
st.caption("Tạo ý tưởng, kịch bản chi tiết từng cảnh (Visual + Sound ASMR) và tiêu đề giật gân chỉ trong 3 giây.")

col1, col2 = st.columns(2)
with col1:
  topic = st.text_input(
      "🎯 Chủ đề video của bạn:",
      placeholder="Ví dụ: khám phá sài gòn, cắm trại trong rừng...",
  )
  platform = st.selectbox(
      "📱 Nền tảng phát hành:",
      [
          "YouTube Video dài (10-15p)",
          "TikTok / Reels / Shorts (60s)",
          "Facebook Watch (3-5p)",
      ],
  )

with col2:
  style = st.selectbox(
      "🎨 Phong cách video:",
      [
          "Hướng dẫn trải nghiệm chi tiết",
          "Cinematic Vlog điện ảnh & ASMR",
          "Kể chuyện hài hước, bắt trend",
          "Review chân thực, góc nhìn chuyên gia",
      ],
  )
  audience = st.text_input(
      "👥 Khán giả mục tiêu:",
      value="Người trẻ thích du lịch, thích thư giãn",
  )

if st.button("🪄 Tạo Kịch Bản Chi Tiết Ngay", use_container_width=True):
  if not topic.strip():
    st.warning("⚠️ Bạn vui lòng nhập chủ đề video trước nhé!")
    st.stop()

  if not groq_key and not gemini_key:
    st.error("⚠️ Chưa có API Key miễn phí. Vui lòng nhập Groq hoặc Gemini Key ở thanh bên trái!")
    st.stop()

  prompt = (
      f"Bạn là Đạo diễn & Biên kịch Video triệu view chuyên nghiệp.\n"
      f"Hãy viết kịch bản chi tiết cho video với thông tin sau:\n"
      f"- Chủ đề: {topic}\n"
      f"- Nền tảng: {platform}\n"
      f"- Phong cách: {style}\n"
      f"- Khán giả mục tiêu: {audience}\n\n"
      "YÊU CẦU ĐẦU RA GỒM 4 PHẦN RÕ RÀNG:\n"
      "1. 🔥 **5 Gợi ý Tiêu đề giật gân (Hook Title)** thu hút click.\n"
      "2. 🪝 **3 giây đầu tiên (Hook mở màn)** giữ chân người xem không lướt qua.\n"
      "3. 🎬 **Bảng phân cảnh chi tiết (Timeline | Hình ảnh Visual | Âm thanh & Sound ASMR | Lời thoại Voice-over)**.\n"
      "4. 💡 **Mẹo quay dựng & Hashtag đề xuất**."
  )

  with st.spinner("⚡ Đang viết kịch bản siêu tốc..."):
    script_result = ""

    # 1. Ưu tiên dùng Groq Llama-3.3-70B (Siêu tốc 2 giây, miễn phí 100%)
    if groq_key:
      try:
        g_client = Groq(api_key=groq_key)
        res = g_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )
        script_result = res.choices[0].message.content or ""
      except Exception:
        pass

    # 2. Dự phòng bằng Google Gemini (Miễn phí 100%)
    if not script_result and gemini_key:
      g_ai = genai.Client(api_key=gemini_key)
      for m_name in ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-3.6-flash"]:
        try:
          res = g_ai.models.generate_content(model=m_name, contents=prompt)
          if res.text:
            script_result = res.text
            break
        except Exception:
          continue

    if script_result:
      st.success("✅ Đã hoàn thành kịch bản!")
      st.markdown(script_result)
      st.download_button(
          "📥 Tải Kịch Bản Về Máy (.txt)",
          data=script_result.encode("utf-8"),
          file_name="kich_ban_vlogcraft.txt",
          mime="text/plain",
      )
    else:
      st.error("⚠️ Các máy chủ AI miễn phí đang bận tạm thời, vui lòng thử lại sau ít giây!")