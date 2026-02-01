import streamlit as st
from gtts import gTTS
import io
import random
from datetime import datetime

# --- 设置网页信息 ---
st.set_page_config(
    page_title="Just for Linh: Only You - Chinese Learning",
    page_icon="🦁",
    layout="centered"
)

# --- 辅助函数：文字转语音 ---
def text_to_speech(text, lang='zh-cn'):
    try:
        tts = gTTS(text=str(text), lang=lang)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp
    except Exception as e:
        print(f"TTS error: {e}")
        return None

# --- CSS 美化 ---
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
        font-size: 28px !important;
        font-weight: bold;
        color: #E63946;
    }
    .viet-font {
        font-size: 18px !important;
        color: #457B9D;
        font-weight: 500;
    }
    .en-font {
        font-size: 16px !important;
        color: #6C757D;
        font-style: italic;
    }
    .header-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 标题区 ---
st.markdown("""
    <div class='header-box'>
        <h1>🦁 专属中文课堂 - Just for Linh: Only You</h1>
        <p>Lớp học tiếng Trung dành riêng cho bạn | Your Personal Chinese Class</p>
        <p><em>Designed by Dr. Chiu | For a special Leo friend</em></p>
    </div>
    """, unsafe_allow_html=True)

st.write("### 欢迎来到你的中文学习之旅！")
st.write("**Chào mừng đến với hành trình học tiếng Trung của bạn!**")
st.write("*Welcome to your Chinese learning journey!*")

# --- 今日一句 ---
daily_sentences = [
    {"zh": "加油！你可以的！", "py": "jiā yóu! nǐ kě yǐ de!", "vn": "Cố lên! Bạn có thể làm được!", "en": "Keep going! You can do it!"},
    {"zh": "慢慢来，不着急", "py": "màn màn lái, bù zháo jí", "vn": "Từ từ thôi, đừng vội", "en": "Take your time, no rush"},
    {"zh": "今天天气真好", "py": "jīn tiān tiān qì zhēn hǎo", "vn": "Hôm nay thời tiết thật tốt", "en": "The weather is really nice today"},
    {"zh": "我想你了", "py": "wǒ xiǎng nǐ le", "vn": "Tôi nhớ bạn", "en": "I miss you"},
    {"zh": "祝你今天开心", "py": "zhù nǐ jīn tiān kāi xīn", "vn": "Chúc bạn hôm nay vui vẻ", "en": "Wish you a happy day"},
    {"zh": "辛苦了！", "py": "xīn kǔ le!", "vn": "Cực khổ rồi! (Vất vả quá!)", "en": "You've worked hard!"},
]

# 使用日期作為種子，每天固定顯示同一句
random.seed(datetime.now().strftime("%Y%m%d"))
today_sentence = random.choice(daily_sentences)

st.success(f"""
### 🌟 今日一句 | Câu trong ngày | Daily Phrase
**{today_sentence['zh']}**  
📖 {today_sentence['py']}  
🇻🇳 {today_sentence['vn']}  
🇬🇧 {today_sentence['en']}
""")

if st.button("🔊 播放今日一句", key="daily_sentence_play"):
    sound = text_to_speech(today_sentence['zh'])
    if sound:
        st.audio(sound.getvalue(), format='audio/mp3', autoplay=True)

st.write("---")

# --- 课程内容定义 ---
# Tab 1: 汉越词 (从越南语借来的中文词)
magic_words = [
    {"zh": "准备", "py": "zhǔn bèi", "vn": "chuẩn bị", "en": "to prepare"},
    {"zh": "注意", "py": "zhù yì", "vn": "chú ý", "en": "to pay attention"},
    {"zh": "意见", "py": "yì jiàn", "vn": "ý kiến", "en": "opinion"},
    {"zh": "态度", "py": "tài dù", "vn": "thái độ", "en": "attitude"},
    {"zh": "简单", "py": "jiǎn dān", "vn": "giản đơn", "en": "simple"},
    {"zh": "幸福", "py": "xìng fú", "vn": "hạnh phúc", "en": "happiness"},
    {"zh": "学生", "py": "xué shēng", "vn": "học sinh", "en": "student"},
    {"zh": "老师", "py": "lǎo shī", "vn": "lão sư (giáo viên)", "en": "teacher"},
    {"zh": "朋友", "py": "péng yǒu", "vn": "bằng hữu (bạn bè)", "en": "friend"},
    {"zh": "快乐", "py": "kuài lè", "vn": "khoái lạc (vui vẻ)", "en": "happy"},
]

