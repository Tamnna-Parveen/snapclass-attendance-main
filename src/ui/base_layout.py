import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
            /* Full app background */
            .stApp{
                background: #5865F2;
            }
            
            /* Remove top white space */
            .block-container{
                padding-top: 1rem;
            }
            
            /* Top header */
            [data-testid="stHeader"]{
                background: #5865F2;
            }
            
            /* Main toolbar */
            [data-testid="stToolbar"]{
                right: 2rem;
            }
                
            /* Column Card Styling */
            .stApp div[data-testid="stColumn"]{
                background-color: #E0E3FF !important;
                padding: 2.5rem !important;
                border-radius: 5rem !important;
                }
            
            </style>
                
            """, unsafe_allow_html=True)
    
def style_background_dashboard():
    st.markdown("""
        <style>

        /* Full app background */
        .stApp{
            background-color: #E0E3FF;
        }

        /* Top header */
        [data-testid="stHeader"]{
            background-color: #E0E3FF;
        }

        /* Remove extra top spacing */
        .block-container{
            padding-top: 2rem;
        }

        /* Toolbar background */
        [data-testid="stToolbar"]{
            background-color: #E0E3FF;
        }

</style>
""", unsafe_allow_html=True)

def style_base_layout():
    st.markdown("""
    <style>
        
    @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
         /*hide toolbar of streamlit*/
             
                #MainMenu,footer,header{
                visibility:hidden;
            }
                
            .block-container{
                max-width: 860px !important;
                padding-top: 1.5rem !important;
                padding-left: 2rem !important;
                padding-right: 2rem !important;
            }

            h1 
            {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 4rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
                color: #E0E3FF;
            }

            h2 
            {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2.5rem !important;
                line-height: 0.9 !important;
                margin-bottom: 0rem !important;
                color: #E0E3FF;
            }
                
            h3,h4,p{
                font-family:'Outfit',snas-serif;
            }
            
            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 14px 28px !important;
                font-size: 1.1rem !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            button[kind="secondary"] {
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 14px 28px !important;
                font-size: 1.1rem !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }
            
            button[kind="tertiary"] {
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 14px 28px !important;
                font-size: 1.1rem !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }
            
            /* Input field text size */
            input, textarea {
                font-size: 1.1rem !important;
            }
            
            /* Input label size */
            label {
                font-size: 1.1rem !important;
                font-weight: 600 !important;
            }
                
            button:hover{
                transform:scale(1.05)}
    </style>
""", unsafe_allow_html=True)