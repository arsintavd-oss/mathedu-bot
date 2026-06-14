import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="MathEdu Bot - Asisten Matematika",
    page_icon="🧮",
    layout="centered",
)

st.title("🧮 MathEdu Bot")
st.caption("Chatbot AI untuk membantu belajar matematika dengan bahasa sederhana.")

# -------------------------
# Sidebar: konfigurasi kreatif
# -------------------------
st.sidebar.header("⚙️ Konfigurasi Chatbot")
kelas = st.sidebar.selectbox(
    "Jenjang pengguna",
    ["SD", "SMP", "SMA", "Mahasiswa", "Umum"],
    index=2,
)
gaya = st.sidebar.selectbox(
    "Gaya bahasa",
    ["Santai dan mudah dipahami", "Formal akademik", "Seperti guru privat yang sabar"],
)
detail = st.sidebar.selectbox(
    "Tingkat detail jawaban",
    ["Ringkas", "Sedang", "Sangat detail langkah demi langkah"],
    index=1,
)
mode = st.sidebar.selectbox(
    "Mode bantuan",
    ["Jelaskan konsep", "Bantu kerjakan soal", "Buat latihan soal", "Beri rekomendasi belajar"],
)

st.sidebar.divider()
st.sidebar.subheader("Parameter Model AI")
temperature = st.sidebar.slider(
    "Temperature (kreativitas jawaban)", 0.0, 1.0, 0.4, 0.1
)
top_p = st.sidebar.slider("Top-p", 0.1, 1.0, 0.9, 0.1)
max_tokens = st.sidebar.slider("Maksimal panjang jawaban", 256, 2048, 1024, 128)
use_memory = st.sidebar.checkbox("Aktifkan memory percakapan", value=True)
show_recommendation = st.sidebar.checkbox("Tambahkan rekomendasi latihan", value=True)

st.sidebar.divider()
if st.sidebar.button("🧹 Hapus riwayat chat"):
    st.session_state.messages = []
    st.rerun()

# -------------------------
# Ambil API key secara aman
# -------------------------
def get_api_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY")

api_key = get_api_key()

if not api_key:
    st.warning(
        "API key Gemini belum dipasang. Tambahkan GEMINI_API_KEY di Streamlit Secrets agar chatbot bisa menjawab."
    )
    st.info(
        "Untuk percobaan lokal, buat file .streamlit/secrets.toml lalu isi: GEMINI_API_KEY = \"API_KEY_ANDA\""
    )
    st.stop()

client = genai.Client(api_key=api_key)
model_name = "gemini-3.5-flash"

# -------------------------
# Riwayat chat
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Halo! Saya MathEdu Bot. Silakan tulis soal atau konsep matematika yang ingin dipelajari. 😊",
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------
# Prompt sistem
# -------------------------
def build_system_prompt():
    rekomendasi = (
        "Di akhir jawaban, berikan 1 rekomendasi latihan singkat yang mirip."
        if show_recommendation
        else "Tidak perlu menambahkan rekomendasi latihan."
    )

    return f"""
Kamu adalah MathEdu Bot, chatbot pendidikan matematika berbahasa Indonesia.
Target pengguna: {kelas}.
Gaya bahasa: {gaya}.
Tingkat detail: {detail}.
Mode bantuan: {mode}.

Aturan jawaban:
1. Gunakan bahasa Indonesia yang mudah dipahami.
2. Jangan langsung memberi jawaban akhir saja; jelaskan langkah berpikirnya secara sederhana.
3. Jika soal kurang jelas, tanyakan data yang belum lengkap.
4. Untuk soal hitungan, tulis rumus, substitusi angka, lalu kesimpulan.
5. Jika pengguna tampak bingung, gunakan analogi sederhana.
6. {rekomendasi}
7. Hindari jawaban yang terlalu panjang bila pengguna meminta ringkas.
"""

def build_conversation_text(user_text):
    if not use_memory:
        return f"Pertanyaan pengguna: {user_text}"

    last_messages = st.session_state.messages[-8:]
    history = "\n".join(
        [f"{m['role']}: {m['content']}" for m in last_messages]
    )
    return f"Riwayat percakapan sebelumnya:\n{history}\n\nPertanyaan terbaru pengguna: {user_text}"

# -------------------------
# Chat input
# -------------------------
user_input = st.chat_input("Tulis pertanyaan matematika di sini...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("MathEdu Bot sedang berpikir..."):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=build_conversation_text(user_input),
                    config=types.GenerateContentConfig(
                        system_instruction=build_system_prompt(),
                        temperature=temperature,
                        top_p=top_p,
                        max_output_tokens=max_tokens,
                    ),
                )
                answer = response.text
            except Exception as e:
                answer = (
                    "Maaf, terjadi kendala saat menghubungi model AI. "
                    "Coba periksa API key, koneksi internet, atau nama model.\n\n"
                    f"Detail error: `{e}`"
                )

        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

st.divider()
st.caption(
    "Project final: Education Bot berbasis LLM dengan Streamlit, konfigurasi parameter, memory, dan rekomendasi latihan."
)