# Tab 2: 生存金句
survival_phrases = [
    {
        "zh": "请再说一次", 
        "py": "qǐng zài shuō yí cì", 
        "vn": "Xin hãy nói lại một lần nữa", 
        "en": "Please say it again",
        "note_zh": "当你没听清楚时",
        "note_vn": "Khi bạn không nghe rõ",
        "note_en": "When you didn't hear clearly"
    },
    {
        "zh": "我觉得这个很好", 
        "py": "wǒ jué de zhè ge hěn hǎo", 
        "vn": "Tôi cảm thấy cái này rất tốt", 
        "en": "I think this is very good",
        "note_zh": "表达你的看法",
        "note_vn": "Để bày tỏ ý kiến của bạn",
        "note_en": "To express your opinion"
    },
    {
        "zh": "我要这个，不要香菜", 
        "py": "wǒ yào zhè ge, bú yào xiāng cài", 
        "vn": "Tôi muốn cái này, không lấy rau mùi", 
        "en": "I want this, no cilantro",
        "note_zh": "点餐必备！",
        "note_vn": "Cần thiết khi gọi món!",
        "note_en": "Essential for ordering food!"
    },
    {
        "zh": "多少钱？", 
        "py": "duō shǎo qián?", 
        "vn": "Bao nhiêu tiền?", 
        "en": "How much (money)?",
        "note_zh": "买东西用",
        "note_vn": "Dùng khi mua đồ",
        "note_en": "For shopping"
    },
    {
        "zh": "谢谢", 
        "py": "xiè xiè", 
        "vn": "Cảm ơn", 
        "en": "Thank you",
        "note_zh": "最重要的词！",
        "note_vn": "Từ quan trọng nhất!",
        "note_en": "The most important word!"
    },
    {
        "zh": "不好意思", 
        "py": "bù hǎo yì si", 
        "vn": "Xin lỗi / Làm phiền", 
        "en": "Excuse me / Sorry",
        "note_zh": "万能礼貌用语",
        "note_vn": "Cách nói lịch sự vạn năng",
        "note_en": "Universal polite expression"
    },
]

# Tab 3: 日常对话
daily_conversation = [
    {
        "zh": "你好！", 
        "py": "nǐ hǎo!", 
        "vn": "Xin chào!", 
        "en": "Hello!",
    },
    {
        "zh": "你好吗？", 
        "py": "nǐ hǎo ma?", 
        "vn": "Bạn khỏe không?", 
        "en": "How are you?",
    },
    {
        "zh": "我很好", 
        "py": "wǒ hěn hǎo", 
        "vn": "Tôi khỏe", 
        "en": "I'm fine",
    },
    {
        "zh": "再见", 
        "py": "zài jiàn", 
        "vn": "Tạm biệt", 
        "en": "Goodbye",
    },
    {
        "zh": "我是越南人", 
        "py": "wǒ shì yuè nán rén", 
        "vn": "Tôi là người Việt Nam", 
        "en": "I am Vietnamese",
    },
    {
        "zh": "我在学中文", 
        "py": "wǒ zài xué zhōng wén", 
        "vn": "Tôi đang học tiếng Trung", 
        "en": "I am learning Chinese",
    },
]

