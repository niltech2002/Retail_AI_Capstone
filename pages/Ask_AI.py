import html
import requests
import streamlit as st
import streamlit_shadcn_ui as ui

from utils.backend_client import backend_base_url, backend_post
from utils.product_icon import get_product_icon_html

# ==================== State ====================

def _ensure_state() -> None:
    for key, default in [("chat_messages", []), ("chat_session_id", None), ("pending_prompt", None)]:
        if key not in st.session_state:
            st.session_state[key] = default


def _safe_html_text(value: str) -> str:
    return html.escape(value).replace("\n", "<br>")


def _send_message(message: str) -> None:
    history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chat_messages]
    st.session_state.chat_messages.append({
        "role": "user", "content": message,
        "sources": [], "follow_ups": [], "suggested_products": [],
    })
    try:
        with st.spinner("Thinking..."):
            data = backend_post(
                "/api/v1/chat",
                {"session_id": st.session_state.chat_session_id, "message": message, "history": history},
                timeout=30,
            )
        st.session_state.chat_session_id = data.get("session_id")
        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": data.get("reply", "I could not generate a response."),
            "sources": data.get("sources", []),
            "follow_ups": data.get("follow_up_questions", []),
            "suggested_products": data.get("suggested_products", []),
        })
    except requests.RequestException as exc:
        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": f"Connection error: {exc}",
            "sources": [], "follow_ups": [], "suggested_products": [],
        })


def _submit_feedback(helpful: bool) -> None:
    last_query = next((m["content"] for m in reversed(st.session_state.chat_messages) if m["role"] == "user"), "")
    try:
        backend_post(
            "/api/v1/feedback",
            {
                "workflow": "chat",
                "helpful": helpful,
                "query": last_query,
                "session_id": st.session_state.chat_session_id,
            },
            timeout=8,
        )
        st.toast("Thanks for the feedback!" if helpful else "Feedback recorded.")
    except Exception:
        pass


_SUGGESTIONS = [
    ("Best smartphone under Rs 30K",    "Best smartphone under 30000"),
    ("Gaming laptop recommendations",   "Recommend a gaming laptop"),
    ("Top wireless headphones",         "Top-rated wireless headphones"),
    ("Budget smartwatch options",       "Best budget smartwatch"),
    ("Compare iPhone 15 vs Nova Phone", "Compare iPhone 15 and Nova Budget Smartphone"),
    ("Best products for students",      "Best products for students"),
]

# ==================== CSS ====================

st.markdown("""
<style>
.block-container { padding: 0 !important; max-width: 100% !important; }

.user-row { display:flex; justify-content:flex-end; margin:0.5rem 0 0.8rem; }
.user-bubble {
    background:#4f46e5; color:white; padding:11px 16px;
    border-radius:20px 20px 4px 20px; max-width:75%;
    font-size:0.93rem; line-height:1.55; white-space:pre-wrap; word-break:break-word;
    box-shadow:0 2px 8px rgba(79,70,229,0.25);
}
.ai-row { display:flex; align-items:flex-start; gap:10px; margin:0.5rem 0 0.4rem; }
.ai-avatar {
    width:34px; height:34px; flex-shrink:0; margin-top:2px;
    background:linear-gradient(135deg,#4f46e5,#7c3aed);
    border-radius:50%; display:flex; align-items:center; justify-content:center;
    font-size:1rem; box-shadow:0 2px 6px rgba(79,70,229,0.3);
}
.ai-bubble {
    background:white; border:1px solid #e2e8f0;
    border-radius:4px 20px 20px 20px; padding:13px 17px; max-width:84%;
    font-size:0.93rem; line-height:1.65; color:#1e293b;
    box-shadow:0 1px 4px rgba(0,0,0,0.05);
}
.src-badges { display:flex; flex-wrap:wrap; gap:6px; margin:6px 0 8px; }
.src-badge {
    background:#f1f5f9; color:#475569; font-size:0.72rem;
    font-weight:500; padding:3px 10px; border-radius:20px; border:1px solid #e2e8f0;
}
.chat-products { display:flex; gap:12px; overflow-x:auto; padding:6px 2px 10px; margin:8px 0; }
.chat-product-card { background:white; border:1px solid #e2e8f0; border-radius:14px;
    overflow:hidden; min-width:175px; max-width:175px; flex-shrink:0; box-shadow:0 1px 3px rgba(0,0,0,0.06); }
.chat-product-icon { width:100%; height:105px; }
.chat-product-info { padding:9px; }
.chat-product-name { font-weight:700; font-size:0.78rem; color:#0f172a; margin-bottom:2px; }
.chat-product-brand { font-size:0.7rem; color:#64748b; margin-bottom:4px; }
.chat-product-price { font-size:0.85rem; font-weight:700; color:#0f172a; }
.chat-product-rating { font-size:0.72rem; color:#f59e0b; }
.stChatInput textarea {
    border-radius:14px !important; border:1.5px solid #e2e8f0 !important; font-size:0.92rem !important;
}
.stChatInput textarea:focus { border-color:#4f46e5 !important; box-shadow:0 0 0 3px rgba(79,70,229,0.1) !important; }
</style>
""", unsafe_allow_html=True)

# ==================== Init ====================

_ensure_state()
has_user_msg = any(m["role"] == "user" for m in st.session_state.chat_messages)

# ==================== Top Bar ====================

