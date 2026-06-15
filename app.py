import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛒",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>

.stApp {
    background-color: #f8fafc;
}

.store-header {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    padding: 20px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
}

.hero-section {
    background-color: white;
    padding: 35px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
}

.hero-title {
    font-size: 42px;
    font-weight: bold;
    color: #111827;
}

.hero-subtitle {
    color: #6b7280;
    font-size: 18px;
}

.section-title {
    font-size: 30px;
    font-weight: bold;
    margin-bottom: 20px;
}

.product-card {
    background-color: white;
    padding: 15px;
    border-radius: 15px;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.product-name {
    font-size: 20px;
    font-weight: bold;
    margin-top: 10px;
}

.product-price {
    font-size: 22px;
    color: #10b981;
    font-weight: bold;
}

.product-category {
    display: inline-block;
    background-color: #eef2ff;
    color: #4338ca;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 12px;
    margin-top: 8px;
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 40px;
    padding: 20px;
}
.support-button {
    position: fixed;
    bottom: 25px;
    right: 25px;
    background-color: #4f46e5;
    color: white;
    padding: 15px 22px;
    border-radius: 50px;
    font-weight: bold;
    text-decoration: none;
    z-index: 9999;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.3);
}

.support-button:hover {
    background-color: #3730a3;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# PRODUCT DATA
# --------------------------------------------------
products = [
    {
        "name": "Wireless Bluetooth Headphones",
        "price": 79.99,
        "description": "Premium noise-cancelling headphones with immersive sound quality.",
        "category": "Electronics",
        "image": "images/headphones.jpg"
    },
    {
        "name": "Smart Fitness Watch",
        "price": 129.99,
        "description": "Track heart rate, steps, workouts, sleep and notifications.",
        "category": "Electronics",
        "image": "images/smartwatch.jpg"
    },
    {
        "name": "Premium Coffee Maker",
        "price": 89.99,
        "description": "Brew café-style coffee every morning with ease.",
        "category": "Home & Kitchen",
        "image": "images/coffeemaker.jpg"
    },
    {
        "name": "Ergonomic Office Chair",
        "price": 249.99,
        "description": "Maximum comfort and lumbar support for long work sessions.",
        "category": "Furniture",
        "image": "images/chair.jpg"
    },
    {
        "name": "Running Shoes Pro",
        "price": 99.99,
        "description": "Lightweight running shoes designed for comfort and speed.",
        "category": "Sports",
        "image": "images/shoes.jpg"
    },
    {
        "name": "Leather Travel Backpack",
        "price": 69.99,
        "description": "Stylish backpack with laptop compartment and premium finish.",
        "category": "Fashion",
        "image": "images/backpack.jpg"
    }
]

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "cart_count" not in st.session_state:
    st.session_state.cart_count = 0

if "cart_total" not in st.session_state:
    st.session_state.cart_total = 0.0

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("🛍️ MiniStore")

categories = ["All"] + sorted(
    list(set(product["category"] for product in products))
)

selected_category = st.sidebar.radio(
    "Browse Categories",
    categories
)

st.sidebar.markdown("---")

st.sidebar.subheader("🛒 Shopping Cart")

st.sidebar.metric(
    "Items",
    st.session_state.cart_count
)

st.sidebar.metric(
    "Total",
    f"${st.session_state.cart_total:.2f}"
)

# --------------------------------------------------
# HEADER WITH BASKET IMAGE
# --------------------------------------------------
col1, col2 = st.columns([1, 4])

with col1:
    st.image(
        "images/basket.jpg",
        width=140
    )

with col2:
    st.markdown("""
    <div class="store-header">
        <h1>MiniStore</h1>
        <p>Your One-Stop Online Shopping Destination</p>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# WELCOME SECTION
# --------------------------------------------------
st.markdown("""
<div class="hero-section">
    <div class="hero-title">
        Welcome to MiniStore
    </div>
    <div class="hero-subtitle">
        Discover premium products at unbeatable prices.
        Shop smarter with our curated collection.
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# FEATURED PRODUCTS
# --------------------------------------------------
st.markdown(
    "<div class='section-title'>⭐ Featured Products</div>",
    unsafe_allow_html=True
)

# --------------------------------------------------
# FILTER PRODUCTS
# --------------------------------------------------
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        p for p in products
        if p["category"] == selected_category
    ]

# --------------------------------------------------
# PRODUCT GRID
# --------------------------------------------------
cols = st.columns(3)

for index, product in enumerate(filtered_products):

    with cols[index % 3]:

        st.image(
            product["image"],
            use_container_width=True
        )

        st.markdown(
            f"<div class='product-name'>{product['name']}</div>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"<div class='product-price'>${product['price']}</div>",
            unsafe_allow_html=True
        )

        st.write(product["description"])

        st.markdown(
            f"<div class='product-category'>{product['category']}</div>",
            unsafe_allow_html=True
        )

        st.write("")

        if st.button(
            "Add to Cart",
            key=f"cart_{index}"
        ):
            st.session_state.cart_count += 1
            st.session_state.cart_total += product["price"]

            st.success(
                f"{product['name']} added to cart!"
            )
# Floating Support Button
st.markdown(
    """
    <a href="/Support_Chatbot" target="_self" class="support-button">
        💬 Support
    </a>
    """,
    unsafe_allow_html=True
)
# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("---")

st.markdown("""
<div class="footer">
    <h4>MiniStore</h4>
    <p>Modern E-Commerce Website Demo built using Streamlit</p>
</div>
""", unsafe_allow_html=True)