# Tab 4: 台湾美食
taiwan_food = [
    {
        "zh": "珍珠奶茶", 
        "py": "zhēn zhū nǎi chá", 
        "vn": "Trà sữa trân châu", 
        "en": "Bubble milk tea",
        "order": "我要一杯珍珠奶茶，半糖少冰",
        "order_py": "wǒ yào yì bēi zhēn zhū nǎi chá, bàn táng shǎo bīng",
        "order_vn": "Tôi muốn một cốc trà sữa trân châu, nửa đường ít đá",
        "order_en": "I want a bubble tea, half sugar less ice"
    },
    {
        "zh": "牛肉面", 
        "py": "niú ròu miàn", 
        "vn": "Mì bò", 
        "en": "Beef noodles",
        "order": "我要一碗牛肉面，不要辣",
        "order_py": "wǒ yào yì wǎn niú ròu miàn, bú yào là",
        "order_vn": "Tôi muốn một tô mì bò, không cay",
        "order_en": "I want a bowl of beef noodles, not spicy"
    },
    {
        "zh": "卤肉饭", 
        "py": "lǔ ròu fàn", 
        "vn": "Cơm thịt kho", 
        "en": "Braised pork rice",
        "order": "我要一碗卤肉饭，加蛋",
        "order_py": "wǒ yào yì wǎn lǔ ròu fàn, jiā dàn",
        "order_vn": "Tôi muốn một bát cơm thịt kho, thêm trứng",
        "order_en": "I want a bowl of braised pork rice, add egg"
    },
    {
        "zh": "小笼包", 
        "py": "xiǎo lóng bāo", 
        "vn": "Tiểu long bao", 
        "en": "Soup dumplings",
        "order": "我要一笼小笼包",
        "order_py": "wǒ yào yì lóng xiǎo lóng bāo",
        "order_vn": "Tôi muốn một lồng tiểu long bao",
        "order_en": "I want one steamer of soup dumplings"
    },
    {
        "zh": "臭豆腐", 
        "py": "chòu dòu fu", 
        "vn": "Đậu hũ thối", 
        "en": "Stinky tofu",
        "order": "我要一份臭豆腐，不要辣",
        "order_py": "wǒ yào yí fèn chòu dòu fu, bú yào là",
        "order_vn": "Tôi muốn một phần đậu hũ thối, không cay",
        "order_en": "I want a serving of stinky tofu, not spicy"
    },
    {
        "zh": "鸡排", 
        "py": "jī pái", 
        "vn": "Gà rán lớn", 
        "en": "Fried chicken steak",
        "order": "我要一份鸡排，要辣",
        "order_py": "wǒ yào yí fèn jī pái, yào là",
        "order_vn": "Tôi muốn một phần gà rán, có cay",
        "order_en": "I want a fried chicken steak, spicy"
    },
]

# Tab 5: 常用量词
measure_words = [
    {"zh": "一杯", "py": "yì bēi", "vn": "một cốc", "en": "one cup/glass", "example": "一杯咖啡 (a cup of coffee)"},
    {"zh": "一碗", "py": "yì wǎn", "vn": "một tô/bát", "en": "one bowl", "example": "一碗饭 (a bowl of rice)"},
    {"zh": "一个", "py": "yí ge", "vn": "một cái", "en": "one (general)", "example": "一个人 (one person)"},
    {"zh": "一份", "py": "yí fèn", "vn": "một phần", "en": "one serving", "example": "一份报纸 (a newspaper)"},
    {"zh": "一瓶", "py": "yì píng", "vn": "một chai", "en": "one bottle", "example": "一瓶水 (a bottle of water)"},
    {"zh": "一只", "py": "yì zhī", "vn": "một con", "en": "one (animals)", "example": "一只猫 (a cat)"},
    {"zh": "一本", "py": "yì běn", "vn": "một quyển", "en": "one (books)", "example": "一本书 (a book)"},
    {"zh": "一张", "py": "yì zhāng", "vn": "một tờ/cái", "en": "one (flat)", "example": "一张纸 (a piece of paper)"},
    {"zh": "一件", "py": "yí jiàn", "vn": "một cái/chiếc", "en": "one (clothing)", "example": "一件衣服 (a piece of clothing)"},
    {"zh": "一条", "py": "yì tiáo", "vn": "một con/chiếc", "en": "one (long)", "example": "一条路 (a road)"},
]

