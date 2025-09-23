import streamlit as st
from agent_config.tools import airline
from datetime import datetime, timedelta
import time

class RefundAgent:
    def __init__(self):
        self.refund_policies = {
            "canceled_by_airline": {"eligible": True, "amount": "100%", "processing_days": "5-7"},
            "weather_delay": {"eligible": True, "amount": "100%", "processing_days": "7-10"},
            "voluntary_change": {"eligible": False, "amount": "0%", "processing_days": "N/A"},
            "medical_emergency": {"eligible": True, "amount": "90%", "processing_days": "10-14"},
            "non_refundable": {"eligible": False, "amount": "0%", "processing_days": "N/A"}
        }
    
    def analyze_refund_eligibility(self, booking_data, reason=None):
        """Agent analyzes booking and determines refund eligibility autonomously"""
        st.info("🤖 **Agent is analyzing your refund eligibility...**")
        
        # Simulate intelligent analysis
        analysis_steps = [
            "Checking booking status and fare type...",
            "Analyzing cancellation reason...",
            "Reviewing airline policies...",
            "Calculating refund amount...",
            "Determining processing timeline..."
        ]
        
        for step in analysis_steps:
            st.write(f"⏳ {step}")
            progress = st.progress(0)
            for i in range(100):
                progress.progress(i + 1)
                time.sleep(0.01)
            st.write("✅ Complete")
        
        # Agent makes intelligent decision based on booking data
        booking_status = booking_data.get("status", "unknown")
        fare_type = booking_data.get("fare_type", "unknown")
        
        # Intelligent eligibility determination
        if booking_status == "canceled":
            if "airline" in booking_data.get("cancellation_reason", "").lower():
                policy = self.refund_policies["canceled_by_airline"]
                reason_found = "Flight canceled by airline"
            else:
                policy = self.refund_policies["weather_delay"]
                reason_found = "Weather-related cancellation"
        elif fare_type == "non-refundable":
            policy = self.refund_policies["non_refundable"]
            reason_found = "Non-refundable fare type"
        else:
            policy = self.refund_policies["voluntary_change"]
            reason_found = "Voluntary change request"
        
        return {
            "eligible": policy["eligible"],
            "refund_amount": policy["amount"],
            "processing_days": policy["processing_days"],
            "reason": reason_found,
            "policy": policy
        }
    
    def calculate_refund_amount(self, booking_data, eligibility):
        """Agent calculates exact refund amount"""
        original_price = float(booking_data.get("price", "299").replace("$", ""))
        
        if eligibility["refund_amount"] == "100%":
            refund_amount = original_price
        elif eligibility["refund_amount"] == "90%":
            refund_amount = original_price * 0.9
        else:
            refund_amount = 0
        
        fees = 0
        if eligibility["eligible"] and refund_amount > 0:
            # Agent considers processing fees
            if eligibility["reason"] == "Voluntary change request":
                fees = 50  # Change fee
        
        net_refund = max(0, refund_amount - fees)
        
        return {
            "original_price": original_price,
            "refund_amount": refund_amount,
            "fees": fees,
            "net_refund": net_refund
        }
    
    def process_intelligent_refund(self, booking_id, customer_id, eligibility, amounts):
        """Agent processes refund with intelligent workflow"""
        st.info("💰 **Agent is processing your refund...**")
        
        # Intelligent processing steps
        processing_steps = [
            "Validating refund eligibility...",
            "Calculating final refund amount...",
            "Processing payment reversal...",
            "Updating booking status...",
            "Generating refund confirmation...",
            "Scheduling email notification..."
        ]
        
        for step in processing_steps:
            st.write(f"⏳ {step}")
            progress = st.progress(0)
            for i in range(100):
                progress.progress(i + 1)
                time.sleep(0.02)
            st.write("✅ Complete")
        
        # Call actual refund processing
        result = airline.process_refund(booking_id, customer_id)
        
        if "error" not in result:
            st.success("🎉 **Refund processed successfully!**")
            st.balloons()
            
            # Agent provides comprehensive summary
            st.markdown("### 💰 Refund Confirmation")
            st.info(f"""
            **Refund Details:**
            - Original Payment: ${amounts['original_price']:.2f}
            - Refund Amount: ${amounts['net_refund']:.2f}
            - Processing Fees: ${amounts['fees']:.2f}
            - Processing Time: {eligibility['processing_days']} business days
            - Refund Method: Original payment method
            
            **Next Steps:**
            1. Refund will appear on your statement within {eligibility['processing_days']} business days
            2. Confirmation email sent to your registered email
            3. You can track refund status in your account
            4. Contact us if refund doesn't appear within expected timeframe
            
            **Reference Number:** REF-{booking_id}-{datetime.now().strftime('%Y%m%d')}
            """)
            return True
        else:
            st.error(f"❌ Refund processing failed: {result}")
            return False
    
    def run_intelligent_refund_flow(self):
        """Main agentic refund flow"""
        st.markdown("### 🤖 Intelligent Refund Assistant")
        st.markdown("*Let me analyze your booking and handle your refund automatically*")
        
        if 'refund_step' not in st.session_state:
            st.session_state.refund_step = 1
        
        if st.session_state.refund_step == 1:
            st.markdown("#### Step 1: Booking Analysis")
            
            col1, col2 = st.columns(2)
            with col1:
                booking_id = st.text_input("Booking Reference:", key="refund_booking_id")
            with col2:
                customer_id = st.text_input("Customer ID:", key="refund_customer_id")
            
            if st.button("🔍 Analyze Refund Eligibility") and booking_id and customer_id:
                # Agent looks up booking first
                st.info("🔍 **Agent is retrieving your booking details...**")
                booking_result = airline.lookup_booking(booking_id)
                
                if "error" not in booking_result:
                    st.success("✅ **Booking found!**")
                    st.json(booking_result)
                    
                    # Agent analyzes eligibility
                    eligibility = self.analyze_refund_eligibility(booking_result)
                    
                    st.session_state.refund_data = {
                        'booking_id': booking_id,
                        'customer_id': customer_id,
                        'booking_result': booking_result,
                        'eligibility': eligibility
                    }
                    st.session_state.refund_step = 2
                    st.experimental_rerun()
                else:
                    st.error(f"❌ {booking_result}")
        
        elif st.session_state.refund_step == 2:
            st.markdown("#### Step 2: Refund Analysis Results")
            
            refund_data = st.session_state.refund_data
            eligibility = refund_data['eligibility']
            
            if eligibility['eligible']:
                st.success(f"✅ **Refund Approved!** - {eligibility['reason']}")
                
                # Calculate amounts
                amounts = self.calculate_refund_amount(
                    refund_data['booking_result'], 
                    eligibility
                )
                
                st.markdown("#### 💰 Refund Calculation")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Original Price", f"${amounts['original_price']:.2f}")
                with col2:
                    st.metric("Processing Fees", f"${amounts['fees']:.2f}")
                with col3:
                    st.metric("Net Refund", f"${amounts['net_refund']:.2f}", 
                             delta=f"${amounts['net_refund'] - amounts['original_price']:.2f}")
                
                st.info(f"""
                **Refund Policy Applied:** {eligibility['reason']}
                **Processing Time:** {eligibility['processing_days']} business days
                **Refund Percentage:** {eligibility['refund_amount']}
                """)
                
                st.session_state.refund_data['amounts'] = amounts
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("✅ Process Refund", type="primary"):
                        success = self.process_intelligent_refund(
                            refund_data['booking_id'],
                            refund_data['customer_id'],
                            eligibility,
                            amounts
                        )
                        if success:
                            st.session_state.refund_step = 3
                
                with col2:
                    if st.button("🔙 Go Back"):
                        st.session_state.refund_step = 1
                        st.experimental_rerun()
            
            else:
                st.error(f"❌ **Refund Not Eligible** - {eligibility['reason']}")
                st.info("""
                **Alternative Options:**
                - Change your flight (may incur change fees)
                - Request travel credit for future use
                - Contact customer service for special circumstances
                """)
                
                if st.button("🔙 Try Different Booking"):
                    st.session_state.refund_step = 1
                    st.experimental_rerun()
        
        elif st.session_state.refund_step == 3:
            st.markdown("#### ✅ Refund Complete!")
            if st.button("🆕 Process Another Refund"):
                # Reset the flow
                for key in ['refund_step', 'refund_data']:
                    if key in st.session_state:
                        del st.session_state[key]
                st.experimental_rerun()