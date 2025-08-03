import streamlit as st
import pickle
from PIL import Image
import warnings

warnings.filterwarnings('ignore')

st.set_page_config("Vehicle Insurance Fraud Detection App",layout='wide')
page_bg_img = '''
          <style>
          .stApp {
              background-image: url('https://www.featsystems.com/content/images/og_img/fraud%20detection-og.jpg') ;
              background-size: cover;
          }
          </style>
          '''
st.markdown(page_bg_img, unsafe_allow_html=True)
# --- Page 1: Home ---
def home_page():
    st.write("🏠Home")
    st.markdown(
        "<h1 style='text-align: center; color:#99004d;'><b>Vehicle Insurance Fraud Detection</b></h1>",
        unsafe_allow_html=True
    )

    st.markdown("""
                    <style>
                        div.stButton > button {
                            width: 200px;
                            height: 50px;
                            font-size: 18px;
                            margin: 5px 0;
                        }
                        </style>
                    """, unsafe_allow_html=True)

    img2 = Image.open('fraud detection.jpg')
    st.sidebar.image(img2, width=1000)

    st.markdown("""
    ### Introduction
    """)

    st.markdown("""
    
    
**Vehicle insurance fraud costs the industry billions annually, with fraudulent claims ranging from exaggerated damage estimates to staged accidents. Traditional manual investigation methods are time-consuming and often miss sophisticated fraud patterns. This machine learning project aims to develop an automated fraud detection system that can analyze insurance claims in real-time and flag potentially fraudulent cases for further investigation.**

**The project tackles a binary classification problem: distinguishing between legitimate and fraudulent insurance claims using historical claims data, policyholder information, and accident details. By leveraging machine learning algorithms, we can identify subtle patterns and relationships that human investigators might miss, while processing claims at scale.**

**Key challenges include handling highly imbalanced datasets (fraud typically represents 2-10% of claims), ensuring model interpretability for regulatory compliance, and maintaining high precision to avoid false accusations while maximizing fraud detection rate**
""")

        # --- Page 2: Input Features ---
