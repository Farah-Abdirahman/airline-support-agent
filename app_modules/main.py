import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import streamlit as st
from agent_config.tools import airline
from agent_config.rebooking_agent import RebookingAgent

def main():
    st.set_page_config(
        page_title="Airline Customer Support",
        page_icon="✈️",
        layout="wide"
    )
    
    # Check if rebooking agent should be shown
    if st.session_state.get('show_rebooking_agent', False):
        agent = RebookingAgent()
        agent.run_rebooking_flow()
        
        if st.button("← Back to Main Menu"):
            st.session_state.show_rebooking_agent = False
            st.experimental_rerun()
        return
    
    st.title("✈️ Airline Customer Support")
    st.markdown("### Get help with flights, bookings, refunds, and rebooking")
    st.markdown("---")
    
    # Simple text input for queries
    user_input = st.text_input("Describe your issue or request:", placeholder="e.g., My flight AA123 was canceled, I need a refund")
    
    if st.button("Get Help") and user_input:
        st.markdown("### 🤖 Assistant Response:")
        
        # Simple keyword-based routing for demo
        if "flight" in user_input.lower() and any(word in user_input.lower() for word in ["status", "check"]):
            # Extract flight number if possible
            words = user_input.split()
            flight_id = None
            for word in words:
                if len(word) >= 4 and any(c.isalpha() for c in word) and any(c.isdigit() for c in word):
                    flight_id = word.upper()
                    break
            
            if flight_id:
                result = airline.check_flight_status(flight_id)
                if "error" in result:
                    st.error(result["error"])
                else:
                    st.success(f"Flight Status for {flight_id}:")
                    st.json(result)
            else:
                st.info("Please provide a flight number (e.g., AA123)")
        
        elif "booking" in user_input.lower() or "reservation" in user_input.lower():
            st.info("To look up your booking, please provide your booking reference.")
            booking_ref = st.text_input("Booking Reference:", key="booking_lookup")
            if booking_ref:
                result = airline.lookup_booking(booking_ref)
                if "error" in result:
                    st.error(result["error"])
                else:
                    st.success("Booking Details:")
                    st.json(result)
        
        elif "refund" in user_input.lower():
            st.info("To process a refund, please provide your booking details.")
            col1, col2 = st.columns(2)
            with col1:
                booking_id = st.text_input("Booking ID:", key="refund_booking")
            with col2:
                customer_id = st.text_input("Customer ID:", key="refund_customer")
            
            if booking_id and customer_id:
                result = airline.process_refund(booking_id, customer_id)
                if "error" in result:
                    st.error(result["error"])
                else:
                    st.success("Refund Status:")
                    st.json(result)
        
        elif "rebook" in user_input.lower() or "change" in user_input.lower():
            st.session_state.show_rebooking_agent = True
            st.experimental_rerun()
        
        else:
            st.info("💬 I can help you with:")
            st.markdown("""
            - **Flight Status**: "Check flight AA123 status"
            - **Booking Lookup**: "Look up my booking"
            - **Refunds**: "I need a refund for my canceled flight"
            - **Rebooking**: "Rebook my flight to a different date"
            - **Claims**: "Submit compensation claim"
            """)
    
    # Quick action buttons
    st.markdown("### Quick Actions")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("✈️ Check Flight Status"):
            st.session_state.action = "flight_status"
    
    with col2:
        if st.button("🎫 Lookup Booking"):
            st.session_state.action = "lookup_booking"
    
    with col3:
        if st.button("💰 Request Refund"):
            st.session_state.action = "refund"
    
    with col4:
        if st.button("🔄 Rebook Flight"):
            st.session_state.show_rebooking_agent = True
            st.experimental_rerun()
    
    # Handle quick actions
    if hasattr(st.session_state, 'action'):
        if st.session_state.action == "flight_status":
            st.markdown("#### Check Flight Status")
            flight_id = st.text_input("Flight Number (e.g., AA123):", key="quick_flight")
            if flight_id:
                result = airline.check_flight_status(flight_id)
                st.json(result)
        
        elif st.session_state.action == "lookup_booking":
            st.markdown("#### Lookup Booking")
            booking_id = st.text_input("Booking Reference:", key="quick_booking")
            if booking_id:
                result = airline.lookup_booking(booking_id)
                st.json(result)

if __name__ == "__main__":
    main()
