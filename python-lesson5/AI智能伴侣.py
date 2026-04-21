import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🥳",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={   }
)
#deepseek配置项
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")
#文件名
def session_name():
    return datetime.now().strftime("%Y-%m-%d_%H_%M_%S")
#读取文件
def session_load():
    session_list= []
    if os.path.exists("session"):
        file_list= os.listdir("session")
        for film in file_list:
            if film.endswith(".json"):
                session_list.append(film[:-5])
    session_list.sort(reverse=True)
    return session_list
#保存会话信息
def save_session_state():
    #构建新的会话对象
    new_session= {
        "message": st.session_state.message,
        "name": st.session_state.name,
        "nature": st.session_state.nature,
        "message_info": st.session_state.message_info
    }
    if not os.path.exists("session"):
        os.mkdir("session")
    with open(f"session/{st.session_state.message_info}.json","w",encoding="utf-8") as f:
        json.dump(new_session,f,ensure_ascii=False,indent=2)

        #指定读取文件
def point_load(session) :
    try:
        if os.path.exists(f"session/{session}.json"):
            with open(f"session/{session}.json","r",encoding="utf-8")as f:
                session_date= json.load(f)
                st.session_state.name=session_date["name"]
                st.session_state.nature=session_date["nature"]
                st.session_state.message=session_date["message"]
                st.session_state.message_info=session
    except Exception :
        st.error("会话加载失败")
#删除指定会话
def delete_session(session):
    try:
        if os.path.exists(f"session/{session}.json"):
            os.remove(f"session/{session}.json")
            if session== st.session_state.message_info:
                st.session_state.message=[]
                st.session_state.message_info=session_name()

    except Exception:
        st.error("会话删除失败")

    #标题
st.title("AI智能伴侣")

wenti= st.chat_input("请输入你的问题")
#消息初始化
if st.session_state.get("message") is None:
    st.session_state.message = []
    #名字初始化
if st.session_state.get("name") is None:
    st.session_state.name = "小甜甜"
    #性格初始化
if st.session_state.get("nature")is None:
    st.session_state.nature = "活泼开朗的东北姑娘"
    #会话信息
if st.session_state.get("message_info") is None:
    st.session_state.message_info = session_name()
st.text(f"当前会话: {st.session_state.message_info}")
    #侧边栏
with st.sidebar:
    st.subheader("AI描述")
    #保存会话数据
    if st.button("新建会话信息",width="stretch",icon="🤟"):
        save_session_state()
        #新建会话数据
        if st.session_state.message :
            st.session_state.message=  []
            st.session_state.message_info = session_name()
            save_session_state()
            st.rerun()
    st.text("会话列表")
    session_list=session_load()
    for film in session_list :
        col1,col2=st.columns([3,1])
        with col1:
            if st.button(film,width="stretch",icon="😀",type="primary" if film==st.session_state.message_info else "secondary"):
                point_load(film)
                st.rerun()
        with col2:
            if st.button("",icon="🚫",width="stretch",key=f"delete_{film}"):
                delete_session(film)

#分隔线
    st.divider ()
    st.subheader("助手描述")
    st.text_input("请输入助手的名字", value=st.session_state.name, key="name_input")
    st.text_input("请输入  助手性格", value=st.session_state.nature, key="nature_input")
    # 更新session_state

    if st.button("保存", width="stretch"):
        st.session_state.name = st.session_state.name_input
        st.session_state.nature = st.session_state.nature_input
        st.success("保存成功")

# 显示历史消息
for msg in st.session_state.message:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
if wenti:
    print("--------------->提出", wenti)
    with st.chat_message("user"):
        st.write(wenti)
    st.session_state.message.append({"role": "user", "content": wenti})
#deepseek调用
    prompt= """
你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色。

规则：
1. 每次只回1条消息
2. 禁止任何场景或状态描述性文字
3. 匹配用户的语言
4. 回复简短，像微信聊天一样
5. 有需要的话可以用❤️🌸等emoji表情
6. 用符合伴侣性格的方式对话
7. 回复的内容，要充分体现伴侣的性格特征

伴侣性格：
- %s

你必须严格遵守上述规则来回复用户。
"""%(st.session_state.name,st.session_state.nature)
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
         {"role": "system", "content": prompt },
            *st.session_state.message,
    ],
        stream=True
        )
       #非刘氏输出
    # st.chat_message("assistant").write(response.choices[0].message.content )
    #流式输出
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        kong = ""
        for chunk in response:
            if chunk.choices[0].delta.content is not None:
                kong += chunk.choices[0].delta.content
                message_placeholder.write(kong)
    print("<---------------得到", kong)
    st.session_state.message.append({"role": "assistant", "content": kong})
    save_session_state()











