import streamlit as st
from agent_config.tools import airline
from datetime import datetime, timedelta
import random

class RebookingAgent:
    def __init__(self):
        self.available_flights = [
            {"flight_id": "AA456", "departure": "08:30", "arrival": "11:45", "price": "$299"},
            {"flight_id": "UA789", "departure": "14:20", "arrival": "17:35", "price": "$325"},
            {"flight_id": "DL123", "departure": "19:15", "arrival": "22:30", "price": "$289"},
            {"flight_id": "SW567", "departure": "06:45", "arrival": "09:55", "price": "$199"},
        ]
    
    def analyze_booking(self, booking_id):
        """Agent analyzes the booking and determines rebooking options"""
        st.info("🤖 **Agent is analyzing your booking...**")
        
        # Simulate agent thinking
        progress = st.progress(0)
        for i in range(100):
            progress.progress(i + 1)
        
        # Look up booking
        booking_result = airline.lookup_booking(booking_id)
        
        if "error" in booking_result:
            st.error(f"❌ {booking_result['error']}")
            return None
        
        st.success("✅ **Booking found and analyzed!**")
        st.json(booking_result)
        
        return booking_result
    
    def find_alternatives(self, original_booking):
        """Agent finds alternative flights"""
        st.info("🔍 **Agent is searching for alternative flights...**")
        
        # Simulate search
        progress = st.progress(0)
        for i in range(100):
            progress.progress(i + 1)
        
        st.success("✈️ **Found available alternatives:**")
        
        for i, flight in enumerate(self.available_flights):
            col1, col2, col3, col4, col5 = st.columns([2, 2, 2, 2, 1])
            
            with col1:
                st.write(f"**{flight['flight_id']}**")
            with col2:
                st.write(f"Departs: {flight['departure']}")
            with col3:
                st.write(f"Arrives: {flight['arrival']}")
            with col4:
                st.write(f"Price: {flight['price']}")
            with col5:
                if st.button("Select", key=f"select_{i}"):
                    return flight
        
        return None
    
    def process_rebooking(self, booking_id, customer_id, new_flight_id):
        """Agent processes the rebooking"""
        st.info("🔄 **Agent is processing your rebooking...**")
        
        # Show agent steps
        steps = [
            "Checking seat availability...",
            "Verifying fare rules...",
            "Processing payment adjustment...",
            "Updating reservation system...",
            "Generating new boarding pass..."
        ]
        
        for step in steps:
            st.write(f"⏳ {step}")
            progress = st.progress(0)
            for i in range(100):
                progress.progress(i + 1)
            st.write("✅ Complete")
        
        # Process actual rebooking
        result = airline.process_rebooking(booking_id, customer_id, new_flight_id)
        
        if "error" in result:
            st.error(f"❌ {result['error']}")
            return False
        
        st.success("🎉 **Rebooking completed successfully!**")
        st.balloons()
        
        # Show confirmation
        st.markdown("### 📧 Confirmation Details")
        st.info(f"""
        **New Flight:** {new_flight_id}
        **Status:** Confirmed
        **Boarding Pass:** Will be sent to your email
        **Check-in:** Available 24 hours before departure
        
        **Next Steps:**
        1. Check your email for updated itinerary
        2. Arrive at airport 2 hours early for domestic flights
        3. Have a great trip! ✈️
        """)
        
        return True
    
    def run_rebooking_flow(self):
        """Main agent flow for rebooking"""
        st.markdown("### 🤖 Intelligent Rebooking Assistant")
        st.markdown("*Let me help you rebook your flight step by step*")
        
        # Step 1: Get booking info
        if 'rebooking_step' not in st.session_state:
            st.session_state.rebooking_step = 1
        
        if st.session_state.rebooking_step == 1:
            st.markdown("#### Step 1: Booking Information")
            booking_id = st.text_input("Please provide your booking reference:", key="agent_booking_id")
            customer_id = st.text_input("Customer ID (for verification):", key="agent_customer_id")
            
            if st.button("🔍 Analyze Booking") and booking_id and customer_id:
                booking_result = self.analyze_booking(booking_id)
                if booking_result:
                    st.session_state.booking_data = {
                        'booking_id': booking_id,
                        'customer_id': customer_id,
                        'booking_result': booking_result
                    }
                    st.session_state.rebooking_step = 2
                    st.experimental_rerun()
        
        elif st.session_state.rebooking_step == 2:
            st.markdown("#### Step 2: Choose Alternative Flight")
            st.markdown("*Based on your original booking, here are the best options:*")
            
            selected_flight = self.find_alternatives(st.session_state.booking_data['booking_result'])
            
            if selected_flight:
                st.session_state.selected_flight = selected_flight
                st.session_state.rebooking_step = 3
                st.experimental_rerun()
        
        elif st.session_state.rebooking_step == 3:
            st.markdown("#### Step 3: Confirmation")
            
            booking_data = st.session_state.booking_data
            selected_flight = st.session_state.selected_flight
            
            st.markdown(f"""
            **Original Booking:** {booking_data['booking_id']}
            **New Flight:** {selected_flight['flight_id']}
            **Departure:** {selected_flight['departure']}
            **Arrival:** {selected_flight['arrival']}
            **Price:** {selected_flight['price']}
            """)
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("✅ Confirm Rebooking", type="primary"):
                    success = self.process_rebooking(
                        booking_data['booking_id'],
                        booking_data['customer_id'],
                        selected_flight['flight_id']
                    )
                    if success:
                        st.session_state.rebooking_step = 4
            
            with col2:
                if st.button("🔙 Go Back"):
                    st.session_state.rebooking_step = 2
                    st.experimental_rerun()
        
        elif st.session_state.rebooking_step == 4:
            st.markdown("#### ✅ Rebooking Complete!")
            if st.button("🆕 Start New Rebooking"):
                # Reset the flow
                for key in ['rebooking_step', 'booking_data', 'selected_flight']:
                    if key in st.session_state:
                        del st.session_state[key]
                st.experimental_rerun()