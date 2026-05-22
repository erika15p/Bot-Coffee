import streamlit as st
from coffee_fsm import CoffeeFSM

st.set_page_config(page_title="Bot-Coffee", page_icon="☕", layout="wide")

# PERBAIKAN TAMPILAN: CSS dengan background putih dan desain modern
st.markdown("""
<style>
    /* Global styling dengan background putih bersih */
    .stApp {
        background-color: #ffffff;
    }
    
    /* Typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Header styling */
    h1 {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800 !important;
        font-size: 3rem !important;
    }
    
    /* Card styling untuk chat - TANPA ANIMASI & TANPA HOVER EFFECT */
    .stChatMessage {
        background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
        border-radius: 20px;
        padding: 15px;
        margin-bottom: 12px;
        border: 1px solid #e9ecef;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        transition: none;
    }
    
    .stChatMessage:hover {
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        border-color: #e9ecef;
    }
    
    /* Sidebar/Info panel styling */
    .css-1lcbmhc, [data-testid="column"] {
        background: #f8f9fa;
        border-radius: 24px;
        padding: 20px;
        border: 1px solid #e9ecef;
    }
    
    /* Button styling modern */
    .stButton button {
        background: linear-gradient(90deg, #1a1a2e 0%, #16213e 100%);
        color: white;
        border: none;
        border-radius: 40px;
        padding: 12px 28px;
        font-weight: 600;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        width: 100%;
        cursor: pointer;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
        background: linear-gradient(90deg, #16213e 0%, #1a1a2e 100%);
    }
    
    /* Tab styling premium */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: #f8f9fa;
        padding: 8px;
        border-radius: 60px;
        margin-bottom: 20px;
        border: 1px solid #e9ecef;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 50px;
        padding: 10px 28px;
        font-weight: 600;
        color: #6c757d;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        color: white !important;
        box-shadow: 0 4px 12px rgba(26,26,46,0.2);
    }
    
    /* Card menu styling ukuran NORMAL */
    .menu-card {
        background: white;
        border-radius: 16px;
        padding: 16px;
        margin: 12px 0;
        border: 1px solid #e9ecef;
        transition: all 0.3s ease;
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    
    .menu-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #d4af37, #f5d76e);
        transform: scaleX(0);
        transition: transform 0.3s ease;
    }
    
    .menu-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        border-color: #d4af37;
    }
    
    .menu-card:hover::before {
        transform: scaleX(1);
    }
    
    /* Cart item styling */
    .cart-item {
        background: white;
        border-radius: 16px;
        padding: 14px;
        margin: 10px 0;
        border-left: 4px solid #d4af37;
        transition: all 0.3s ease;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    
    .cart-item:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    }
    
    /* Empty cart styling */
    .empty-cart {
        text-align: center;
        padding: 50px 20px;
        background: #f8f9fa;
        border-radius: 24px;
        color: #6c757d;
    }
    
    /* Total card dengan teks putih */
    .total-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 20px;
        border-radius: 16px;
        text-align: center;
        margin: 20px 0;
        box-shadow: 0 10px 30px rgba(26,26,46,0.2);
    }
    
    .total-card div:first-child {
        color: white !important;
        opacity: 0.9;
        font-size: 14px;
    }
    
    .total-card div:last-child {
        color: white !important;
        font-size: 28px;
        font-weight: bold;
    }
    
    /* Divider styling */
    hr {
        margin: 24px 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #d4af37, #f5d76e, transparent);
    }
    
    /* Input chat styling */
    .stChatInput input {
        border-radius: 50px;
        border: 2px solid #e9ecef;
        padding: 14px 20px;
        font-size: 15px;
        transition: all 0.3s ease;
        background: white;
    }
    
    .stChatInput input:focus {
        border-color: #d4af37;
        box-shadow: 0 0 0 3px rgba(212,175,55,0.1);
        outline: none;
    }
    
    /* Badge styling */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        background: linear-gradient(135deg, #d4af37, #f5d76e);
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        color: #1a1a2e;
    }
    
    /* Status bot styling */
    .status-card {
        background: #f8f9fa;
        padding: 16px;
        border-radius: 16px;
        text-align: center;
        border: 1px solid #e9ecef;
    }
    
    /* Scrollbar styling */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #d4af37, #f5d76e);
        border-radius: 10px;
    }
    
    /* TOMBOL PANAH KE BAWAH - Floating Action Button */
    .fab-scroll {
        position: fixed;
        bottom: 120px;
        right: 30px;
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        color: white;
        border: none;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
        z-index: 1000;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        opacity: 0;
        visibility: hidden;
        transition: all 0.3s ease;
    }
    
    .fab-scroll.show {
        opacity: 1;
        visibility: visible;
    }
    
    .fab-scroll:hover {
        transform: scale(1.1);
        background: linear-gradient(135deg, #d4af37, #f5d76e);
        color: #1a1a2e;
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
</style>
""", unsafe_allow_html=True)

