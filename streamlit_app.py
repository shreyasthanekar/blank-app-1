import streamlit as st

st.title("🎈 My new app")
st.title("BMI Calculator")
weight=st.number_input("enter your weight(kg):",min_value=0.0,format="%.2f")
height_unit=st.radio("select your height unit:",["cm","m","ft"])
height=st.number_input(f"enter your height({height_unit}):",
                       min_value=0.0,format="%.2f")

if st.button("calculate BMI"):
    try:
        if height_unit=="cm":
            height_m=height/100
        elif height_unit=="ft":
            height_m=height/3.28
        else:
            height_m=height
        if height_m<0:
            st.error("height must be greater than 0")
        else:
            BMI=weight/(height_m**2)
            st.success(f"your BMI is {BMI:.2f}")

            if BMI<16:
               st.error("you are extremely UnderWeight")
            elif 16.5<=BMI<18.5:
               st.warning("you are Underweight")
            elif 18.5<=BMI<25:
               st.success("you are Healthy")
            elif 25<=BMI<30:
               st.warning("you are OverWeight")
    except:
        st.error("please enter valid numerical values")
