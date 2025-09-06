import os
import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

load_dotenv()

def ask_llm(question, expert):
    sys_msgs = {
        "健康": (
            "あなたは健康に関するアドバイザーです。安全なアドバイスを提供してください。"
        ),
        "ファッション": (
            "あなたはファッションに関するアドバイザーです。トレンドに敏感で、実用的なアドバイスを提供してください。"
        ),
    }
    sys_msg = sys_msgs.get(expert)

    messages = [
        SystemMessage(content=sys_msg),
        HumanMessage(content=question),
    ]

    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    result = llm(messages)

    return result.content


st.set_page_config(page_title="専門家相談アプリ", page_icon="🎓", layout="centered")

st.title("専門家相談アプリ")
st.caption("Streamlitを使い、LLM機能を搭載したWebアプリ")

with st.expander("アプリの概要 / 使い方", expanded=True):
    st.markdown(
        """
**概要**  
- 健康またはファッションの専門家があなたの質問に回答します。  
- ラジオボタンで専門家を選べます。

**使い方**  
1. ラジオボタンで「健康」または「ファッション」を選択  
2. 問い合わせ内容に質問や相談内容を入力  
3. **送信** ボタンを押すと回答が表示されます  
        """
    )

selected_expert = st.radio("専門家を選択", ["健康", "ファッション"], horizontal=True)
with st.form("input_form"):
    user_text = st.text_area("問い合わせ内容", placeholder="ここに質問や相談内容を入力してください。", height=150)
    submitted = st.form_submit_button("送信")

if submitted:
    if not user_text.strip():
        st.warning("問い合わせ内容を入力してください。")
    else:
        with st.spinner(f"{selected_expert}の専門家に問い合わせ中..."):
            try:
                answer = ask_llm(user_text, selected_expert)
                st.success("回答")
                st.write(answer)
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")
