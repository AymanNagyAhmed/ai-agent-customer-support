import streamlit as st
import requests
import json

# Configuration
FASTAPI_URL = "http://localhost:8000/ticket"

# Page configuration
st.set_page_config(
    page_title="Support Ticket System",
    page_icon="🎫",
    layout="wide"
)

# Title and description
st.title("🎫 Support Ticket Processing System")
st.markdown("### Submit a support ticket and get automated analysis")

# Create two columns for layout
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Ticket Details")
    
    # Input fields
    ticket_title = st.text_input(
        "Ticket Title",
        placeholder="Enter ticket title...",
        help="Brief summary of the issue"
    )
    
    ticket_description = st.text_area(
        "Ticket Description",
        placeholder="Describe the issue in detail...",
        height=200,
        help="Detailed description of the problem"
    )
    
    # Submit button
    submit_button = st.button("Process Ticket", type="primary", use_container_width=True)

with col2:
    st.subheader("📊 Analysis Results")
    
    # Placeholder for results
    result_placeholder = st.empty()

# Process ticket when button is clicked
if submit_button:
    if not ticket_title or not ticket_description:
        st.error("⚠️ Please fill in both title and description!")
    else:
        with st.spinner("Processing your ticket..."):
            try:
                # Prepare payload
                payload = {
                    "title": ticket_title,
                    "description": ticket_description
                }
                
                # Send request to FastAPI
                response = requests.post(FASTAPI_URL, json=payload)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    with result_placeholder.container():
                        # Display results in cards
                        st.success("✅ Ticket processed successfully!")
                        
                        # Create metrics
                        metric_col1, metric_col2, metric_col3 = st.columns(3)
                        
                        with metric_col1:
                            st.metric(
                                label="Category",
                                value=result.get("category", "N/A").upper()
                            )
                        
                        with metric_col2:
                            # Color code priority
                            priority = result.get("priority", "N/A").upper()
                            if priority == "HIGH":
                                st.metric(label="Priority", value=f"🔴 {priority}")
                            elif priority == "MEDIUM":
                                st.metric(label="Priority", value=f"🟡 {priority}")
                            else:
                                st.metric(label="Priority", value=f"🟢 {priority}")
                        
                        with metric_col3:
                            # Color code sentiment
                            sentiment = result.get("sentiment", "N/A").upper()
                            if sentiment == "POSITIVE":
                                st.metric(label="Sentiment", value=f"😊 {sentiment}")
                            elif sentiment == "NEGATIVE":
                                st.metric(label="Sentiment", value=f"😞 {sentiment}")
                            else:
                                st.metric(label="Sentiment", value=f"😐 {sentiment}")
                        
                        st.divider()
                        
                        # Suggested solution
                        st.markdown("#### 💡 Suggested Solution")
                        st.info(result.get("suggested_solution", "No solution available"))
                        
                        # Show raw JSON (collapsible)
                        with st.expander("🔍 View Raw JSON Response"):
                            st.json(result)
                
                else:
                    st.error(f"❌ Error: {response.status_code} - {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to FastAPI backend. Make sure it's running on http://localhost:8000")
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")

# Sidebar with information
with st.sidebar:
    st.header("About")
    st.markdown("""
    This system automatically processes support tickets using:
    
    - **ML Classification**: Categorizes tickets
    - **Priority Detection**: Assigns urgency level
    - **Sentiment Analysis**: Detects customer emotion
    - **RAG System**: Suggests solutions
    
    ---
    
    ### Backend Status
    """)
    
    # Check backend health
    try:
        health_response = requests.get("http://localhost:8000/docs", timeout=2)
        if health_response.status_code == 200:
            st.success("✅ FastAPI Backend is running")
        else:
            st.warning("⚠️ Backend responding with errors")
    except:
        st.error("❌ Backend is not running")
    
    st.markdown("""
    ---
    ### How to Use
    1. Enter ticket title
    2. Describe the issue
    3. Click "Process Ticket"
    4. View automated analysis
    
    ---
    
    ### Quick Start
    Run FastAPI backend:
    ```bash
    uvicorn app:app --reload
    ```
    
    Run Streamlit:
    ```bash
    streamlit run streamlit_app.py
    ```
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>Built with Streamlit + FastAPI</div>",
    unsafe_allow_html=True
)