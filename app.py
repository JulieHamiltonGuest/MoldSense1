import streamlit as st
import pandas as pd
from datetime import datetime
import io
from mold_analyzer import MoldAnalyzer
from utils import generate_report

def main():
    st.set_page_config(
        page_title="Mold Analysis Tool",
        page_icon="🔬",
        layout="wide"
    )
    
    st.title("🔬 Mold Analysis Tool")
    st.markdown("*Professional mold identification and recommendation system for homeowners*")
    
    # Initialize session state
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    if 'analysis_results' not in st.session_state:
        st.session_state.analysis_results = None
    
    # Sidebar with information
    with st.sidebar:
        st.header("About This Tool")
        st.markdown("""
        This tool helps analyze mold samples through a systematic 4-step process:
        
        1. **Presence Detection** - Determines if mold is likely present
        2. **Species Identification** - Identifies potential mold types
        3. **Homeowner Explanation** - Provides easy-to-understand information
        4. **Recommendations** - Suggests appropriate next steps
        
        **Important Disclaimer:**
        This tool provides preliminary analysis only. For definitive identification and health assessments, consult a professional mycologist or certified mold inspector.
        """)
        
        st.header("Sample Description Tips")
        st.markdown("""
        Include details about:
        - **Color** (black, green, white, gray, etc.)
        - **Texture** (fuzzy, slimy, powdery, etc.)
        - **Location** (bathroom, basement, wall, etc.)
        - **Size** and spread pattern
        - **Odor** (musty, sweet, etc.)
        - **Growth conditions** (damp, dry, etc.)
        """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("Sample Description")
        
        # Input form
        with st.form("mold_analysis_form"):
            sample_description = st.text_area(
                "Describe the suspected mold sample in detail:",
                height=200,
                placeholder="Example: I found black, fuzzy growth on the bathroom wall near the shower. It covers about 6 square inches and has a musty smell. The area stays damp most of the time...",
                help="The more detailed your description, the more accurate the analysis will be."
            )
            
            # Additional context fields
            st.subheader("Additional Information (Optional)")
            
            col_a, col_b = st.columns(2)
            with col_a:
                location_type = st.selectbox(
                    "Primary Location:",
                    ["", "Bathroom", "Kitchen", "Basement", "Attic", "Bedroom", "Living Room", "Exterior", "Other"]
                )
                
                moisture_level = st.selectbox(
                    "Moisture Level:",
                    ["", "Very Dry", "Slightly Damp", "Moderately Wet", "Very Wet", "Standing Water"]
                )
            
            with col_b:
                time_noticed = st.selectbox(
                    "When First Noticed:",
                    ["", "Today", "This Week", "This Month", "Several Months Ago", "Over a Year Ago"]
                )
                
                health_concerns = st.checkbox("Any health symptoms noticed?")
            
            submitted = st.form_submit_button("Analyze Sample", type="primary")
            
            if submitted:
                if not sample_description.strip():
                    st.error("Please provide a description of the sample before analyzing.")
                elif len(sample_description.strip()) < 20:
                    st.error("Please provide a more detailed description (at least 20 characters).")
                else:
                    # Perform analysis
                    with st.spinner("Analyzing sample description..."):
                        analyzer = MoldAnalyzer()
                        
                        # Combine all information
                        full_context = {
                            'description': sample_description,
                            'location_type': location_type,
                            'moisture_level': moisture_level,
                            'time_noticed': time_noticed,
                            'health_concerns': health_concerns
                        }
                        
                        results = analyzer.analyze_sample(full_context)
                        st.session_state.analysis_results = results
                        st.session_state.analysis_complete = True
                        
                    st.success("Analysis complete! See results below.")
                    st.rerun()
    
    with col2:
        if st.session_state.analysis_complete and st.session_state.analysis_results:
            st.header("Quick Summary")
            results = st.session_state.analysis_results
            
            # Mold presence indicator
            if results['step1']['mold_present']:
                st.error("🚨 **Mold Likely Present**")
            else:
                st.success("✅ **No Mold Detected**")
            
            # Confidence level
            confidence = results['step1']['confidence']
            st.metric("Confidence Level", f"{confidence}%")
            
            # Risk level
            if 'risk_level' in results['step4']:
                risk = results['step4']['risk_level']
                if risk == "High":
                    st.error(f"🔴 Risk Level: {risk}")
                elif risk == "Medium":
                    st.warning(f"🟡 Risk Level: {risk}")
                else:
                    st.info(f"🟢 Risk Level: {risk}")
    
    # Display detailed results
    if st.session_state.analysis_complete and st.session_state.analysis_results:
        st.markdown("---")
        st.header("Detailed Analysis Results")
        
        results = st.session_state.analysis_results
        
        # Step 1: Mold Presence
        st.subheader("Step 1: Mold Presence Detection")
        col1, col2 = st.columns([3, 1])
        
        with col1:
            if results['step1']['mold_present']:
                st.error("**Mold is likely present** based on the description provided.")
            else:
                st.success("**No clear indicators of mold** found in the description.")
            
            st.write(f"**Analysis:** {results['step1']['reasoning']}")
            
            if results['step1']['detected_keywords']:
                st.write("**Key indicators found:**")
                for keyword in results['step1']['detected_keywords']:
                    st.write(f"• {keyword}")
        
        with col2:
            st.metric("Confidence", f"{results['step1']['confidence']}%")
        
        # Only continue if mold is present
        if results['step1']['mold_present']:
            # Step 2: Species Identification
            st.subheader("Step 2: Species Identification")
            
            if results['step2']['identified_species']:
                for i, species in enumerate(results['step2']['identified_species'][:3]):  # Top 3
                    with st.expander(f"{species['name']} (Confidence: {species['confidence']}%)", 
                                   expanded=(i == 0)):
                        st.write(f"**Scientific Name:** {species['scientific_name']}")
                        st.write(f"**Description:** {species['description']}")
                        st.write(f"**Common Locations:** {species['common_locations']}")
                        st.write(f"**Health Concerns:** {species['health_concerns']}")
                        st.write(f"**Typical Appearance:** {species['appearance']}")
            else:
                st.warning("Unable to identify specific species based on the provided description.")
            
            # Step 3: Homeowner Explanation
            st.subheader("Step 3: What This Means for You")
            
            explanation_container = st.container()
            with explanation_container:
                st.info(results['step3']['explanation'])
                
                if results['step3']['health_implications']:
                    st.warning("**Health Considerations:**")
                    st.write(results['step3']['health_implications'])
                
                if results['step3']['urgency_level'] == "High":
                    st.error("**⚠️ This situation requires immediate attention.**")
                elif results['step3']['urgency_level'] == "Medium":
                    st.warning("**⚡ This situation should be addressed soon.**")
                else:
                    st.info("**📅 This can be addressed at your convenience.**")
            
            # Step 4: Recommendations
            st.subheader("Step 4: Recommended Next Steps")
            
            recommendations = results['step4']['recommendations']
            
            # Immediate actions
            if recommendations['immediate']:
                st.error("**Immediate Actions Required:**")
                for action in recommendations['immediate']:
                    st.write(f"🚨 {action}")
            
            # Short-term actions
            if recommendations['short_term']:
                st.warning("**Short-term Actions (1-2 weeks):**")
                for action in recommendations['short_term']:
                    st.write(f"⚡ {action}")
            
            # Long-term actions
            if recommendations['long_term']:
                st.info("**Long-term Prevention:**")
                for action in recommendations['long_term']:
                    st.write(f"🛡️ {action}")
            
            # Professional testing recommendation
            if results['step4']['professional_testing_recommended']:
                st.error("**🔬 Professional Testing Recommended**")
                st.write(results['step4']['testing_rationale'])
            
            # Export functionality
            st.markdown("---")
            col1, col2, col3 = st.columns([1, 1, 2])
            
            with col1:
                if st.button("📄 Generate Report", type="secondary"):
                    report_content = generate_report(results, st.session_state.get('sample_description', ''))
                    st.session_state.report_content = report_content
                    st.success("Report generated!")
            
            with col2:
                if 'report_content' in st.session_state:
                    st.download_button(
                        label="📥 Download Report",
                        data=st.session_state.report_content,
                        file_name=f"mold_analysis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
            
            with col3:
                if st.button("🔄 Start New Analysis"):
                    st.session_state.analysis_complete = False
                    st.session_state.analysis_results = None
                    if 'report_content' in st.session_state:
                        del st.session_state.report_content
                    st.rerun()
        
        # Disclaimer
        st.markdown("---")
        st.warning("""
        **Important Disclaimer:** This analysis is for preliminary assessment only and should not replace professional inspection. 
        For health concerns, structural damage, or extensive mold growth, consult a certified mold inspector or professional remediation service immediately.
        """)

if __name__ == "__main__":
    main()
