import streamlit as st
from PIL import Image


st.set_page_config(
    page_title="interface teste streamlit", layout="wide", initial_sidebar_state="collapsed")
if 'started' not in st.session_state:
    st.session_state['started'] = False
if 'nome_usuario' not in st.session_state:
    st.session_state['nome_usuario'] = "Digite o seu nome..."


st.markdown("""
<style>
.main{
    background-color: #38251B;
    color: white; 
}
div[data-testid="stVerticalBlock"] > div >h1 {
    margin-top: 0px; !important;
    padding-top: 0px; !important;
}
.green-container {
    background-color: #38761D; !important;
    border-radius: 10px;
    padding: 20px;
}            streamlit run app.py
div.stButton > button {
    background-color: #6D4C41;
    color: white;
    border-radius: 5px;
    border: none;
    height: 40px;
    width: 100%;
    margin-top: 25px;
}
div[data-testid="stVerticalBlock"]:has(h3) {
margin-top: 30px;
}  
h1, h2, h3, p label, .stTextInput > div > div > input {
    color: white;
    border-radius: 5px;
    border: none;
    height: 40px;
    width: 100%;
}
.stTextInput > div > div > input {
    background-color: #6D4C41;
}
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 2])
with col1:
    st.header("Bem vindo(a) ao Streamlit!")
    st.markdown("---")
    try:
        image = Image.open('foto_cavalo.jpeg')
        st.image(image, width=350)
    except:
        st.write("Imagem não encontrada.")
with col2:
    st.subheader("Digite o seu nome para iniciar a demonstração")
    input_col, button_col = st.columns([3, 1])
    with input_col:
        nome_usuario = st.text_input("---", value=st.session_state['nome_usuario'])
    with button_col:
        if st.button("INICIAR", key="iniciar_button", use_container_width=True):
            if nome_usuario:
                st.session_state['started'] = True
                st.session_state['nome_usuario'] = nome_usuario
                st.balloons()
            else:
                st.warning("Por favor, digite o seu nome para iniciar.")
                st.session_state['started'] = False
    if st.session_state['started']:
        st.success(f"Parabéns, {st.session_state['nome_usuario']}! Você acabou de ver uma interatividade do Streamlit!")  
    

    