# Tab 6: 交通与方向
transport_direction = [
    {
        "zh": "捷运站在哪里？", 
        "py": "jié yùn zhàn zài nǎ lǐ?", 
        "vn": "Ga tàu điện ngầm ở đâu?", 
        "en": "Where is the MRT station?",
        "category": "问路"
    },
    {
        "zh": "请问去台北车站怎么走？", 
        "py": "qǐng wèn qù tái běi chē zhàn zěn me zǒu?", 
        "vn": "Xin hỏi đi đến ga Đài Bắc thế nào?", 
        "en": "Excuse me, how do I get to Taipei Main Station?",
        "category": "问路"
    },
    {
        "zh": "这班车去哪里？", 
        "py": "zhè bān chē qù nǎ lǐ?", 
        "vn": "Chuyến xe này đi đâu?", 
        "en": "Where does this bus/train go?",
        "category": "交通"
    },
    {
        "zh": "我要去101大楼", 
        "py": "wǒ yào qù yāo líng yāo dà lóu", 
        "vn": "Tôi muốn đi đến tòa nhà 101", 
        "en": "I want to go to Taipei 101",
        "category": "交通"
    },
    {
        "zh": "请帮我叫出租车", 
        "py": "qǐng bāng wǒ jiào chū zū chē", 
        "vn": "Xin hãy gọi taxi giúp tôi", 
        "en": "Please call a taxi for me",
        "category": "交通"
    },
    {
        "zh": "往左转", 
        "py": "wǎng zuǒ zhuǎn", 
        "vn": "Rẽ trái", 
        "en": "Turn left",
        "category": "方向"
    },
    {
        "zh": "往右转", 
        "py": "wǎng yòu zhuǎn", 
        "vn": "Rẽ phải", 
        "en": "Turn right",
        "category": "方向"
    },
    {
        "zh": "直走", 
        "py": "zhí zǒu", 
        "vn": "Đi thẳng", 
        "en": "Go straight",
        "category": "方向"
    },
]

# --- 页面布局：分标签 ---
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "✨ 汉越词 | Từ Hán-Việt", 
    "👑 生存金句 | Câu Sinh Tồn", 
    "💬 日常对话 | Hội Thoại", 
    "🍜 台湾美食 | Ẩm Thực",
    "📏 量词 | Lượng Từ",
    "🚇 交通方向 | Giao Thông",
    "💰 数字 | Số Đếm"
])

with tab1:
    st.header("汉越词 - 你已经会的中文词！")
    st.subheader("Từ Hán-Việt - Những từ tiếng Trung bạn đã biết!")
    st.caption("*Sino-Vietnamese Words - Chinese words you already know!*")
    st.info("💡 这些词在越南语和中文中发音很相似！点击播放听听看。\n\n**Những từ này phát âm rất giống nhau trong tiếng Việt và tiếng Trung! Nhấn để nghe.**")
    
    for word in magic_words:
        with st.container():
            col1, col2, col3 = st.columns([2, 2, 1])
            with col1:
                st.markdown(f"<div class='big-font'>{word['zh']}</div>", unsafe_allow_html=True)
                st.text(f"拼音: {word['py']}")
            with col2:
                st.markdown(f"<div class='viet-font'>🇻🇳 {word['vn']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='en-font'>🇬🇧 {word['en']}</div>", unsafe_allow_html=True)
            with col3:
                if st.button("🔊", key=f"btn_{word['zh']}"):
                    sound = text_to_speech(word['zh'])
                    if sound:
                        audio_bytes = sound.getvalue()
                        st.audio(audio_bytes, format='audio/mp3', autoplay=True)
                    else:
                        st.error("语音生成失败 / Tạo giọng nói thất bại")
            st.divider()