tl, tr = st.columns([6, 2])
with tl:
    st.markdown("<div style='font-weight:800;font-size:1.15rem;color:#0f172a;padding:6px 0;'>Ask AI</div>",
                unsafe_allow_html=True)
with tr:
    if st.button("+ New Chat", key="new_chat", use_container_width=True):
        st.session_state.chat_messages = []
        st.session_state.chat_session_id = None
        st.rerun()

st.divider()

# ==================== Welcome Screen ====================

if not has_user_msg:
    st.markdown("""
    <div style="text-align:center;padding:2.5rem 1rem 1.5rem;">
        <div style="width:60px;height:60px;margin:0 auto 1rem;
            background:linear-gradient(135deg,#4f46e5,#7c3aed);border-radius:50%;
            display:flex;align-items:center;justify-content:center;
            font-size:1rem;font-weight:800;box-shadow:0 8px 24px rgba(79,70,229,0.3);">AI</div>
        <div style="font-size:1.6rem;font-weight:800;color:#0f172a;margin-bottom:0.5rem;">
            How can I help you today?
        </div>
        <div style="color:#64748b;font-size:0.93rem;max-width:380px;margin:0 auto 1.75rem;line-height:1.6;">
            Find products, compare options, get AI recommendations.
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    for i, (title, prompt) in enumerate(_SUGGESTIONS):
        col = [c1, c2, c3][i % 3]
        with col:
            if st.button(title, key=f"sug_{i}", use_container_width=True):
                st.session_state.pending_prompt = prompt
                st.rerun()

    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

# ==================== Messages ====================

for idx, msg in enumerate(st.session_state.chat_messages):
    if msg["role"] == "user":
        safe_user_content = _safe_html_text(msg["content"])
        st.markdown(
            f'<div class="user-row"><div class="user-bubble">{safe_user_content}</div></div>',
            unsafe_allow_html=True,
        )
    else:
        safe_assistant_content = _safe_html_text(msg["content"])
        st.markdown(
            f'<div class="ai-row">'
            f'<div class="ai-avatar">AI</div>'
            f'<div class="ai-bubble">{safe_assistant_content}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        if msg.get("sources"):
            html = "".join(f'<span class="src-badge">Source: {s}</span>' for s in msg["sources"])
            st.markdown(f'<div style="padding-left:44px;"><div class="src-badges">{html}</div></div>',
                        unsafe_allow_html=True)

        products = msg.get("suggested_products", [])
        if products:
            cards = '<div style="padding-left:44px;"><div class="chat-products">'
            for p in products[:4]:
                in_stock = "stock" in p.get("availability","").lower() and "out" not in p.get("availability","").lower()
                avail_css = "#22c55e" if in_stock else "#ef4444"
                avail_txt = "In Stock" if in_stock else "Out of Stock"
                icon_html = get_product_icon_html(p, height=105)
                cards += f"""
                <div class="chat-product-card">
                    <div class="chat-product-icon">{icon_html}</div>
                    <div class="chat-product-info">
                        <div class="chat-product-name">{p.get('name','')[:24]}</div>
                        <div class="chat-product-brand">{p.get('brand','')} | {p.get('category','')}</div>
                        <div style="display:flex;justify-content:space-between;margin-top:3px;">
                            <span class="chat-product-price">Rs {float(p.get('price',0)):,.0f}</span>
                            <span class="chat-product-rating">Rating: {p.get('rating','')}</span>
                        </div>
                        <div style="margin-top:3px;font-size:0.67rem;color:{avail_css};font-weight:600;">{avail_txt}</div>
                    </div>
                </div>"""
            cards += '</div></div>'
            st.markdown(cards, unsafe_allow_html=True)

            btn_cols = st.columns(min(4, len(products)))
            for bi, p in enumerate(products[:4]):
                with btn_cols[bi]:
                    if st.button(f"View {p.get('name','')[:16]}", key=f"rec_{idx}_{bi}", use_container_width=True):
                        st.session_state.prefill_rec_query = p.get("name", "")
                        st.switch_page("pages/Product_Recommendation.py")

        follow_ups = msg.get("follow_ups", [])
        if follow_ups and idx == len(st.session_state.chat_messages) - 1:
            st.markdown("<div style='padding-left:44px;margin-top:8px;'>", unsafe_allow_html=True)
            st.caption("You might also want to ask:")
            fq_cols = st.columns(len(follow_ups[:3]))
            for qi, q in enumerate(follow_ups[:3]):
                with fq_cols[qi]:
                    if ui.button(q, key=f"fq_{idx}_{qi}", variant="outline"):
                        st.session_state.pending_prompt = q
                        st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

# Feedback on last assistant message
if has_user_msg and st.session_state.chat_messages and st.session_state.chat_messages[-1]["role"] == "assistant":
    fb1, fb2, _sp = st.columns([1, 1, 10])
    with fb1:
        if st.button("Helpful", key="fb_good", help="Helpful"):
            _submit_feedback(True)
    with fb2:
        if st.button("Not Helpful", key="fb_bad", help="Not helpful"):
            _submit_feedback(False)

# ==================== Pending + Chat Input ====================

if st.session_state.pending_prompt:
    p = st.session_state.pending_prompt
    st.session_state.pending_prompt = None
    _send_message(p)
    st.rerun()

# st.chat_input always shows the send button (arrow icon)
if prompt := st.chat_input("Message Retail AI...", key="chat_main"):
    _send_message(prompt)
    st.rerun()