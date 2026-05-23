import streamlit as st

def footer_home():
    # logo_url = "https://i.ibb.co/4r5X1FY/sgnacollege.png"

    st.markdown("""
    <div style="margin-top:2rem; display:flex; justify-content:center; align-items:center;">
    <p style="font-size:28px; color:white;">
        Created with ❤️ by 
        <span style="
            font-size:32px;
            font-weight:700;
            color:#111827;
            letter-spacing:1px;
        ">
            Tamnna Parveen
        </span>
    </p>

</div>
""", unsafe_allow_html=True)


def footer_dashboard():
    # logo_url = "https://i.ibb.co/4r5X1FY/sgnacollege.png"

    st.markdown("""
    <div style="margin-top:2rem; display:flex; justify-content:center; align-items:center;">
    <p style="font-size:20px; color:black;">
        Created with ❤️ by 
        <span style="
            font-size:25px;
            font-weight:700;
            color:black;
            letter-spacing:1px;
        ">
            Tamnna
        </span>
    </p>

</div>
""", unsafe_allow_html=True)