with tab2:
    st.header("在台湾的生存口语")
    st.subheader("Những câu sinh tồn ở Đài Loan")
    st.caption("*Survival Phrases in Taiwan*")
    
    for phrase in survival_phrases:
        with st.expander(f"🗣️ {phrase['vn']}"):
            st.markdown(f"### {phrase['zh']}")
            st.text(f"拼音 (Pinyin): {phrase['py']}")
            st.markdown(f"**🇻🇳 Tiếng Việt:** {phrase['vn']}")
            st.markdown(f"**🇬🇧 English:** {phrase['en']}")
            st.caption(f"💡 {phrase['note_zh']} | {phrase['note_vn']} | {phrase['note_en']}")

            sound = text_to_speech(phrase['zh'])
            if sound:
                audio_bytes = sound.getvalue()
                st.audio(audio_bytes, format='audio/mp3', autoplay=True)
            else:
                st.error("语音生成失败 / Tạo giọng nói thất bại")
            st.divider()

with tab3:
    st.header("日常对话 - 每天都会用到！")
    st.subheader("Hội thoại hàng ngày - Dùng mỗi ngày!")
    st.caption("*Daily Conversation - Use every day!*")
    
    for conv in daily_conversation:
        with st.container():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"### {conv['zh']}")
                st.text(f"拼音: {conv['py']}")
                st.markdown(f"**🇻🇳** {conv['vn']}")
                st.markdown(f"**🇬🇧** {conv['en']}")
            with col2:
                if st.button("🔊", key=f"conv_{conv['zh']}"):
                    sound = text_to_speech(conv['zh'])
                    if sound:
                        audio_bytes = sound.getvalue()
                        st.audio(audio_bytes, format='audio/mp3', autoplay=True)
                    else:
                        st.error("生成失败")
            st.divider()

with tab4:
    st.header("🍜 台湾美食 - 必吃清单！")
    st.subheader("Ẩm thực Đài Loan - Danh sách phải ăn!")
    st.caption("*Taiwan Food - Must-Try List!*")
    st.info("💡 学会这些，走遍台湾不用怕！| Học những món này, đi khắp Đài Loan không sợ đói!")
    
    for food in taiwan_food:
        with st.expander(f"🍽️ {food['zh']} - {food['vn']}"):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"### {food['zh']}")
                st.text(f"拼音: {food['py']}")
                st.markdown(f"**🇻🇳** {food['vn']}")
                st.markdown(f"**🇬🇧** {food['en']}")
                
                st.markdown("---")
                st.markdown("**📝 如何点餐 | Cách gọi món | How to order:**")
                st.markdown(f"**{food['order']}**")
                st.text(f"拼音: {food['order_py']}")
                st.markdown(f"🇻🇳 {food['order_vn']}")
                st.markdown(f"🇬🇧 {food['order_en']}")
                
            with col2:
                if st.button("🔊 食物", key=f"food_{food['zh']}"):
                    sound = text_to_speech(food['zh'])
                    if sound:
                        st.audio(sound.getvalue(), format='audio/mp3', autoplay=True)
                
                if st.button("🔊 点餐", key=f"order_{food['zh']}"):
                    sound = text_to_speech(food['order'])
                    if sound:
                        st.audio(sound.getvalue(), format='audio/mp3', autoplay=True)

