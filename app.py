import streamlit as st
import pandas as pd
from datetime import datetime
import io
from mold_analyzer import MoldAnalyzer
# Note: image_analyzer import is now handled dynamically in the analysis sections
from utils import generate_report

def main():
    st.set_page_config(
        page_title="Mold Analysis Tool",
        page_icon="🔬",
        layout="wide"
    )
    
    st.title("🔬 Mold Analysis Tool")
    st.markdown("*Professional mold identification system for DIY growth kit samples*")
    
    # Analysis mode selection
    analysis_mode = st.radio(
        "Choose Analysis Method:",
        ["📷 Image Analysis (DIY Kit Photos)", "📝 Text Description"],
        horizontal=True
    )
    
    st.markdown("---")
    
    # Initialize session state
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    if 'analysis_results' not in st.session_state:
        st.session_state.analysis_results = None
    if 'analysis_mode' not in st.session_state:
        st.session_state.analysis_mode = None
    if 'uploaded_image' not in st.session_state:
        st.session_state.uploaded_image = None
    
    # Sidebar with information
    with st.sidebar:
        st.header("About This Tool")
        st.markdown("""
        This tool analyzes mold samples from your DIY growth kits using two methods:
        
        **📷 Image Analysis:**
        - Upload high-quality photos of cultured mold samples
        - AI-powered visual identification
        - Advanced species recognition
        
        **📝 Text Description:**
        - Describe mold characteristics in detail
        - Traditional keyword-based analysis
        - Suitable for initial observations
        
        **Important Disclaimer:**
        This tool provides preliminary analysis only. For definitive identification and health assessments, consult a professional mycologist or certified mold inspector.
        """)
        
        if analysis_mode == "📷 Image Analysis (DIY Kit Photos)":
            st.header("Photo Guidelines")
            st.markdown("""
            For best results:
            - **Good lighting** - Use natural light or bright LED
            - **Clear focus** - Ensure mold colonies are sharp
            - **Close-up view** - Fill frame with mold sample
            - **High resolution** - At least 1024x1024 pixels
            - **Multiple angles** - Upload 2-3 different views if possible
            - **Clean background** - Remove distracting elements
            """)
        else:
            st.header("Description Tips")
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
        if analysis_mode == "📷 Image Analysis (DIY Kit Photos)":
            st.header("📷 Upload Mold Sample Photos")
            
            # Image upload form
            with st.form("image_analysis_form"):
                uploaded_files = st.file_uploader(
                    "Upload high-quality photos of your cultured mold samples:",
                    type=['jpg', 'jpeg', 'png'],
                    accept_multiple_files=True,
                    help="For best results, upload clear, well-lit photos showing mold colonies in detail."
                )
                
                # Additional context for image analysis
                st.subheader("Sample Context (Optional)")
                
                col_a, col_b = st.columns(2)
                with col_a:
                    growth_kit_type = st.selectbox(
                        "DIY Kit Type:",
                        ["", "Petri Dish", "Swab Kit", "Air Sample Kit", "Tape Kit", "Other"]
                    )
                    
                    incubation_time = st.selectbox(
                        "Incubation Time:",
                        ["", "1-2 days", "3-5 days", "1 week", "2+ weeks"]
                    )
                
                with col_b:
                    sample_location = st.selectbox(
                        "Sample Origin:",
                        ["", "Bathroom", "Kitchen", "Basement", "Attic", "Bedroom", "Living Room", "Exterior", "HVAC System", "Other"]
                    )
                    
                    health_symptoms = st.checkbox("Health symptoms noticed in household?")
                
                submitted = st.form_submit_button("🔬 Analyze Images", type="primary")
                
                if submitted:
                    if not uploaded_files:
                        st.error("Please upload at least one image before analyzing.")
                    else:
                        # Perform image analysis
                        with st.spinner("Analyzing mold sample images..."):
                            try:
                                from phase_analyzer import PhaseAnalyzer
                                from hybrid_mold_analyzer import HybridMoldAnalyzer
                                
                                # Initialize analyzers
                                phase_analyzer = PhaseAnalyzer()
                                hybrid_analyzer = HybridMoldAnalyzer()
                                
                                # Process first uploaded image
                                main_image = uploaded_files[0]
                                image_base64, image_info = hybrid_analyzer.process_image(main_image)
                                
                                # Create user input for comprehensive analysis
                                text_description = f"""
                                Growth kit type: {growth_kit_type}
                                Incubation time: {incubation_time} days
                                Sample location: {sample_location}
                                Health symptoms: {health_symptoms}
                                Image analysis: Visual inspection of mold sample photo
                                """
                                
                                user_concerns = f"I found this mold sample and I'm concerned about {health_symptoms}" if health_symptoms else "I'm concerned about potential mold in my home"
                                
                                # Run complete 5-phase analysis
                                results = phase_analyzer.complete_analysis(
                                    image_base64=image_base64,
                                    text_description=text_description,
                                    user_concerns=user_concerns
                                )
                                
                                # Store results and image info
                                st.session_state.analysis_results = results
                                st.session_state.analysis_complete = True
                                st.session_state.analysis_mode = "image"
                                st.session_state.uploaded_image = main_image
                                st.session_state.image_info = image_info
                                
                            except Exception as e:
                                st.error(f"Error analyzing image: {str(e)}")
                                st.session_state.analysis_complete = False
                        
                        if st.session_state.analysis_complete:
                            st.success("🎉 Image analysis complete! See results below.")
                            st.rerun()
        
        else:  # Text Description Mode
            st.header("📝 Sample Description")
            
            # Text input form
            with st.form("text_analysis_form"):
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
                
                submitted = st.form_submit_button("🔬 Analyze Description", type="primary")
                
                if submitted:
                    if not sample_description.strip():
                        st.error("Please provide a description of the sample before analyzing.")
                    elif len(sample_description.strip()) < 20:
                        st.error("Please provide a more detailed description (at least 20 characters).")
                    else:
                        # Perform text analysis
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
                            st.session_state.analysis_mode = "text"
                            st.session_state.sample_description = sample_description
                            
                        st.success("🎉 Analysis complete! See results below.")
                        st.rerun()
    
    with col2:
        if st.session_state.analysis_complete and st.session_state.analysis_results:
            results = st.session_state.analysis_results
            mode = st.session_state.get('analysis_mode', 'text')
            
            if mode == 'image':
                st.header("🔍 Image Analysis Summary")
                
                # Display uploaded image thumbnail
                if st.session_state.get('uploaded_image') is not None:
                    st.image(st.session_state.uploaded_image, caption="Analyzed Image", width=250)
                
                # Mold presence indicator for image analysis
                if results.get('mold_present', False):
                    st.error("🚨 **Mold Detected**")
                else:
                    st.success("✅ **No Mold Detected**")
                
                # Confidence level
                confidence = results.get('confidence_percentage', 0)
                st.metric("AI Confidence", f"{confidence}%")
                
                # Risk level from health assessment
                health_risk = results.get('health_risk_assessment', {})
                risk = health_risk.get('risk_level', 'Unknown')
                if risk == "High":
                    st.error(f"🔴 Risk Level: {risk}")
                elif risk == "Medium":
                    st.warning(f"🟡 Risk Level: {risk}")
                else:
                    st.info(f"🟢 Risk Level: {risk}")
                    
                # Top identified species
                species_list = results.get('species_identification', [])
                if species_list:
                    top_species = species_list[0]
                    st.write(f"**Most Likely:** {top_species.get('species_name', 'Unknown')}")
                    st.write(f"**Confidence:** {top_species.get('confidence', 0)}%")
                    
            else:  # Text analysis mode
                st.header("📊 Analysis Summary")
                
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
        results = st.session_state.analysis_results
        mode = st.session_state.get('analysis_mode', 'text')
        
        if mode == 'image':
            st.header("📷 Detailed Image Analysis Results")
            
            # Image Information
            if st.session_state.get('image_info'):
                image_info = st.session_state.image_info
                st.subheader("📊 Image Information")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Resolution", f"{image_info.get('width', 0)} x {image_info.get('height', 0)}")
                with col2:
                    st.metric("File Size", f"{image_info.get('size_mb', 0):.2f} MB")
                with col3:
                    st.metric("Format", image_info.get('format', 'Unknown'))
            
            # Mold Detection Results
            st.subheader("🔍 Mold Detection")
            col1, col2 = st.columns([3, 1])
            
            with col1:
                if results.get('mold_present', False):
                    st.error("**Mold detected** in the uploaded image.")
                else:
                    st.success("**No mold detected** in the uploaded image.")
                
                # Detailed analysis
                if results.get('detailed_analysis'):
                    st.write("**Visual Observation:**")
                    st.write(results['detailed_analysis'])
                
                # Visual characteristics
                visual_chars = results.get('visual_characteristics', {})
                if visual_chars:
                    st.write("**Visual Characteristics:**")
                    if visual_chars.get('primary_colors'):
                        st.write(f"• **Colors:** {', '.join(visual_chars['primary_colors'])}")
                    if visual_chars.get('texture_description'):
                        st.write(f"• **Texture:** {visual_chars['texture_description']}")
                    if visual_chars.get('growth_pattern'):
                        st.write(f"• **Growth Pattern:** {visual_chars['growth_pattern']}")
                    if visual_chars.get('colony_size'):
                        st.write(f"• **Colony Size:** {visual_chars['colony_size']}")
                    if visual_chars.get('colony_shape'):
                        st.write(f"• **Colony Shape:** {visual_chars['colony_shape']}")
            
            with col2:
                st.metric("AI Confidence", f"{results.get('confidence_percentage', 0)}%")
            
            # Enhanced Species Identification with Database Details
            st.write(f"🔍 Mold detected: {results.get('mold_present', False)}")  # Temp debug
            if results.get('mold_present', False):
                st.subheader("🧬 Species Identification")
                
                species_list = results.get('species_identification', [])
                st.write(f"🧬 Found {len(species_list)} species matches")  # Temp debug
                if species_list and len(species_list) > 0:
                    st.write(f"📋 Species data: {species_list[0].get('species_name', 'Unknown')}")  # Temp debug
                    # Get the phase analyzer for detailed database info
                    from phase_analyzer import PhaseAnalyzer
                    phase_analyzer = PhaseAnalyzer()
                    
                    for i, species in enumerate(species_list[:3]):  # Top 3
                        species_name = species.get('species_name', species.get('full_name', 'Unknown'))
                        confidence = species.get('confidence', 0)
                        
                        # Different styling for primary vs secondary matches
                        if i == 0:
                            st.success(f"🎯 **Primary Identification:** {species_name}")
                            st.metric("Confidence", f"{confidence}%")
                        else:
                            st.info(f"🔍 **Alternative Possibility:** {species_name} ({confidence}%)")
                        
                        # Extract genus and species for detailed lookup
                        if ' ' in species_name:
                            genus, species_part = species_name.split(' ', 1)
                        else:
                            genus = species_name
                            species_part = None
                            
                        detailed_info = phase_analyzer.mold_db.get_detailed_species_info(genus, species_part)
                        st.write(f"🔍 Database lookup for '{genus}': {'✅ Found' if detailed_info else '❌ Not found'}")  # Debug
                        
                        if detailed_info:
                            # Create expandable detailed information section
                            with st.expander(f"📋 Detailed Information: {species_name}", expanded=(i == 0)):
                                # Genus & Species Section
                                st.markdown("### 🏷️ **Genus & Species Identification**")
                                col1, col2 = st.columns(2)
                                with col1:
                                    st.write(f"**Genus:** {detailed_info['identification']['genus']}")
                                    st.write(f"**Species:** {detailed_info['identification']['species']}")
                                with col2:
                                    st.write(f"**Scientific Name:** {detailed_info['identification']['full_scientific_name']}")
                                    
                                    st.write(f"**Species Description:** {detailed_info['identification']['species_description']}")
                                    
                                    # Growth Locations Section
                                    st.markdown("### 🏠 **Potential Areas of Growth in Your Home**")
                                    st.write(f"**General Growth Areas:** {detailed_info['growth_locations']['indoor_growth']}")
                                    st.write(f"**Specific Indoor Locations:** {detailed_info['growth_locations']['indoor_growth_specifics']}")
                                    
                                    # Health Information Section
                                    st.markdown("### ⚕️ **Health Information**")
                                    st.write(f"**Allergenic Potential:** {detailed_info['health_information']['allergenic_potential']}")
                                    st.write(f"**Known/Suspected Toxins:** {detailed_info['health_information']['known_suspected_toxins']}")
                                    st.write(f"**Health Effects Summary:** {detailed_info['health_information']['health_effects_summary']}")
                                    
                                    # Risk Level with color coding
                                    risk_level = detailed_info['health_information']['overall_risk_level']
                                    if risk_level == 'High':
                                        st.error(f"**Risk Level:** {risk_level}")
                                    elif risk_level == 'Medium':
                                        st.warning(f"**Risk Level:** {risk_level}")
                                    else:
                                        st.info(f"**Risk Level:** {risk_level}")
                                    
                                    # Additional Notes Section
                                    if detailed_info['additional_notes']:
                                        st.markdown("### 📝 **Additional Notes**")
                                        st.write(detailed_info['additional_notes'])
                                    
                                    # Visual characteristics from database
                                    visual_chars = detailed_info.get('visual_characteristics', {})
                                    if visual_chars:
                                        st.markdown("### 👁️ **Visual Characteristics**")
                                        if visual_chars.get('colors'):
                                            st.write(f"**Typical Colors:** {', '.join(visual_chars['colors'])}")
                                        if visual_chars.get('texture'):
                                            st.write(f"**Texture:** {visual_chars['texture']}")
                                        if visual_chars.get('growth_pattern'):
                                            st.write(f"**Growth Pattern:** {visual_chars['growth_pattern']}")
                        else:
                            # Always show the requested sections even without database data
                            st.warning(f"⚠️ Detailed database information not available for {genus}")
                            with st.expander(f"📋 Available Information: {species_name}", expanded=(i == 0)):
                                # Always show the requested sections
                                st.markdown("### 🏷️ **Genus & Species Identification**")
                                st.write(f"**Genus:** {genus}")
                                st.write(f"**Species:** {species_part if species_part else 'Multiple species possible'}")
                                st.write(f"**Scientific Name:** {species_name}")
                                
                                # Try to get basic genus info even if detailed lookup failed
                                genus_info = phase_analyzer.mold_db.get_species_info(genus)
                                
                                st.markdown("### 🏠 **Potential Areas of Growth in Your Home**")
                                if genus_info and 'indoor_growth' in str(genus_info):
                                    st.write("Basic growth pattern information available - consult professional for detailed guidance")
                                else:
                                    st.info("Growth location data not available from database - consult a professional for specific guidance")
                                
                                st.markdown("### ⚕️ **Health Information**")
                                st.write("**Allergenic Potential:** Database information not available - consult a professional")
                                st.write("**Known/Suspected Toxins:** Database information not available - consult a professional") 
                                st.write("**Health Effects Summary:** Database information not available - consult a professional")
                                
                                if species.get('risk_level'):
                                    if species['risk_level'] == 'High':
                                        st.error(f"**Risk Level:** {species['risk_level']}")
                                    elif species['risk_level'] == 'Medium':
                                        st.warning(f"**Risk Level:** {species['risk_level']}")
                                    else:
                                        st.info(f"**Risk Level:** {species['risk_level']}")
                                
                                st.markdown("### 📝 **Additional Notes**")
                                if species.get('reasoning'):
                                    st.write(f"**Identification Reasoning:** {species['reasoning']}")
                                else:
                                    st.info("Additional species-specific notes not available")
                else:
                    st.warning("Unable to identify specific species from the image.")
                
                # Health Risk Assessment
                health_risk = results.get('health_risk_assessment', {})
                if health_risk:
                    st.subheader("⚕️ Health Risk Assessment")
                    
                    risk_level = health_risk.get('risk_level', 'Unknown')
                    if risk_level == "High":
                        st.error(f"**Risk Level: {risk_level}**")
                    elif risk_level == "Medium":
                        st.warning(f"**Risk Level: {risk_level}**")
                    else:
                        st.info(f"**Risk Level: {risk_level}**")
                    
                    if health_risk.get('concerns'):
                        st.write(f"**Concerns:** {health_risk['concerns']}")
                
                # Recommendations for Images
                recommendations = results.get('recommendations', {})
                if recommendations:
                    st.subheader("💡 Recommendations")
                    
                    immediate = recommendations.get('immediate', [])
                    if immediate:
                        st.error("**Immediate Actions:**")
                        for action in immediate:
                            st.write(f"🚨 {action}")
                    
                    safety = recommendations.get('safety_precautions', [])
                    if safety:
                        st.warning("**Safety Precautions:**")
                        for precaution in safety:
                            st.write(f"🛡️ {precaution}")
                    
                    if recommendations.get('professional_testing'):
                        st.error("**🔬 Professional Testing Recommended**")
                        st.write("Professional testing is recommended for accurate species confirmation and health assessment.")
        
        else:  # Text analysis mode
            st.header("📝 Detailed Text Analysis Results")
            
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
        
        # Only continue if mold is present (handle both text and image analysis formats)
        mold_detected = False
        if mode == 'image':
            mold_detected = results.get('mold_present', False)
        else:
            mold_detected = results.get('step1', {}).get('mold_present', False)
            
        if mold_detected:
            # Step 2: Species Identification
            st.subheader("Step 2: Species Identification")
            
            # Handle different result formats
            if mode == 'text' and results.get('step2', {}).get('identified_species'):
                for i, species in enumerate(results['step2']['identified_species'][:3]):  # Top 3
                    with st.expander(f"{species['name']} (Confidence: {species['confidence']}%)", 
                                   expanded=(i == 0)):
                        st.write(f"**Scientific Name:** {species['scientific_name']}")
                        st.write(f"**Description:** {species['description']}")
                        st.write(f"**Common Locations:** {species['common_locations']}")
                        st.write(f"**Health Concerns:** {species['health_concerns']}")
                        st.write(f"**Typical Appearance:** {species['appearance']}")
            elif mode == 'text':
                st.warning("Unable to identify specific species based on the provided description.")
            
            # Text analysis specific sections
            if mode == 'text':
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
                if mode == 'image':
                    # Generate simple image report
                    from datetime import datetime
                    report_lines = [
                        "MOLD IMAGE ANALYSIS REPORT",
                        "=" * 40,
                        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                        "",
                        f"Mold Detected: {'Yes' if results.get('mold_present') else 'No'}",
                        f"Confidence: {results.get('confidence_percentage', 0)}%",
                        "",
                        "Visual Characteristics:",
                        f"Colors: {', '.join(results.get('visual_characteristics', {}).get('primary_colors', []))}",
                        f"Texture: {results.get('visual_characteristics', {}).get('texture_description', 'Not specified')}",
                        "",
                        f"Analysis: {results.get('detailed_analysis', 'No detailed analysis available')}",
                        "",
                        "Species Identification:",
                    ]
                    
                    species_list = results.get('species_identification', [])
                    if species_list:
                        for species in species_list:
                            report_lines.append(f"- {species.get('species_name', 'Unknown')} (Confidence: {species.get('confidence', 0)}%)")
                    else:
                        report_lines.append("- No specific species identified")
                    
                    report_lines.extend([
                        "",
                        f"Risk Level: {results.get('health_risk_assessment', {}).get('risk_level', 'Unknown')}",
                        "",
                        "DISCLAIMER: This is preliminary analysis only. Consult professionals for definitive identification."
                    ])
                    
                    report_content = "\n".join(report_lines)
                else:
                    report_content = generate_report(results, st.session_state.get('sample_description', ''))
                st.session_state.report_content = report_content
                st.success("Report generated!")
        
        with col2:
            if 'report_content' in st.session_state:
                st.download_button(
                    label="📥 Download Report",
                    data=st.session_state.report_content,
                    file_name=f"mold_analysis_report.txt",
                    mime="text/plain"
                )
        
        with col3:
            if st.button("🔄 Start New Analysis"):
                st.session_state.analysis_complete = False
                st.session_state.analysis_results = None
                st.session_state.analysis_mode = None
                if 'report_content' in st.session_state:
                    del st.session_state.report_content
                if 'uploaded_image' in st.session_state:
                    del st.session_state.uploaded_image
                if 'image_info' in st.session_state:
                    del st.session_state.image_info
                st.rerun()
        
        # Disclaimer
        st.markdown("---")
        st.warning("""
        **Important Disclaimer:** This analysis is for preliminary assessment only and should not replace professional inspection. 
        For health concerns, structural damage, or extensive mold growth, consult a certified mold inspector or professional remediation service immediately.
        """)

if __name__ == "__main__":
    main()