def prediction_page():
    # st.title("Input Features")
    st.markdown("<h1 style='text-align: center; color:#99004d ;'><b>Vehicle Insurance Fraud Detection</b></h1>",
                unsafe_allow_html=True)
    img2 = Image.open('vehicle insurance fraud detector.jpg')
    st.sidebar.image(img2, width=1000)
    name = st.text_input('**Name :**', placeholder='Enter you name')
    Age = st.slider('**Age :**',0,80)
    y=["Select an option...",1994, 1995, 1996]
    year = st.selectbox('**Years Covered :**', y)
    if year!="Select an option...":
        pass
    else:
        st.write("Please select an option.")
    M=["Select an option...",'Accura', 'BMW', 'Chevrolet', 'Dodge', 'Ferrari', 'Ford', 'Honda',
       'Jaguar', 'Lexus', 'Mazda', 'Mecedes', 'Mercury', 'Nisson',
       'Pontiac', 'Porche', 'Saab', 'Saturn', 'Toyota', 'VW']
    Make = st.selectbox('**Vehicle Makes :**',M)
    if Make!="Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_Make=["Select an option...",'Accura', 'BMW', 'Chevrolet', 'Dodge', 'Ferrari', 'Ford', 'Honda',
       'Jaguar', 'Lexus', 'Mazda', 'Mecedes', 'Mercury', 'Nisson',
       'Pontiac', 'Porche', 'Saab', 'Saturn', 'Toyota', 'VW']
    Make_index = lst_Make.index(Make)-1
    AccidentArea=st.selectbox("**Accident happend in :**",["Select an option...",'Rural','Urban'])
    if AccidentArea!="Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_AccidentArea=["Select an option...",'Rural','Urban']
    AccidentArea_index=lst_AccidentArea.index(AccidentArea)-1
    Sex= st.selectbox("**Sex :**", ["Select an option...",'Female','Male'])
    if Sex!="Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_sex=["Select an option...",'Female','Male']
    Sex_index= lst_sex.index(Sex)-1
    Fault=st.selectbox("**Fault :**", ["Select an option...",'Policy Holder', 'Third Party'])
    if Fault!="Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_Fault=["Select an option...",'Policy Holder', 'Third Party']
    Fault_index=lst_Fault.index(Fault)-1
    PolicyType=st.selectbox("**Policy Type :**",["Select an option...",'Sedan - All Perils', 'Sedan - Collision', 'Sedan - Liability',
       'Sport - All Perils', 'Sport - Collision', 'Sport - Liability',
       'Utility - All Perils', 'Utility - Collision',
       'Utility - Liability'])
    if PolicyType!="Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_PolicyType=["Select an option...",'Sedan - All Perils', 'Sedan - Collision', 'Sedan - Liability',
       'Sport - All Perils', 'Sport - Collision', 'Sport - Liability',
       'Utility - All Perils', 'Utility - Collision',
       'Utility - Liability']
    PolicyType_index= lst_PolicyType.index(PolicyType)-1
    VehicleCategory=st.selectbox('**Vehicle Category :**',["Select an option...",'Sedan', 'Sport', 'Utility'])
    if VehicleCategory!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_VehicleCategory=["Select an option...",'Sedan', 'Sport', 'Utility']
    VehicleCategory_index=lst_VehicleCategory.index( VehicleCategory)-1
    VehiclePrice=st.selectbox('**Vehicle Price :**',["Select an option...",'20,000 to 29,000', '30,000 to 39,000', '40,000 to 59,000',
       '60,000 to 69,000', 'less than 20,000', 'more than 69,000'])
    if VehiclePrice!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_VehiclePrice=["Select an option...",'20,000 to 29,000', '30,000 to 39,000', '40,000 to 59,000',
       '60,000 to 69,000', 'less than 20,000', 'more than 69,000']
    VehiclePrice_index=lst_VehiclePrice.index(VehiclePrice)-1
    PastNumberOfClaims=st.selectbox('**Past Number of Claims :**',["Select an option...",'1', '2 to 4', 'more than 4', 'none'])
    if PastNumberOfClaims!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_PastNumberOfClaims=["Select an option...",'1', '2 to 4', 'more than 4', 'none']
    PastNumberOfClaims_index=lst_PastNumberOfClaims.index(PastNumberOfClaims)-1
    AgeOfVehicle=st.selectbox('**Age of Vehicle :**',["Select an option...",'2 years', '3 years', '4 years', '5 years', '6 years', '7 years',
       'more than 7', 'new'])
    if AgeOfVehicle!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_AgeOfVehicle=["Select an option...",'2 years', '3 years', '4 years', '5 years', '6 years', '7 years',
       'more than 7', 'new']
    AgeOfVehicle_index=lst_AgeOfVehicle.index(AgeOfVehicle)-1
    AgeOfPolicyHolder=st.selectbox('**Age of PolicyHolder :**',["Select an option...",'16 to 17', '18 to 20', '21 to 25', '26 to 30', '31 to 35',
       '36 to 40', '41 to 50', '51 to 65', 'over 65'])
    if  AgeOfPolicyHolder!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_AgeOfPolicyHolder=["Select an option...",'16 to 17', '18 to 20', '21 to 25', '26 to 30', '31 to 35',
       '36 to 40', '41 to 50', '51 to 65', 'over 65']
    AgeOfPolicyHolder_index=lst_AgeOfPolicyHolder.index(AgeOfPolicyHolder)-1
    AgentType=st.selectbox('**Agent Type :**',["Select an option...",'External', 'Internal'])
    if AgentType!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_AgentType=["Select an option...",'External', 'Internal']
    AgentType_index=lst_AgentType.index(AgentType)-1
    AddressChangeClaim=st.selectbox('**Address Change Claim :**',["Select an option...",'1 year', '2 to 3 years', '4 to 8 years', 'no change',
       'under 6 months'])
    if AddressChangeClaim!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_AddressChangeClaim=["Select an option...",'1 year', '2 to 3 years', '4 to 8 years', 'no change',
       'under 6 months']
    AddressChangeClaim_index=lst_AddressChangeClaim.index(AddressChangeClaim)-1
    BasePolicy=st.selectbox('**Base Policy :**',["Select an option...",'All Perils', 'Collision', 'Liability'])
    if BasePolicy!= "Select an option...":
        pass
    else:
        st.write("Please select an option.")
    lst_BasePolicy=["Select an option...",'All Perils', 'Collision', 'Liability']
    BasePolicy_index=lst_BasePolicy.index(BasePolicy)-1
    features=[year,Make_index,AccidentArea_index,Sex_index,Age,Fault_index,PolicyType_index,VehicleCategory_index,VehiclePrice_index,
                      PastNumberOfClaims_index,AgeOfVehicle_index,AgeOfPolicyHolder_index,AgentType_index,AddressChangeClaim_index,BasePolicy_index]
    scaler = pickle.load(open('ScalerMinMax (1).sav', 'rb'))
    model = pickle.load(open('GB_model (1).sav', 'rb'))
    pred = st.button(":red[**PREDIT**]")
    if pred:
        result = model.predict(scaler.transform([features]))
        if result == 0:
            st.success("**✅ Fraud Not Detected**")
        else:
            st.error("**🚨Fraud Dectected**")
        # --- Page 3: About---
def About():
    st.title('📌**About the Project**')

    img2 = Image.open('fraud detection.jpg')
    st.sidebar.image(img2, width=800)

    st.write("This application Detect the Vehicle insurance fraud based on the user given input features")
    st.title("📄Dataset Details")
    st.write("The dataset used in this project was sourced from kaggle")
    Dataset_link="https://www.kaggle.com/datasets/khusheekapoor/vehicle-insurance-fraud-detection"
    st.markdown(f'[🌎 Dataset Link : ]({Dataset_link})',unsafe_allow_html=True)
    st.write("For the detailed source code")
    Colab_link='https://colab.research.google.com/drive/1t7F2Wo-1pzSQu3fhgpD54Z49dcYV74AD#scrollTo=5fPZg5XbPHZB'
    st.markdown(f'[🌎 Colab Link : ]({Colab_link})', unsafe_allow_html=True)

# --- Main navigation ---
pages = [
    st.Page(home_page, title="Home"),
    st.Page(prediction_page, title="Prediction"),
    st.Page(About, title="About"),
]
with st.sidebar:
    selected = st.navigation(pages, position="sidebar", expanded=True)

selected.run()