with tab5:
    st.header("📏 常用量词 - 外国人最难的部分！")
    st.subheader("Lượng từ thông dụng - Phần khó nhất với người nước ngoài!")
    st.caption("*Common Measure Words - The Hardest Part for Foreigners!*")
    st.info("💡 中文的量词就像越南语的 'cái', 'con', 'chiếc'，但更复杂！")
    
    for mw in measure_words:
        with st.container():
            col1, col2, col3 = st.columns([2, 2, 1])
            with col1:
                st.markdown(f"<div class='big-font'>{mw['zh']}</div>", unsafe_allow_html=True)
                st.text(f"拼音: {mw['py']}")
            with col2:
                st.markdown(f"**🇻🇳** {mw['vn']}")
                st.markdown(f"**🇬🇧** {mw['en']}")
                st.caption(f"📌 例子: {mw['example']}")
            with col3:
                if st.button("🔊", key=f"mw_{mw['zh']}"):
                    sound = text_to_speech(mw['zh'])
                    if sound:
                        st.audio(sound.getvalue(), format='audio/mp3', autoplay=True)
            st.divider()
    
    st.success("""
    **记忆技巧 | Mẹo ghi nhớ | Memory Tips:**
    - 🥤 液体用「杯」「瓶」 → chất lỏng dùng "bēi" "píng"
    - 🍚 食物用「碗」「份」 → đồ ăn dùng "wǎn" "fèn"  
    - 📄 扁平的用「张」 → phẳng dùng "zhāng"
    - 👔 衣服用「件」 → quần áo dùng "jiàn"
    """)

with tab6:
    st.header("🚇 交通与方向 - 不迷路！")
    st.subheader("Giao thông và Chỉ đường - Không bị lạc!")
    st.caption("*Transport & Direction - Never Get Lost!*")
    
    # 按類別分組
    categories = {"问路": "🗺️ 问路 | Hỏi đường | Asking Directions", 
                  "交通": "🚌 交通工具 | Phương tiện | Transport",
                  "方向": "➡️ 方向 | Hướng | Directions"}
    
    for cat_key, cat_name in categories.items():
        st.subheader(cat_name)
        for item in transport_direction:
            if item['category'] == cat_key:
                with st.container():
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"### {item['zh']}")
                        st.text(f"拼音: {item['py']}")
                        st.markdown(f"**🇻🇳** {item['vn']}")
                        st.markdown(f"**🇬🇧** {item['en']}")
                    with col2:
                        if st.button("🔊", key=f"trans_{item['zh']}"):
                            sound = text_to_speech(item['zh'])
                            if sound:
                                st.audio(sound.getvalue(), format='audio/mp3', autoplay=True)
                    st.divider()

with tab7:
    st.header("数字与钱 (Số đếm và Tiền | Numbers & Money)")
    
    # 基础数字表
    st.subheader("📊 基础数字 (Số cơ bản | Basic Numbers)")
    
    basic_numbers = [
        {"num": "0", "zh": "零", "py": "líng", "vn": "không", "note": "发音像 Linh 的名字！"},
        {"num": "1", "zh": "一", "py": "yī", "vn": "một (nhất)", "note": ""},
        {"num": "2", "zh": "二/两", "py": "èr/liǎng", "vn": "hai (nhị)", "note": "两 用于计数"},
        {"num": "3", "zh": "三", "py": "sān", "vn": "ba (tam)", "note": ""},
        {"num": "4", "zh": "四", "py": "sì", "vn": "bốn (tứ)", "note": ""},
        {"num": "5", "zh": "五", "py": "wǔ", "vn": "năm (ngũ)", "note": ""},
        {"num": "6", "zh": "六", "py": "liù", "vn": "sáu (lục)", "note": ""},
        {"num": "7", "zh": "七", "py": "qī", "vn": "bảy (thất)", "note": ""},
        {"num": "8", "zh": "八", "py": "bā", "vn": "tám (bát)", "note": ""},
        {"num": "9", "zh": "九", "py": "jiǔ", "vn": "chín (cửu)", "note": ""},
        {"num": "10", "zh": "十", "py": "shí", "vn": "mười (thập)", "note": ""},
        {"num": "100", "zh": "百", "py": "bǎi", "vn": "trăm (bách)", "note": ""},
        {"num": "1,000", "zh": "千", "py": "qiān", "vn": "nghìn (thiên)", "note": ""},
        {"num": "10,000", "zh": "万", "py": "wàn", "vn": "vạn (万 = 10 nghìn)", "note": "重要！"},
    ]
    
    for item in basic_numbers:
        col1, col2, col3, col4 = st.columns([1, 2, 3, 1])
        with col1:
            st.markdown(f"**{item['num']}**")
        with col2:
            st.markdown(f"**{item['zh']}** ({item['py']})")
        with col3:
            st.markdown(f"🇻🇳 {item['vn']}")
            if item['note']:
                st.caption(f"💡 {item['note']}")
        with col4:
            if st.button("🔊", key=f"num_{item['num']}"):
                sound = text_to_speech(item['zh'])
                if sound:
                    st.audio(sound.getvalue(), format='audio/mp3', autoplay=True)
    
    st.divider()
    
    # 练习数字发音
    st.subheader("🎯 练习发音 (Luyện phát âm | Practice Pronunciation)")
    number = st.number_input(
        "输入一个数字试试 (Nhập số để thử | Enter a number to try)", 
        value=10000, 
        step=100,
        min_value=0,
        max_value=99999999
    )
    
    if st.button("🔊 听听中文怎么念 (Nghe cách đọc tiếng Trung | Listen to Chinese pronunciation)"):
        sound = text_to_speech(str(number))
        if sound:
            audio_bytes = sound.getvalue()
            st.audio(audio_bytes, format='audio/mp3', autoplay=True)
            st.success(f"✅ 正在播放: {number}")
        else:
            st.error("语音生成失败 / Tạo giọng nói thất bại / Generation failed")
    
    st.info("""
    **重要提示 | Lưu ý quan trọng | Important Note:**
    - 中文用 **万 (wàn)** 表示 10,000
    - Tiếng Trung dùng **万 (wàn)** để chỉ 10,000
    - Chinese uses **万 (wàn)** for 10,000
    
    例如 (Ví dụ | Example):
    - 50,000 = 五万 (wǔ wàn) = 5万 = năm vạn
    - 100,000 = 十万 (shí wàn) = 10万 = mười vạn
    """)

