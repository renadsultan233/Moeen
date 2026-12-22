import streamlit as st
import time

# Project Settings
st.set_page_config(
    page_title="Moeen | مُعين",
    page_icon="💧",
    layout="centered"
)

# Demo Data
invoice = {
    "number": "INV1001",
    "amount": 250,
    "status": "Unpaid"
}

complaints = [
    {"id": "123", "status": "In Progress"},
    {"id": "124", "status": "Closed"}
]

# Policies
policies = {
    "P01.1": {
        "ar": "سياسة الفواتير",
        "en": "Billing Policy"
    },
    "P02.1": {
        "ar": "سياسة استرداد المبالغ",
        "en": "Refund Policy"
    },
    "P03.1": {
        "ar": "سياسة الشكاوى",
        "en": "Complaints Policy"
    },
    "P04.1": {
        "ar": "خدمة العملاء",
        "en": "Customer Service"
    }
}

def citation(ref, lang):
    label = "المصدر" if lang == "ar" else "Source"
    return f"\n\n**{label}: [{ref}] {policies[ref][lang]}**"


# Language
lang = st.sidebar.selectbox(
    "اللغة | Language",
    ["العربية", "English"]
)

is_ar = lang == "العربية"
code = "ar" if is_ar else "en"

# Design
st.markdown("""
<style>
.stApp {
    background-color: #f1f8ff;
}
.block-container {
    max-width: 800px;
}
div.stButton > button {
    border-radius: 14px;
    border: 1px solid #b4d7fa;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("💧 مُعين | Moeen")

st.write(
    "أهلًا بك! أنا مُعين، كيف أقدر أساعدك اليوم؟"
    if is_ar else
    "Welcome to Moeen! How can I help you today?"
)

st.caption(
    "نموذج تجريبي لخدمات المياه"
    if is_ar else
    "Water Services Demo"
)

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Chatbot Logic
def chatbot_response(message):

    text = message.lower()

    if any(w in text for w in [
        "فاتورة", "فواتير", "فاتورتي", "bill", "invoice"
    ]):

        if is_ar:
            reply = (
                f"**آخر فاتورة لك**\n\n"
                f"رقم الفاتورة: {invoice['number']}\n\n"
                f"المبلغ: {invoice['amount']} ريال\n\n"
                f"الحالة: غير مسددة"
            )
        else:
            reply = (
                f"**Your Latest Bill**\n\n"
                f"Invoice Number: {invoice['number']}\n\n"
                f"Amount: {invoice['amount']} SAR\n\n"
                f"Status: {invoice['status']}"
            )

        return reply + citation("P01.1", code)

    elif any(w in text for w in [
        "استرداد", "استرجاع", "فلوسي", "ألغيت",
        "refund", "cancel", "money back"
    ]):

        if is_ar:
            reply = (
                "يُعاد المبلغ عادةً خلال **5 إلى 14 يوم عمل** "
                "بعد اعتماد الإلغاء، حسب طريقة الدفع ونوع الطلب.\n\n"
                "يمكن إضافة المبلغ كرصيد دائن لتغطية الفواتير القادمة، "
                "أو تحويله إلى الحساب البنكي (الآيبان) "
                "بعد تقديم طلب استرداد."
            )
        else:
            reply = (
                "Refunds are usually processed within "
                "**5 to 14 business days** after cancellation approval, "
                "depending on the payment method and order type.\n\n"
                "The amount may be added as account credit "
                "for future bills or transferred to your bank account "
                "(IBAN) after submitting a refund request."
            )

        return reply + citation("P02.1", code)

    elif any(w in text for w in [
        "شكوى", "شكاوى", "شكاواي", "شكاوي",
        "complaint"
    ]):

        if is_ar:
            reply = "**الشكاوى المسجلة على حسابك:**\n\n"
            reply += "- شكوى رقم 123: قيد المعالجة\n"
            reply += "- شكوى رقم 124: مغلقة"
        else:
            reply = "**Your Registered Complaints:**\n\n"
            for complaint in complaints:
                reply += (
                    f"- Complaint #{complaint['id']}: "
                    f"{complaint['status']}\n"
                )

        return reply + citation("P03.1", code)

    elif any(w in text for w in [
        "موظف", "خدمة العملاء", "التحدث",
        "customer service", "agent", "representative"
    ]):

        reply = (
            "الرجاء الانتظار، جاري تحويلك إلى خدمة العملاء..."
            if is_ar else
            "Please wait, connecting you to customer service..."
        )

        return reply + citation("P04.1", code)

    return (
        "أقدر أساعدك في الفواتير والاسترداد والشكاوى وخدمة العملاء."
        if is_ar else
        "I can help with billing, refunds, complaints, and customer service."
    )


def send_message(text):
    if not text.strip():
        return

    st.session_state.messages.append({
        "role": "user",
        "content": text
    })

    answer = chatbot_response(text)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    if (
        "جاري تحويلك" in answer
        or "connecting you" in answer
    ):
        st.session_state.messages.append({
            "role": "service",
            "content": (
                "أهلًا، معك ريم من خدمة العملاء، كيف أقدر أخدمك؟"
                if is_ar else
                "Hello! This is Reem from Customer Service. "
                "How can I help you?"
            )
        })


# Service Buttons
st.subheader(
    "الخدمات المتاحة" if is_ar else "Available Services"
)

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "عرض آخر فاتورة" if is_ar else "View Latest Bill"
    ):
        send_message("عرض آخر فاتورة" if is_ar else "View Latest Bill")

    if st.button(
        "متابعة الشكاوى" if is_ar else "My Complaints"
    ):
        send_message("متابعة الشكاوى" if is_ar else "My Complaints")

with col2:
    if st.button(
        "استرداد مبلغ" if is_ar else "Refund"
    ):
        send_message("استرداد مبلغ" if is_ar else "Refund")

    if st.button(
        "خدمة العملاء" if is_ar else "Customer Service"
    ):
        send_message("خدمة العملاء" if is_ar else "Customer Service")


# Display Chat
st.divider()

st.subheader(
    "المحادثة" if is_ar else "Conversation"
)

for item in st.session_state.messages:

    role = item["role"]

    if role == "service":
        with st.chat_message("assistant"):
            st.info(item["content"])
    else:
        with st.chat_message(role):
            st.markdown(item["content"])


# User Input
user_input = st.chat_input(
    "اكتب رسالتك هنا..."
    if is_ar else
    "Type your message here..."
)

if user_input:
    send_message(user_input)
    st.rerun()


# Clear Chat
if st.button(
    "مسح المحادثة" if is_ar else "Clear Chat"
):
    st.session_state.messages = []
    st.rerun()
