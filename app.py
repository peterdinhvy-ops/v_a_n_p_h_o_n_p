import streamlit as st
import json
from google import genai

st.set_page_config(page_title='Van phong AI', layout='wide')

def doc_du_lieu():
    with open('du_lieu.json', encoding='utf-8') as f:
        return json.load(f)

trang = st.sidebar.radio('Chon trang', ['Tong quan', 'Chat giam doc', 'Bao cao', 'Xu huong'])
du_lieu = doc_du_lieu()

if trang == 'Tong quan':
    st.title('Tong quan cac doi agent')
    cot = st.columns(4)
    for i, (ten, tt) in enumerate(du_lieu['trang_thai'].items()):
        with cot[i]:
            st.subheader(ten)
            st.write('Tinh trang: ' + tt['tinh_trang'])
            st.write('Viec gan nhat: ' + tt['viec_gan_nhat'])

elif trang == 'Chat giam doc':
    st.title('Chat voi giam doc agent')
    if 'lich_su' not in st.session_state:
        st.session_state.lich_su = []
    for vai, noi_dung in st.session_state.lich_su:
        st.chat_message(vai).write(noi_dung)
    cau_hoi = st.chat_input('Giao viec cho giam doc...')
    if cau_hoi:
        st.session_state.lich_su.append(('user', cau_hoi))
        client = genai.Client(api_key=st.secrets['GEMINI_KEY'])
        tra_loi = client.models.generate_content(model='gemini-2.0-flash', contents=cau_hoi)
        st.session_state.lich_su.append(('assistant', tra_loi.text))
        st.rerun()

elif trang == 'Bao cao':
    st.title('Bao cao 7:30 sang va 3:45 chieu')
    for muc in reversed(du_lieu['bao_cao']):
        st.write(muc)
    if not du_lieu['bao_cao']:
        st.info('Chua co bao cao nao.')

elif trang == 'Xu huong':
    st.title('Xu huong va y tuong video')
    for muc in du_lieu['xu_huong']:
        st.write(muc)
    if not du_lieu['xu_huong']:
        st.info('Chua co xu huong nao.')
