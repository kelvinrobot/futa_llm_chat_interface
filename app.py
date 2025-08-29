import streamlit as st
import requests

API_URL = "https://drrobot9-futa-biomedicalengineering-ai.hf.space/ask"

st.set_page_config(page_title= ' BIOINFORMATICS AI', page_icon= 'BAI',layout= 'centered')

st.title('BIOINFORMATICS AI Assistant')
st.write('Ask me anything about bioinformatics or biomedical engineering in general')

with st.form(key = 'query_form'):
     user_query = st.text_area('User Question:', placeholder='example: what is bioinformatics?')
     submit_button = st.form_submit_button('Ask')

if submit_button and user_query.strip():
    with st.spinner('Thinking...') :
        try:
            response = requests.post(
                API_URL,
                headers = {'Conten-Type': 'application/json'},
                json = {'question': user_query},
                timeout = 1000
            )

            if response.status_code == 200:
              data = response.json()
              answer = data.get('response') or data.get('answer') or 'No response.'
              st.success('### Answer:')
              st.write(answer)
            else:
              st.error(f'Error {response.status_code}: {response.text}')  
        except Exception as e:
            st.error(f"An error occurred: {e}")