# --- 侧边栏 ---
with st.sidebar:
    st.write("### 👩‍🏫 学习进度 | Tiến độ học tập")
    st.write("*Learning Progress*")
    
    # 初始化 session state
    if 'learned_count' not in st.session_state:
        st.session_state.learned_count = 0
    
    # 總詞彙數
    total_items = (len(magic_words) + len(survival_phrases) + len(daily_conversation) + 
                   len(taiwan_food) + len(measure_words) + len(transport_direction))
    
    progress_value = int((st.session_state.learned_count / total_items) * 100)
    st.progress(progress_value)
    st.write(f"**{st.session_state.learned_count} / {total_items}** 已學習")
    st.write(f"**{progress_value}%** 完成")
    
    st.divider()
    
    st.write("### 📚 学习建议 | Gợi ý học tập")
    st.write("*Study Tips*")
    st.markdown("""
    1. 每天学5-10个新词
    2. 重复听发音
    3. 大声跟读
    4. 实际使用最重要！
    
    **Mỗi ngày học 5-10 từ mới**
    **Lặp lại nghe phát âm**
    **Đọc to theo**
    **Thực hành là quan trọng nhất!**
    """)
    
    st.divider()
    
    st.write("### 💪 加油！| Cố lên!")
    st.write("*Keep going!*")
    st.write("你学得很快！")
    st.write("Bạn học rất nhanh!")
    st.write("You're learning fast!")
    
    st.divider()
    
    st.write("### 🎯 学习目标 | Mục tiêu")
    goals = st.radio(
        "选择你的目标 | Chọn mục tiêu của bạn:",
        ["🗣️ 日常对话", "🍜 点餐", "🚇 出行", "💼 工作"],
        index=0
    )
    
    if goals == "🗣️ 日常对话":
        st.caption("专注：Tab 1, 2, 3")
    elif goals == "🍜 点餐":
        st.caption("专注：Tab 4, 5")
    elif goals == "🚇 出行":
        st.caption("专注：Tab 6, 7")
    else:
        st.caption("专注：Tab 1, 2")
    
    st.divider()
    
    st.caption("Made with ❤️ by Dr. Chiu")
    st.caption("為特別的 Linh 設計")
