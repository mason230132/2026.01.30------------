import streamlit as st
from gtts import gTTS
import io

# --- 設定網頁資訊 ---
st.set_page_config(
    page_title="Just for Linh: Only You",
    page_icon="🇨🇳",
    layout="centered"
)

# --- 輔助函式：文字轉語音 ---
def text_to_speech(text, lang='zh-tw'):
    try:
        tts = gTTS(text=str(text), lang=lang)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp
    except Exception as e:
        print(f"TTS error: {e}")
        return None

# --- CSS 美化 (讓介面看起來更高級) ---
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background-color: #FFD700; 
        color: black;
        font-weight: bold;
    }
    .big-font {
        font-size: 24px !important;
        font-weight: bold;
        color: #E63946;
    }
    .viet-font {
        font-size: 18px !important;
        color: #457B9D;
        font-style: italic;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 標題區 ---
st.title("🦁 專屬中文家教 Class — Just for Linh: Only You")
st.caption("Designed by Dr. Chiu | For a special Linh friend")
st.write("這是為妳特別設計的中文課程，我們從跟越南語最像的字開始！")

# --- 課程內容定義 ---
# Tab 1: 魔法單字 (漢越詞)
magic_words = [
    {"zh": "準備", "py": "Zhǔn bèi", "vn": "Chuẩn bị", "en": "Prepare"},
    {"zh": "注意", "py": "Zhù yì", "vn": "Chú ý", "en": "Attention"},
    {"zh": "意見", "py": "Yì jiàn", "vn": "Ý kiến", "en": "Opinion"},
    {"zh": "態度", "py": "Tài dù", "vn": "Thái độ", "en": "Attitude"},
    {"zh": "簡單", "py": "Jiǎn dān", "vn": "Giản đơn", "en": "Simple"},
    {"zh": "幸福", "py": "Xìng fú", "vn": "Hạnh phúc", "en": "Happiness"},
]

# Tab 2: 獅子座生存金句
survival_phrases = [
    {"zh": "請再說一次", "py": "Qǐng zài shuō yí cì", "vn": "Xin nói lại lần nữa", "note": "當妳沒聽清楚時"},
    {"zh": "我覺得這個很好", "py": "Wǒ jué de zhè ge hěn hǎo", "vn": "Tôi cảm thấy cái này rất tốt", "note": "表達妳的看法"},
    {"zh": "我要這個，不要香菜", "py": "Wǒ yào zhè ge, bú yào xiāng cài", "vn": "Tôi muốn cái này, không rau mùi", "note": "點餐必備！"},
    {"zh": "多少錢？", "py": "Duō shǎo qián?", "vn": "Bao nhiêu tiền?", "note": "買東西用"},
]

# --- 頁面佈局：分頁籤 ---
tab1, tab2, tab3 = st.tabs(["✨ 魔法單字", "👑 生存金句", "💰 數字特訓"])

with tab1:
    st.header("聽起來像越南語的字 (Từ Hán-Việt)")
    st.info("這些字妳其實已經會了！點擊播放聽聽看。")
    
    for word in magic_words:
        with st.container():
            col1, col2, col3 = st.columns([2, 2, 1])
            with col1:
                st.markdown(f"<div class='big-font'>{word['zh']}</div>", unsafe_allow_html=True)
                st.text(word['py'])
            with col2:
                st.markdown(f"<div class='viet-font'>{word['vn']}</div>", unsafe_allow_html=True)
                st.caption(word['en'])
            with col3:
                if st.button("🔊 播放", key=f"btn_{word['zh']}"):
                    sound = text_to_speech(word['zh'])
                    if sound:
                        audio_bytes = sound.getvalue()
                        st.audio(audio_bytes, format='audio/mp3')
                        st.download_button("⬇️ 下載 MP3", data=audio_bytes, file_name=f"{word['zh']}.mp3", mime="audio/mp3")
                    else:
                        st.error("語音產生失敗，請稍後重試。")
            st.divider()

with tab2:
    st.header("在台灣的生存口語")
    
    for phrase in survival_phrases:
        with st.expander(f"🗣️ {phrase['vn']} (點擊看中文)"):
            st.markdown(f"### {phrase['zh']}")
            st.text(f"拼音: {phrase['py']}")
            st.caption(f"💡 提示: {phrase['note']}")

            sound = text_to_speech(phrase['zh'])
            if sound:
                audio_bytes = sound.getvalue()
                st.audio(audio_bytes, format='audio/mp3')
                st.download_button("⬇️ 下載 MP3", data=audio_bytes, file_name=f"{phrase['zh']}.mp3", mime="audio/mp3")
            else:
                st.error("語音產生失敗，請稍後重試。")

with tab3:
    st.header("數字與錢 (Số đếm)")
    st.write("越南語的 'Vạn' 就是中文的 '萬' (10,000)！")
    
    number = st.number_input("輸入一個數字 (試試看 10000)", value=10000, step=100)
    
    # 簡單的數字轉中文邏輯 (僅示範用，可處理基本數字)
    def num_to_chinese(n):
        nums = ['零','一','二','三','四','五','六','七','八','九']
        units = ['','十','百','千']
        try:
            n = int(n)
        except:
            return str(n)
        if n == 0:
            return '零'

        def four_to_cn(s):
            s = s.zfill(4)
            res = ''
            zero = False
            for i, ch in enumerate(s):
                num = int(ch)
                u = units[4 - i - 1]
                if num == 0:
                    zero = True
                else:
                    if zero:
                        res += '零'
                        zero = False
                    if not (num == 1 and u == '十' and res == ''):
                        res += nums[num]
                    res += u
            return res.rstrip('零')

        s = str(n)
        if len(s) > 4:
            high = s[:-4]
            low = s[-4:]
            high_part = four_to_cn(high)
            low_part = four_to_cn(low)
            if low_part:
                return f"{high_part}萬{low_part}"
            else:
                return f"{high_part}萬"
        else:
            res = four_to_cn(s)
            res = res.replace('一十', '十')
            return res
    
    st.metric(label="妳輸入的數字", value=number)
    
    if st.button("🔊 聽聽看中文怎麼唸"):
        sound = text_to_speech(str(number)) # 直接唸數字字串
        if sound:
            audio_bytes = sound.getvalue()
            st.audio(audio_bytes, format='audio/mp3')
            st.download_button("⬇️ 下載 MP3", data=audio_bytes, file_name=f"number_{int(number)}.mp3", mime="audio/mp3")
        else:
            st.error("語音產生失敗，請稍後重試。")
        
    st.markdown("""
    * **0** = 零 (Líng) - 像名字 Linh
    * **1** = 一 (Yī) - Nhất
    * **2** = 二 (Èr) - Nhị
    * **3** = 三 (Sān) - Tam
    * **10,000** = **萬 (Wàn)** - Vạn
    """)

# --- 側邊欄 ---
with st.sidebar:
    st.write("### 👩‍🏫 學習進度")
    st.progress(10)
    st.write("加油！妳學得很快！")
    st.write("Keep going!")