import streamlit as st
import qrcode
from io import BytesIO
import uuid

# -----------------------------
# PAGE CONFIG (UI POLISH)
# -----------------------------
st.set_page_config(
    page_title="Metro & Cab Booking",
    page_icon="🚇",
    layout="centered"
)

# -----------------------------
# SESSION STATE INIT
# -----------------------------
if "metro_booked" not in st.session_state:
    st.session_state.metro_booked = False

if "cab_choice" not in st.session_state:
    st.session_state.cab_choice = "No"

# -----------------------------
# QR GENERATION
# -----------------------------
def generate_qr(data):
    qr = qrcode.QRCode(version=1, box_size=8, border=3)
    qr.add_data(data)
    qr.make(fit=True)
    return qr.make_image(fill_color="black", back_color="white")

# -----------------------------
# HEADER
# -----------------------------
st.markdown(
    """
    <h1 style='text-align:center;'>🚇 Metro & 🚕 Cab Booking</h1>
    <p style='text-align:center;color:gray;'>Fast • Simple • Smart Travel</p>
    """,
    unsafe_allow_html=True
)

st.divider()

# -----------------------------
# METRO BOOKING CARD
# -----------------------------
st.subheader("🎟️ Metro Ticket Booking")

stations = ["Ameerpet", "Miyapur", "LB Nagar", "KPHB", "JNTU"]

with st.container():
    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Passenger Name")
        source = st.selectbox("Source Station", stations)

    with col2:
        destination = st.selectbox("Destination Station", stations)
        no_tickets = st.number_input("Tickets", min_value=1, value=1)

price_per_ticket = 30
metro_fare = no_tickets * price_per_ticket

st.info(f"💰 Metro Fare: ₹{metro_fare}")

if st.button("🎟️ Confirm Metro Booking", use_container_width=True):
    if name.strip() == "":
        st.error("Passenger name is required")
    elif source == destination:
        st.error("Source and destination must be different")
    else:
        booking_id = str(uuid.uuid4())[:8]

        qr_text = f"""
        Booking ID: {booking_id}
        Name: {name}
        From: {source}
        To: {destination}
        Tickets: {no_tickets}
        Fare: ₹{metro_fare}
        """

        img = generate_qr(qr_text)
        buf = BytesIO()
        img.save(buf, format="PNG")

        st.session_state.metro_booked = True
        st.session_state.metro_details = {
            "booking_id": booking_id,
            "name": name,
            "source": source,
            "destination": destination,
            "tickets": no_tickets,
            "fare": metro_fare,
            "qr": buf.getvalue()
        }

        st.success("✅ Metro Ticket Booked Successfully")

# -----------------------------
# METRO DETAILS
# -----------------------------
if st.session_state.metro_booked:
    st.divider()
    details = st.session_state.metro_details

    st.subheader("🚇 Your Metro Ticket")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.write(f"**Booking ID:** {details['booking_id']}")
        st.write(f"**Passenger:** {details['name']}")
        st.write(f"**Route:** {details['source']} ➝ {details['destination']}")
        st.write(f"**Tickets:** {details['tickets']}")
        st.write(f"**Fare Paid:** ₹{details['fare']}")

    with col2:
        st.image(details["qr"], width=160)

    st.divider()

    # -----------------------------
    # CAB SECTION
    # -----------------------------
    st.subheader("🚕 Last-Mile Cab Service")

    st.session_state.cab_choice = st.radio(
        "Do you want to book a cab?",
        ["No", "Yes"],
        horizontal=True,
        index=0 if st.session_state.cab_choice == "No" else 1
    )

    if st.session_state.cab_choice == "Yes":
        col1, col2 = st.columns(2)

        with col1:
            drop_location = st.text_input("Drop Location")

        with col2:
            distance = st.selectbox("Distance (KM)", [1, 2, 3, 5, 10])

        cab_fare = distance * 100
        st.info(f"🚕 Cab Fare: ₹{cab_fare}")

        if st.button("🚖 Confirm Cab Booking", use_container_width=True):
            if drop_location.strip() == "":
                st.error("Drop location required")
            else:
                st.success("✅ Cab Booked Successfully")

                st.subheader("🚕 Cab Details")
                st.write(f"**Pickup:** {details['destination']} Metro Station")
                st.write(f"**Drop:** {drop_location}")
                st.write(f"**Distance:** {distance} KM")
                st.write(f"**Fare:** ₹{cab_fare}")

    else:
        st.success("🎉 Booking Completed — Have a Safe Journey!")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown(
    "<hr><p style='text-align:center;color:gray;'>© 2025 Smart Transit App</p>",
    unsafe_allow_html=True
)
