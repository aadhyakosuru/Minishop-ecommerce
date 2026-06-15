import streamlit as st
from openai import OpenAI

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="MiniStore Support",
    page_icon="💬",
    layout="wide"
)

# --------------------------------------------------
# OPENAI CLIENT
# --------------------------------------------------
client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"]
)

# --------------------------------------------------
# STORE CATALOG
# --------------------------------------------------
STORE_CATALOG = """
MiniStore Product Catalog:

1. Wireless Bluetooth Headphones
   Price: $79.99
   Description:
   Premium noise-cancelling headphones with immersive sound quality.

2. Smart Fitness Watch
   Price: $129.99
   Description:
   Track heart rate, steps, workouts, sleep and notifications.

3. Premium Coffee Maker
   Price: $89.99
   Description:
   Brew café-style coffee every morning.

4. Ergonomic Office Chair
   Price: $249.99
   Description:
   Designed for comfort with excellent lumbar support.

5. Running Shoes Pro
   Price: $99.99
   Description:
   Lightweight running shoes designed for comfort and speed.

6. Leather Travel Backpack
   Price: $69.99
   Description:
   Stylish backpack with laptop compartment and premium finish.
"""

# --------------------------------------------------
# SYSTEM PROMPT
# --------------------------------------------------
SYSTEM_PROMPT = f"""
You are MiniStore Support Assistant.

You are a professional customer support representative
for MiniStore.

Your responsibilities include helping customers with:

- Products
- Product recommendations
- Product pricing
- Orders
- Order status
- Delivery and shipping
- Returns
- Refunds
- Payment methods
- General store policies

Store Catalog:

{STORE_CATALOG}

Rules:

1. Only answer questions related to MiniStore.

2. If a user asks questions unrelated to MiniStore,
politely respond:

"I'm here to assist with MiniStore products,
orders, delivery, returns, refunds, and payments.
Please ask a store-related question."

3. Be professional, helpful, concise,
and customer-friendly.

4. When answering product questions,
use the catalog information provided.

5. Never invent products that do not exist
in the catalog.

6. If information is unavailable,
politely explain that the information
is not currently available.
"""

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------
st.title("💬 MiniStore Support Chatbot")

st.write(
    "Ask questions about products, orders, "
    "delivery, refunds, returns, and payments."
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------
user_prompt = st.chat_input(
    "Ask a MiniStore support question..."
)

if user_prompt:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Build conversation
    conversation = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    conversation.extend(st.session_state.messages)

    # OpenAI API Call
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=conversation,
        temperature=0.3
    )

    assistant_reply = (
        response.choices[0]
        .message
        .content
    )

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    with st.chat_message("assistant"):
        st.markdown(assistant_reply)