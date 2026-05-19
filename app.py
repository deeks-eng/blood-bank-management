import streamlit as st
import pandas as pd
import mysql.connector

# =====================================================
# DATABASE CONNECTION
# =====================================================

conn = mysql.connector.connect(
    host="127.0.0.1",
    port=3307,
    user="root",
    password="",
    database="bloodbank"
)

c = conn.cursor()

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Blood Bank System",
    page_icon="🩸",
    layout="wide"
)

# =====================================================
# TITLE
# =====================================================

st.title("🩸 Blood Bank Management System")
st.markdown("---")

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "Dashboard",
        "Donor Registration",
        "View Donors",
        "Search Donor",
        "Update Donor",
        "Delete Donor",
        "About"
    ]
)

# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    st.header("🏠 Home Page")

    st.subheader("Welcome to Blood Bank Management System")

    st.write(
        """
        This system helps hospitals and blood banks:

        - Register blood donors
        - Search donors by blood group
        - Update donor records
        - Delete donor records
        - Manage blood bank data efficiently
        """
    )

    st.image(
        "https://images.unsplash.com/photo-1615461066841-6116e61058f4",
        use_container_width=True
    )

# =====================================================
# DASHBOARD PAGE
# =====================================================

elif page == "Dashboard":

    st.header("📊 Dashboard")

    # Total donors
    c.execute("SELECT COUNT(*) FROM donors")
    total_donors = c.fetchone()[0]

    # Blood group counts
    c.execute("SELECT COUNT(*) FROM donors WHERE blood='O+'")
    op_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM donors WHERE blood='A+'")
    ap_count = c.fetchone()[0]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Donors", total_donors)

    with col2:
        st.metric("O+ Donors", op_count)

    with col3:
        st.metric("A+ Donors", ap_count)

    st.markdown("---")

    st.subheader("📈 Blood Group Distribution")

    c.execute("""
        SELECT blood, COUNT(*) 
        FROM donors 
        GROUP BY blood
    """)

    data = c.fetchall()

    df = pd.DataFrame(
        data,
        columns=["Blood Group", "Count"]
    )

    st.bar_chart(df.set_index("Blood Group"))

# =====================================================
# DONOR REGISTRATION PAGE
# =====================================================

elif page == "Donor Registration":

    st.header("🧑 Donor Registration Form")

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input("Enter Name")

        age = st.number_input(
            "Enter Age",
            min_value=18,
            max_value=65
        )

        blood = st.selectbox(
            "Select Blood Group",
            ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
        )

    with col2:

        city = st.text_input("Enter City")

        phone = st.text_input("Enter Phone Number")

        gender = st.selectbox(
            "Select Gender",
            ["Male", "Female", "Other"]
        )

    if st.button("Register Donor"):

        if name == "" or city == "" or phone == "":

            st.error("Please fill all fields")

        else:

            c.execute("""
                INSERT INTO donors
                (name, age, blood, city, phone)
                VALUES (%s, %s, %s, %s, %s)
            """, (name, age, blood, city, phone))

            conn.commit()

            st.success(f"{name} Registered Successfully ✅")

# =====================================================
# VIEW DONORS PAGE
# =====================================================

elif page == "View Donors":

    st.header("📋 Donor List")

    c.execute("SELECT * FROM donors")

    data = c.fetchall()

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Name",
            "Age",
            "Blood Group",
            "City",
            "Phone"
        ]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

# =====================================================
# SEARCH DONOR PAGE
# =====================================================

elif page == "Search Donor":

    st.header("🔍 Search Donor by Blood Group")

    blood_search = st.selectbox(
        "Select Blood Group",
        ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
    )

    if st.button("Search"):

        c.execute("""
            SELECT * FROM donors
            WHERE blood = %s
        """, (blood_search,))

        data = c.fetchall()

        if len(data) == 0:

            st.warning("No donors found")

        else:

            df = pd.DataFrame(
                data,
                columns=[
                    "ID",
                    "Name",
                    "Age",
                    "Blood Group",
                    "City",
                    "Phone"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True
            )

# =====================================================
# UPDATE DONOR PAGE
# =====================================================

elif page == "Update Donor":

    st.header("✏️ Update Donor Details")

    donor_id = st.number_input(
        "Enter Donor ID",
        min_value=1
    )

    name = st.text_input("New Name")

    age = st.number_input(
        "New Age",
        min_value=18,
        max_value=65
    )

    blood = st.selectbox(
        "New Blood Group",
        ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
    )

    city = st.text_input("New City")

    phone = st.text_input("New Phone")

    if st.button("Update"):

        c.execute("""
            UPDATE donors
            SET
                name=%s,
                age=%s,
                blood=%s,
                city=%s,
                phone=%s
            WHERE id=%s
        """, (
            name,
            age,
            blood,
            city,
            phone,
            donor_id
        ))

        conn.commit()

        st.success("Donor updated successfully ✅")

# =====================================================
# DELETE DONOR PAGE
# =====================================================

elif page == "Delete Donor":

    st.header("🗑️ Delete Donor")

    donor_id = st.number_input(
        "Enter Donor ID to delete",
        min_value=1
    )

    if st.button("Delete"):

        c.execute("""
            DELETE FROM donors
            WHERE id=%s
        """, (donor_id,))

        conn.commit()

        st.success("Donor deleted successfully ✅")

# =====================================================
# ABOUT PAGE
# =====================================================

elif page == "About":

    st.header("ℹ️ About Project")

    st.write(
        """
        ### Blood Bank Management System

        This DBMS project was developed using:

        - Python
        - Streamlit
        - MySQL
        - Pandas

        Features included:

        ✅ Donor Registration  
        ✅ Search Donor  
        ✅ Update Records  
        ✅ Delete Records  
        ✅ Dashboard Analytics  
        ✅ Blood Group Management  
        """
    )

# =====================================================
# CLOSE CONNECTION
# =====================================================

conn.close()