# Periksa & Inisialisasi State Bot
if 'bot' not in st.session_state:
    st.session_state.bot = CoffeeFSM()
    st.session_state.bot.step()
    st.session_state.history = [{"role": "assistant", "content": st.session_state.bot.get_response()}]

# Header dengan logo dan tagline
col_logo, col_title = st.columns([1, 4])
with col_logo:
    st.markdown("<div style='font-size: 48px; text-align: center;'>☕</div>", unsafe_allow_html=True)
with col_title:
    st.markdown("<h1 style='margin-bottom: 0;'>Bot-Coffee</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #6c757d; margin-top: -10px;'>✨ Kopi dengan sentuhan logika dan cinta ✨</p>", unsafe_allow_html=True)

st.markdown("---")

# --- LAYOUT UTAMA DENGAN TAB ---
tab1, tab2 = st.tabs(["💬 Chat Pemesanan", "📜 Daftar Menu"])

# === TAB 1: CHATBOT ===
with tab1:
    col_chat, col_info = st.columns([2, 1])

    # Kolom Info / Keranjang Belanja (Kanan)
    with col_info:
        st.markdown("### 🛒 Keranjang Belanjaku")
        
        if st.session_state.bot.cart:
            total = 0
            for i, item in enumerate(st.session_state.bot.cart):
                subtotal = item['price'] * item['qty']
                total += subtotal
                st.markdown(f"""
                <div class='cart-item'>
                    <div style='display: flex; justify-content: space-between; align-items: center;'>
                        <div>
                            <span style='font-size: 20px;'>{item['emoji']}</span>
                            <strong style='margin-left: 8px; font-size: 14px;'>{item['item'].capitalize()}</strong>
                        </div>
                        <span class='badge'>{item['qty']}x</span>
                    </div>
                    <div style='margin-top: 8px; color: #6c757d; font-size: 13px;'>
                        Rp {item['price']:,} × {item['qty']} = <strong style='color: #1a1a2e;'>Rp {subtotal:,}</strong>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class='total-card'>
                <div>Total Tagihan</div>
                <div>Rp {total:,}</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🗑️ Kosongkan Keranjang"):
                st.session_state.bot.cart = []
                st.rerun()
        else:
            st.markdown("""
            <div class='empty-cart'>
                <div style='font-size: 48px; margin-bottom: 16px;'>🛒✨</div>
                <div><strong>Keranjang masih kosong</strong></div>
                <div style='margin-top: 8px; font-size: 14px;'>Ayo pesan kopi favoritmu!</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        
        st.markdown(f"""
        <div class='status-card'>
            <div style='margin-bottom: 8px;'>⚡ Status Sistem</div>
            <div><span class='badge'>{st.session_state.bot.state.name}</span></div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Reset Sistem"):
            st.session_state.clear()
            st.rerun()

    # Kolom Chat (Kiri)
    with col_chat:
        # Container chat dengan height
        chat_container = st.container(height=500)
        
        with chat_container:
            # Tampilkan semua pesan dengan ID unik untuk setiap pesan
            for idx, msg in enumerate(st.session_state.history):
                with st.chat_message(msg["role"]):
                    if msg["role"] == "assistant":
                        st.markdown(f"🤖 **Bot-Coffee**  \n{msg['content']}")
                    else:
                        st.markdown(f"👤 **Anda**  \n{msg['content']}")
        
        # Input user
        if prompt := st.chat_input("✨ Pesan kopi... (Contoh: Pesan 2 kopi dan 1 teh)", key="chat_input"):
            st.session_state.history.append({"role": "user", "content": prompt})
            st.session_state.bot.step(prompt)
            bot_reply = st.session_state.bot.get_response()
            st.session_state.history.append({"role": "assistant", "content": bot_reply})
            st.rerun()
        
        # TOMBOL PANAH KE BAWAH (Floating Action Button)
        st.markdown("""
        <button id="scrollDownBtn" class="fab-scroll" onclick="scrollToBottom()">
            ↓
        </button>
        
        <script>
            function scrollToBottom() {
                // Scroll ke pesan terakhir
                const chatMessages = document.querySelectorAll('.stChatMessage');
                if (chatMessages.length > 0) {
                    const lastMessage = chatMessages[chatMessages.length - 1];
                    lastMessage.scrollIntoView({ behavior: 'smooth', block: 'end' });
                }
                
                // Scroll container utama
                const scrollContainer = document.querySelector('.stChatMessage')?.parentElement?.parentElement;
                if (scrollContainer) {
                    scrollContainer.scrollTo({
                        top: scrollContainer.scrollHeight,
                        behavior: 'smooth'
                    });
                }
            }
            
            // Deteksi posisi scroll untuk menampilkan/menyembunyikan tombol
            let scrollTimeout;
            
            function checkScrollPosition() {
                const btn = document.getElementById('scrollDownBtn');
                if (!btn) return;
                
                const scrollContainer = document.querySelector('.stChatMessage')?.parentElement?.parentElement;
                if (scrollContainer) {
                    const isAtBottom = scrollContainer.scrollHeight - scrollContainer.scrollTop <= scrollContainer.clientHeight + 50;
                    
                    if (isAtBottom) {
                        btn.classList.remove('show');
                    } else {
                        btn.classList.add('show');
                    }
                }
            }
            
            // Setup scroll listener
            setTimeout(() => {
                const scrollContainer = document.querySelector('.stChatMessage')?.parentElement?.parentElement;
                if (scrollContainer) {
                    scrollContainer.addEventListener('scroll', function() {
                        if (scrollTimeout) clearTimeout(scrollTimeout);
                        scrollTimeout = setTimeout(checkScrollPosition, 100);
                    });
                    checkScrollPosition();
                }
            }, 1000);
            
            // Observe DOM changes
            const observer = new MutationObserver(function() {
                checkScrollPosition();
            });
            
            setTimeout(() => {
                const targetNode = document.querySelector('[data-testid="stChatMessage"]')?.parentElement;
                if (targetNode) {
                    observer.observe(targetNode, { childList: true, subtree: true });
                }
            }, 1000);
        </script>
        """, unsafe_allow_html=True)

# === TAB 2: MENU UI ===
with tab2:
    st.markdown("### 🍽️ Menu Spesial Kami")
    st.markdown("*Racikan terbaik untuk hari istimewamu* ☕💜")
    st.markdown("---")

    # Data menu lebih lengkap
    menu_items = {
        "kopi": {
            "emoji": "☕",
            "price": 15000,
            "desc": "Kopi hitam klasik"
        },
        "latte": {
            "emoji": "🥛",
            "price": 20000,
            "desc": "Espresso dengan susu steamed"
        },
        "teh": {
            "emoji": "🍵",
            "price": 10000,
            "desc": "Teh melati hangat"
        },
        "espresso": {
            "emoji": "⚡",
            "price": 18000,
            "desc": "Shot kopi murni pekat"
        },
        "sandwich": {
            "emoji": "🥪",
            "price": 20000,
            "desc": "Sandwich ayam dengan saus spesial"
        },
        "jus jeruk": {
            "emoji": "🍊",
            "price": 20000,
            "desc": "Jus jeruk segar peras"
        },
        "roti bakar": {
            "emoji": "🍞",
            "price": 12000,
            "desc": "Roti bakar dengan selai kacang"
        },
        "nasi goreng": {
            "emoji": "🍚",
            "price": 25000,
            "desc": "Nasi goreng spesial dengan telur"
        },
        "cappuccino": {
            "emoji": "☕",
            "price": 22000,
            "desc": "Kopi dengan busa susu tebal"
        },
        "matcha latte": {
            "emoji": "🍵",
            "price": 25000,
            "desc": "Matcha latte creamy"
        },
        "chocolate": {
            "emoji": "🍫",
            "price": 18000,
            "desc": "Cokelat hangat dengan whipped cream"
        },
        "pasta": {
            "emoji": "🍝",
            "price": 35000,
            "desc": "Spaghetti aglio olio"
        },
        "milkshake": {
            "emoji": "🥤",
            "price": 22000,
            "desc": "Milkshake vanilla"
        },
        "kue lapis": {
            "emoji": "🍰",
            "price": 15000,
            "desc": "Kue lapis legit"
        },
        "americano": {
            "emoji": "☕",
            "price": 16000,
            "desc": "Espresso dengan air panas"
        },
        "mocha": {
            "emoji": "🍫",
            "price": 23000,
            "desc": "Kopi dengan cokelat"
        },
        "frappuccino": {
            "emoji": "🥤",
            "price": 28000,
            "desc": "Es kopi blender dengan topping"
        },
        "donat": {
            "emoji": "🍩",
            "price": 8000,
            "desc": "Donat lembut dengan glaze"
        },
        "croissant": {
            "emoji": "🥐",
            "price": 15000,
            "desc": "Croissant mentega crispy"
        },
        "cheesecake": {
            "emoji": "🍰",
            "price": 22000,
            "desc": "Cheesecake New York style"
        }
    }

    # Grid 3 kolom
    cols = st.columns(3)

    for index, (key, data) in enumerate(menu_items.items()):
        with cols[index % 3]:
            st.markdown(f"""
            <div class='menu-card'>
                <div style='display: flex; align-items: center; gap: 12px;'>
                    <div style='font-size: 32px;'>{data['emoji']}</div>
                    <div style='flex: 1;'>
                        <strong style='font-size: 16px; color: #1a1a2e;'>{key.upper()}</strong>
                        <p style='margin: 4px 0 0 0; font-size: 12px; color: #6c757d;'>{data['desc']}</p>
                        <p style='margin: 6px 0 0 0; font-size: 14px; font-weight: bold; color: #d4af37;'>Rp {data['price']:,}</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)