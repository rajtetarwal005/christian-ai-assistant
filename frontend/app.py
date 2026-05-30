import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Christian AI Assistant",
    page_icon="✝️",
    layout="wide"
)

# ==================================
# SESSION STATE
# ==================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==================================
# HEADER
# ==================================

st.title("✝️ Christian AI Assistant")

st.markdown(
    """
Ask Bible questions, generate Christian content,
or create Christian-themed images using a single assistant.
"""
)

conversation_id = st.text_input(
    "Conversation ID",
    value="user_1"
)

# ==================================
# DISPLAY CHAT HISTORY
# ==================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        if message["type"] == "text":

            st.write(
                message["content"]
            )

            if message.get(
                "denomination"
            ):

                st.info(
                    f"Denomination: "
                    f"{message['denomination']}"
                )

            if message.get(
                "context"
            ):

                with st.expander(
                    "Bible Context"
                ):

                    st.code(
                        message["context"]
                    )

        elif message["type"] == "image":

            st.image(
                message["content"],
                caption=message.get(
                    "caption",
                    ""
                ),
                use_container_width=True
            )

# ==================================
# CHAT INPUT
# ==================================

user_message = st.chat_input(
    "Ask a Bible question, write a sermon, or generate an image..."
)

if user_message:

    # -----------------------------
    # STORE USER MESSAGE
    # -----------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "type": "text",
            "content": user_message
        }
    )

    # -----------------------------
    # SHOW USER MESSAGE
    # -----------------------------

    with st.chat_message("user"):
        st.write(user_message)

    # -----------------------------
    # ASSISTANT RESPONSE
    # -----------------------------

    with st.chat_message("assistant"):

        with st.spinner(
            "Thinking..."
        ):

            response = requests.post(
                f"{API_URL}/assistant",
                json={
                    "conversation_id": conversation_id,
                    "message": user_message
                }
            )

            result = response.json()

            # =====================
            # IMAGE RESPONSE
            # =====================

            if result["type"] == "image":

                image_data = result["data"]

                if image_data["success"]:

                    st.image(
                        image_data["image_url"],
                        caption=user_message,
                        use_container_width=True
                    )

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "type": "image",
                            "content": image_data[
                                "image_url"
                            ],
                            "caption": user_message
                        }
                    )

                else:

                    st.error(
                        image_data["error"]
                    )

            # =====================
            # TEXT RESPONSE
            # =====================

            else:

                chat_data = result["data"]

                st.write(
                    chat_data["answer"]
                )

                if chat_data.get(
                    "denomination"
                ):

                    st.info(
                        f"Denomination: "
                        f"{chat_data['denomination']}"
                    )

                if chat_data.get(
                    "context"
                ):

                    with st.expander(
                        "Bible Context"
                    ):

                        st.code(
                            chat_data["context"]
                        )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "type": "text",
                        "content": chat_data[
                            "answer"
                        ],
                        "context": chat_data.get(
                            "context"
                        ),
                        "denomination": chat_data.get(
                            "denomination"
                        )
                    }
                )

# uvicorn backend.app.main:app --reload         
# streamlit run frontend/app.py           