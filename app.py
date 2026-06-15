import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛍️",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}

.hero {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    padding: 2rem;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
}

.product-card {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.05);
    margin-bottom: 20px;
    min-height: 260px;
}

.product-title {
    font-size: 20px;
    font-weight: bold;
    color: #111827;
}

.price {
    font-size: 24px;
    font-weight: bold;
    color: #16a34a;
    margin-top: 10px;
}

.category {
    background-color: #eff6ff;
    color: #2563eb;
    padding: 5px 10px;
    border-radius: 20px;
    display: inline-block;
    margin-top: 10px;
    font-size: 12px;
}

.section-title {
    margin-top: 20px;
    margin-bottom: 20px;
    color: #111827;
}

.cart-box {
    background-color: #ffffff;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SAMPLE PRODUCT DATA
# --------------------------------------------------
products = [
    {
        "name": "Wireless Headphones",
        "price": 2999,
        "description": "Premium noise-cancelling headphones with 30-hour battery life.",
        "category": "Electronics"
    },
    {
        "name": "Smart Watch",
        "price": 4999,
        "description": "Track fitness, heart rate, and notifications in style.",
        "category": "Electronics"
    },
    {
        "name": "Running Shoes",
        "price": 3499,
        "description": "Comfortable and lightweight shoes for everyday running.",
        "category": "Fashion"
    },
    {
        "name": "Leather Backpack",
        "price": 2599,
        "description": "Elegant backpack with spacious compartments.",
        "category": "Fashion"
    },
    {
        "name": "Coffee Maker",
        "price": 5999,
        "description": "Brew café-style coffee at home with ease.",
        "category": "Home Appliances"
    },
    {
        "name": "Desk Lamp",
        "price": 1299,
        "description": "Modern LED desk lamp with adjustable brightness.",
        "category": "Home Appliances"
    }
]

# --------------------------------------------------
# SESSION STATE FOR CART
# --------------------------------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("🛍️ MiniStore")

categories = ["All"] + sorted(
    list(set(product["category"] for product in products))
)

selected_category = st.sidebar.selectbox(
    "Choose Category",
    categories
)

st.sidebar.markdown("---")
st.sidebar.subheader("🛒 Shopping Cart")

cart_items = len(st.session_state.cart)
cart_total = sum(item["price"] for item in st.session_state.cart)

st.sidebar.markdown(f"""
<div class="cart-box">
<b>Items:</b> {cart_items}<br>
<b>Total:</b> ₹{cart_total:,}
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>🛍️ MiniStore</h1>
    <h3>Your One-Stop Shop for Quality Products</h3>
    <p>Discover the latest electronics, fashion, and home essentials at unbeatable prices.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# WELCOME SECTION
# --------------------------------------------------
st.markdown("## Welcome to MiniStore")
st.write(
    """
    Explore our carefully selected products designed to bring quality,
    convenience, and style into your daily life.
    """
)

# --------------------------------------------------
# FEATURED PRODUCTS TITLE
# --------------------------------------------------
st.markdown(
    "<h2 class='section-title'>⭐ Featured Products</h2>",
    unsafe_allow_html=True
)

# --------------------------------------------------
# FILTER PRODUCTS
# --------------------------------------------------
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        product for product in products
        if product["category"] == selected_category
    ]

# --------------------------------------------------
# DISPLAY PRODUCTS USING COLUMNS
# --------------------------------------------------
cols = st.columns(3)

for index, product in enumerate(filtered_products):
    with cols[index % 3]:

        st.markdown(f"""
        <div class="product-card">
            <div class="product-title">{product['name']}</div>
            <div class="price">₹{product['price']:,}</div>
            <p>{product['description']}</p>
            <div class="category">{product['category']}</div>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            f"Add to Cart",
            key=f"cart_{index}"
        ):
            st.session_state.cart.append(product)
            st.success(f"{product['name']} added to cart!")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("---")
st.markdown(
    """
    <center>
    <p>© 2026 MiniStore | Demo E-Commerce Website Built with Streamlit</p>
    </center>
    """,
    unsafe_allow_html=True
)