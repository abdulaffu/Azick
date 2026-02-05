import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="Aziz Super-Mart", layout="wide")

# --- STYLE (Professional Q-Commerce Theme) ---
st.markdown("""
    <style>
    .stApp { background-color: #f8f9fb; }
    .stButton>button { width: 100%; border-radius: 10px; background-color: #1c873b !important; color: white !important; font-weight: bold; }
    .product-box { border: 1px solid #eee; padding: 10px; border-radius: 15px; text-align: center; background: white; margin-bottom: 10px; min-height: 250px; }
    .wa-link { 
        display: block; text-align: center; background-color: #25D366; 
        color: white; padding: 18px; text-decoration: none; 
        border-radius: 12px; font-weight: bold; font-size: 1.3rem; margin-top: 20px;
    }
    .view-basket-fixed {
        position: fixed; bottom: 20px; left: 50%; transform: translateX(-50%);
        width: 90%; z-index: 1000;
    }
    </style>
    """, unsafe_allow_html=True)

# --- THE FULL 10-ITEM CATALOG ---
inventory = [
    # DAIRY (10 ITEMS)
    {"name": "Full Cream Milk", "p": 66, "u": "1L", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1550583760-586910d04449?w=300"},
    {"name": "Fresh Paneer", "p": 120, "u": "200g", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=300"},
    {"name": "Curd / Dahi", "p": 40, "u": "250g", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1571212515416-fef01fc43637?w=300"},
    {"name": "Amul Butter", "p": 56, "u": "100g", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1589900306625-51bee06aa448?w=300"},
    {"name": "Fresh Ghee", "p": 650, "u": "1kg", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1589900306625-51bee06aa448?w=300"},
    {"name": "Cheese Slices", "p": 150, "u": "Pack", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1528280192424-9a6f29de40d4?w=300"},
    {"name": "Condensed Milk", "p": 140, "u": "Tin", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1550583760-586910d04449?w=300"},
    {"name": "Flavoured Milk", "p": 35, "u": "Bottle", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1563636619-e9108b4c196c?w=300"},
    {"name": "Fresh Lassi", "p": 25, "u": "Pack", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1571212515416-fef01fc43637?w=300"},
    {"name": "Cream / Malai", "p": 70, "u": "250g", "cat": "🥛 Dairy", "img": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=300"},

    # GRAINS (10 ITEMS)
    {"name": "Sharbati Wheat", "p": 50, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=300"},
    {"name": "Lokwan Wheat", "p": 45, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=300"},
    {"name": "Basmati Rice", "p": 110, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=300"},
    {"name": "Kolam Rice", "p": 75, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?w=300"},
    {"name": "Indrayani Rice", "p": 85, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?w=300"},
    {"name": "Jowar / Sorghum", "p": 60, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=300"},
    {"name": "Bajra / Pearl Millet", "p": 40, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=300"},
    {"name": "Toor Dal", "p": 160, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1585998084582-5197bc09916e?w=300"},
    {"name": "Moong Dal", "p": 120, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1585998084582-5197bc09916e?w=300"},
    {"name": "Chana Dal", "p": 90, "u": "1kg", "cat": "🌾 Grains", "img": "https://images.unsplash.com/photo-1585998084582-5197bc09916e?w=300"},

    # VEGETABLES (10 ITEMS)
    {"name": "Tomato", "p": 40, "u": "1kg", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1582284540020-8acbe03f4924?w=300"},
    {"name": "Potato", "p": 30, "u": "1kg", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1518977676601-b53f02ac6d31?w=300"},
    {"name": "Onion", "p": 35, "u": "1kg", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1508747703725-719777637510?w=300"},
    {"name": "Ginger / Adrak", "p": 20, "u": "100g", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1550989460-0adf9ea622e2?w=300"},
    {"name": "Garlic / Lasun", "p": 30, "u": "100g", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1589615232296-11749658d5c0?w=300"},
    {"name": "Palak / Spinach", "p": 20, "u": "Bunch", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1576045057995-568f588f82fb?w=300"},
    {"name": "Cauliflower", "p": 40, "u": "pc", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1568584711075-3d021a7c3ec3?w=300"},
    {"name": "Cabbage", "p": 30, "u": "pc", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1591196711328-83141262d96a?w=300"},
    {"name": "Green Peas", "p": 60, "u": "1kg", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1567375639049-2d7bc196159f?w=300"},
    {"name": "Carrot", "p": 50, "u": "1kg", "cat": "🍅 Veggies", "img": "https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?w=300"},

    # FRUITS (10 ITEMS)
    {"name": "Mango", "p": 500, "u": "Dozen", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1553279768-865429fa0078?w=300"},
    {"name": "Banana", "p": 60, "u": "Dozen", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1571771894821-ad9b5886075e?w=300"},
    {"name": "Apple", "p": 180, "u": "1kg", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1560806887-1e4cd0b6bcd6?w=300"},
    {"name": "Pomegranate", "p": 160, "u": "1kg", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=300"},
    {"name": "Orange", "p": 100, "u": "1kg", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1547514701-42782101795e?w=300"},
    {"name": "Papaya", "p": 50, "u": "pc", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1526318896980-cf78c088247c?w=300"},
    {"name": "Watermelon", "p": 80, "u": "pc", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1587049352846-4a222e784d38?w=300"},
    {"name": "Grapes", "p": 90, "u": "1kg", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1533616688419-b7a585564566?w=300"},
    {"name": "Guava", "p": 60, "u": "1kg", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1534073733321-e32d8547ddda?w=300"},
    {"name": "Pineapple", "p": 70, "u": "pc", "cat": "🥭 Fruits", "img": "https://images.unsplash.com/photo-1550258114-68bd29506976?w=300"},
]

# --- SESSION STATES ---
if 'cart' not in st.session_state: st.session_state.cart = {}
if 'page' not in st.session_state: st.session_state.page = "shop"

# --- PAGE: SHOP ---
if st.session_state.page == "shop":
    st.markdown("<h1 style='text-align: center; color:#1c873b;'>🛒 Aziz Quick-Shop</h1>", unsafe_allow_html=True)
    search_q = st.text_input("🔍 Search for vegetables, milk, rice...", placeholder="What do you need today?")

    if search_q:
        filtered = [i for i in inventory if search_q.lower() in i['name'].lower()]
        cols = st.columns(2)
        for idx, item in enumerate(filtered):
            with cols[idx % 2]:
                st.markdown(f'<div class="product-box"><img src="{item["img"]}" width="100%"><p><b>{item["name"]}</b><br>₹{item["p"]} / {item["u"]}</p></div>', unsafe_allow_html=True)
                qty = st.number_input("Qty", min_value=0, step=1, key=f"sq_{item['name']}")
                if st.button("Add", key=f"sb_{item['name']}"):
                    if qty > 0:
                        st.session_state.cart[item['name']] = {"p": item['p'], "q": qty, "u": item['u']}
                        st.toast("Added!")
    else:
        tab1, tab2, tab3, tab4 = st.tabs(["🥛 Dairy", "🌾 Grains", "🍅 Veggies", "🥭 Fruits"])
        cat_map = {tab1: "🥛 Dairy", tab2: "🌾 Grains", tab3: "🍅 Veggies", tab4: "🥭 Fruits"}
        for t, cat_name in cat_map.items():
            with t:
                items = [x for x in inventory if x['cat'] == cat_name]
                cols = st.columns(2)
                for idx, item in enumerate(items):
                    with cols[idx % 2]:
                        st.markdown(f'<div class="product-box"><img src="{item["img"]}" width="100%" style="height:100px; object-fit:cover; border-radius:10px;"><p><b>{item["name"]}</b><br>₹{item["p"]} / {item["u"]}</p></div>', unsafe_allow_html=True)
                        qty = st.number_input("Qty", min_value=0, step=1, key=f"q_{item['name']}")
                        if st.button("Add to Bag", key=f"b_{item['name']}"):
                            if qty > 0:
                                st.session_state.cart[item['name']] = {"p": item['p'], "q": qty, "u": item['u']}
                                st.toast(f"Added {item['name']}")

    if st.session_state.cart:
        total_items = sum(d['q'] for d in st.session_state.cart.values())
        st.markdown('<div class="view-basket-fixed">', unsafe_allow_html=True)
        if st.button(f"🛒 VIEW BASKET ({total_items} Items)"):
            st.session_state.page = "checkout"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# --- PAGE: CHECKOUT ---
elif st.session_state.page == "checkout":
    st.markdown("<h2 style='text-align: center;'>Confirm Your Bill</h2>", unsafe_allow_html=True)
    if st.button("⬅️ Back"):
        st.session_state.page = "shop"
        st.rerun()

    total = 0
    bill_txt = ""
    for name, d in st.session_state.cart.items():
        sub = d['p'] * d['q']
        total += sub
        st.write(f"✅ {name} x {d['q']} = **₹{sub}**")
        bill_txt += f"• {name}: {d['q']} {d['u']} (₹{sub})%0A"
    
    st.divider()
    st.write(f"### Total Bill: ₹{total}")

    u_name = st.text_input("Customer Name")
    u_phone = st.text_input("Mobile Number")
    u_addr = st.text_area("Full Address")
    
    if u_name and u_phone and u_addr:
        my_wa = "919527728360"
        msg = f"🟢 *NEW ORDER RECEIVED*%0A%0A*Name:* {u_name}%0A*Phone:* {u_phone}%0A*Address:* {u_addr}%0A%0A*Items:*%0A{bill_txt}%0A*TOTAL BILL: ₹{total}*"
        wa_url = f"https://wa.me/{my_wa}?text={msg}"
        st.markdown(f'<a href="{wa_url}" target="_blank" class="wa-link">🚀 COMPLETE ORDER ON WHATSAPP</a>', unsafe_allow_html=True)
