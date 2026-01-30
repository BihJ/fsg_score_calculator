import streamlit as st

st.title("Score Calculator FS26")

options = [
    "Skidpad manuell",
    "Acceleration manuell",
    "Autocross manuell",
    "Endurance manuell",
    "Skidpad driverless",
    "Acceleration driverless",
    "Autocross driverless",
    "Trackdrive",
    "Efficency"
]

selected = st.selectbox("Wählen Sie einen Test:", options)

k1 = 1.35
P_max = 50
P_min = 2.5

if selected == "Acceleration manuell":
    k1 = 1.7
elif selected == "Autocross manuell":
    k1 = 1.4
elif selected == "Endurance manuell":
    k1 = 1.5
else:
    k1 = 1.35

if selected == "Acceleration manuell":
    P_max = 50
elif selected == "Autocross manuell":
    P_max = 100
elif selected == "Endurance manuell":
    P_max = 250
elif selected == "Skidpad driverless":
    P_max = 75
elif selected == "Acceleration driverless":
    P_max = 75
elif selected == "Autocross driverless":
    P_max = 100
elif selected == "Trackdrive":
    P_max = 200
elif selected == "Efficency":
    P_max = 75
else:
    P_max = 50

if selected == "Acceleration manuell":
    P_min = 2.5
elif selected == "Autocross manuell":
    P_min = 10
elif selected == "Endurance manuell":
    P_min = 25
elif selected == "Skidpad driverless":
    P_min = 3.75
elif selected == "Acceleration driverless":
    P_min = 3.75
else:
    P_min = 2.5

st.divider()

if selected in ["Skidpad driverless", "Acceleration driverless"]:
    n_all = st.number_input("N_all:", value=0.0, step=0.1, format="%.2f")
    r_team = st.number_input("R_team:", value=0.0, step=0.1, format="%.2f")
    
    if st.button("Score berechnen"):
        if n_all > 0:
            score = P_max * ((n_all + 1 - r_team) / n_all)
            st.success(f"**Score: {round(score, 2)}**")
        else:
            st.error("N_all muss größer als 0 sein")

elif selected == "Trackdrive":
    t_team = st.number_input("T_team:", value=0.0, step=0.1, format="%.2f")
    t_max = st.number_input("T_max:", value=0.0, step=0.1, format="%.2f")
    
    if st.button("Score berechnen"):
        if t_team > 0 and t_max > 0:
            t_max_new = 2 * t_max
            score = 0.75 * P_max * ((t_max_new / t_team) - 1)
            st.success(f"**Score: {round(score, 2)}**")
        else:
            st.error("T_team und T_max müssen größer als 0 sein")

elif selected == "Efficency":
    ef_Tteam = st.number_input("T_Team:", value=0.0, step=0.1, format="%.2f")
    ef_Tmin = st.number_input("T_min:", value=0.0, step=0.1, format="%.2f")
    ef_Eteam = st.number_input("E_Team:", value=0.0, step=0.1, format="%.2f")
    ef_Emin = st.number_input("E_min:", value=0.0, step=0.1, format="%.2f")
    
    if st.button("Score berechnen"):
        if ef_Tteam > 0 and ef_Tmin > 0 and ef_Eteam > 0 and ef_Emin > 0:
            ef_team = ef_Tteam**2 * ef_Eteam
            ef_min = ef_Tmin**2 * ef_Emin
            ef_max = 2 * ef_min
            score = P_max * ((ef_max - ef_team) / (ef_max - ef_min))**2
            st.success(f"**Score: {round(score, 2)}**")
        else:
            st.error("Alle Werte müssen größer als 0 sein")

else:
    t_team = st.number_input("T_team:", value=0.0, step=0.1, format="%.2f")
    t_min = st.number_input("T_min:", value=0.0, step=0.1, format="%.2f")
    
    if t_min > 0:
        t_max = k1 * t_min
        st.text_input("T_max:", value=f"{t_max:.2f}", disabled=True)
    else:
        st.text_input("T_max:", value="", disabled=True)
    
    if st.button("Score berechnen"):
        if t_min > 0 and t_team > 0:
            t_max = k1 * t_min
            score = (P_max - P_min) * ((t_max - t_team) / (t_max - t_min))**2 + P_min
            st.success(f"**Score: {round(score, 2)}**")
        else:
            st.error("T_team und T_min müssen größer als 0 sein")
