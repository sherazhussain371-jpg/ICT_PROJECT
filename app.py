import streamlit as st

# Set the page configuration to 'wide' to better accommodate the sidebar
st.set_page_config(page_title="Mechanical Utility App", layout="wide", page_icon="⚙️")

# --- SIDEBAR: Profile & Navigation ---
with st.sidebar:
    st.title("⚙️ MechUtils")
    st.markdown("---")
    st.markdown("### **Developer Profile**")
    st.markdown("**Name:** Sheraz Hussain")
    st.markdown("**Roll Number:** 25-ME-72")
    st.markdown("---")
    
    # Navigation Radio Buttons
    page = st.radio("Select Tool:", ["🔄 Unit Converter", "🧱 Material Density Checker"])

# --- MAIN PAGE CONTENT ---

if page == "🔄 Unit Converter":
    st.title("Unit Converter")
    st.write("Convert common mechanical engineering units.")
    
    category = st.selectbox("Select Measurement Category", ["Force", "Pressure", "Work/Energy"])

    # Define conversion factors relative to a base unit
    if category == "Force":
        units = {"Newtons (N)": 1.0, "Pounds-force (lbf)": 0.224809, "Kilogram-force (kgf)": 0.101972}
    elif category == "Pressure":
        units = {"Pascals (Pa)": 1.0, "Kilopascals (kPa)": 0.001, "Megapascals (MPa)": 1e-6, "Bar": 1e-5, "PSI": 0.000145038}
    else: # Work/Energy
        units = {"Joules (J)": 1.0, "Kilojoules (kJ)": 0.001, "Calories (cal)": 0.239006, "BTU": 0.000947817}

    col1, col2 = st.columns(2)
    with col1:
        from_unit = st.selectbox("From Unit", list(units.keys()))
        input_val = st.number_input("Value to Convert", value=1.0)
    with col2:
        to_unit = st.selectbox("To Unit", list(units.keys()))

    # Calculate conversion
    base_val = input_val / units[from_unit]
    result = base_val * units[to_unit]

    st.success(f"**Result:** {input_val} {from_unit} = {result:.4f} {to_unit}")

elif page == "🧱 Material Density Checker":
    st.title("Material Density Checker")
    st.write("Check the standard densities of common engineering materials.")
    
    # Dictionary of standard materials and their densities
    densities = {
        "Steel (Carbon)": {"kg/m³": 7850, "g/cm³": 7.85},
        "Aluminum Alloy": {"kg/m³": 2700, "g/cm³": 2.70},
        "Copper": {"kg/m³": 8960, "g/cm³": 8.96},
        "Titanium": {"kg/m³": 4500, "g/cm³": 4.50},
        "Brass": {"kg/m³": 8530, "g/cm³": 8.53},
        "Cast Iron": {"kg/m³": 7200, "g/cm³": 7.20},
        "Stainless Steel (304)": {"kg/m³": 8000, "g/cm³": 8.00}
    }

    material = st.selectbox("Select a Material", list(densities.keys()))

    st.info(f"**Standard Density values for {material}:**")
    
    col3, col4 = st.columns(2)
    with col3:
        st.metric(label="Kilograms per cubic meter", value=f"{densities[material]['kg/m³']} kg/m³")
    with col4:
        st.metric(label="Grams per cubic centimeter", value=f"{densities[material]['g/cm³']} g/cm³")
