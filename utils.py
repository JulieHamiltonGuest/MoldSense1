from datetime import datetime
from typing import Dict, Any

def generate_report(analysis_results: Dict[str, Any], sample_description: str) -> str:
    """
    Generate a comprehensive text report of the mold analysis
    """
    report_lines = []
    
    # Header
    report_lines.append("MOLD ANALYSIS REPORT")
    report_lines.append("=" * 50)
    report_lines.append(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
    report_lines.append("")
    
    # Disclaimer
    report_lines.append("IMPORTANT DISCLAIMER:")
    report_lines.append("This analysis is for preliminary assessment only and should not replace")
    report_lines.append("professional inspection. For health concerns, structural damage, or")
    report_lines.append("extensive mold growth, consult a certified mold inspector immediately.")
    report_lines.append("")
    
    # Sample Description
    report_lines.append("SAMPLE DESCRIPTION:")
    report_lines.append("-" * 20)
    report_lines.append(sample_description)
    report_lines.append("")
    
    # Step 1: Mold Presence
    step1 = analysis_results['step1']
    report_lines.append("STEP 1: MOLD PRESENCE DETECTION")
    report_lines.append("-" * 35)
    report_lines.append(f"Result: {'MOLD LIKELY PRESENT' if step1['mold_present'] else 'NO MOLD DETECTED'}")
    report_lines.append(f"Confidence Level: {step1['confidence']}%")
    report_lines.append(f"Analysis: {step1['reasoning']}")
    
    if step1['detected_keywords']:
        report_lines.append(f"Key Indicators Found: {', '.join(step1['detected_keywords'])}")
    report_lines.append("")
    
    # Only continue if mold is present
    if step1['mold_present']:
        # Step 2: Species Identification
        step2 = analysis_results['step2']
        report_lines.append("STEP 2: SPECIES IDENTIFICATION")
        report_lines.append("-" * 30)
        
        if step2['identified_species']:
            for i, species in enumerate(step2['identified_species'][:3], 1):
                report_lines.append(f"{i}. {species['name']} ({species['scientific_name']})")
                report_lines.append(f"   Confidence: {species['confidence']}%")
                report_lines.append(f"   Description: {species['description']}")
                report_lines.append(f"   Common Locations: {species['common_locations']}")
                report_lines.append(f"   Health Concerns: {species['health_concerns']}")
                report_lines.append(f"   Appearance: {species['appearance']}")
                report_lines.append("")
        else:
            report_lines.append("Unable to identify specific species based on provided description.")
            report_lines.append("")
        
        # Step 3: Homeowner Explanation
        step3 = analysis_results['step3']
        report_lines.append("STEP 3: WHAT THIS MEANS FOR YOU")
        report_lines.append("-" * 32)
        report_lines.append(step3['explanation'])
        report_lines.append("")
        
        if step3['health_implications']:
            report_lines.append("HEALTH CONSIDERATIONS:")
            report_lines.append(step3['health_implications'])
            report_lines.append("")
        
        report_lines.append(f"Urgency Level: {step3['urgency_level']}")
        report_lines.append("")
        
        # Step 4: Recommendations
        step4 = analysis_results['step4']
        report_lines.append("STEP 4: RECOMMENDED ACTIONS")
        report_lines.append("-" * 28)
        report_lines.append(f"Risk Level: {step4['risk_level']}")
        report_lines.append("")
        
        recommendations = step4['recommendations']
        
        if recommendations['immediate']:
            report_lines.append("IMMEDIATE ACTIONS REQUIRED:")
            for action in recommendations['immediate']:
                report_lines.append(f"• {action}")
            report_lines.append("")
        
        if recommendations['short_term']:
            report_lines.append("SHORT-TERM ACTIONS (1-2 weeks):")
            for action in recommendations['short_term']:
                report_lines.append(f"• {action}")
            report_lines.append("")
        
        if recommendations['long_term']:
            report_lines.append("LONG-TERM PREVENTION:")
            for action in recommendations['long_term']:
                report_lines.append(f"• {action}")
            report_lines.append("")
        
        # Professional Testing
        if step4['professional_testing_recommended']:
            report_lines.append("PROFESSIONAL TESTING RECOMMENDED")
            report_lines.append("-" * 35)
            report_lines.append(step4['testing_rationale'])
            report_lines.append("")
    
    # Footer
    report_lines.append("=" * 50)
    report_lines.append("End of Report")
    report_lines.append("")
    report_lines.append("For questions about this analysis or to schedule professional")
    report_lines.append("testing, consult with a certified mold inspector or")
    report_lines.append("professional remediation service in your area.")
    
    return "\n".join(report_lines)

def format_confidence_color(confidence: int) -> str:
    """
    Return color coding for confidence levels (for Streamlit)
    """
    if confidence >= 80:
        return "🔴"  # High confidence - red
    elif confidence >= 60:
        return "🟡"  # Medium confidence - yellow
    else:
        return "🟢"  # Low confidence - green

def get_urgency_icon(urgency_level: str) -> str:
    """
    Return appropriate icon for urgency level
    """
    icons = {
        "High": "🚨",
        "Medium": "⚡",
        "Low": "📅"
    }
    return icons.get(urgency_level, "ℹ️")

def get_risk_color(risk_level: str) -> str:
    """
    Return appropriate color indicator for risk level
    """
    colors = {
        "High": "🔴",
        "Medium": "🟡", 
        "Low": "🟢"
    }
    return colors.get(risk_level, "⚪")

def validate_sample_description(description: str) -> tuple[bool, str]:
    """
    Validate sample description and return validation result
    """
    if not description or not description.strip():
        return False, "Please provide a description of the sample."
    
    if len(description.strip()) < 10:
        return False, "Please provide a more detailed description (at least 10 characters)."
    
    # Check for meaningful content (not just spaces or single words)
    words = description.strip().split()
    if len(words) < 3:
        return False, "Please provide a more detailed description with at least 3 words."
    
    return True, "Valid description"

def extract_keywords_from_description(description: str) -> Dict[str, list]:
    """
    Extract and categorize keywords from description
    """
    description_lower = description.lower()
    
    color_keywords = ['black', 'white', 'green', 'blue', 'gray', 'grey', 'brown', 'yellow', 'pink', 'red', 'orange']
    texture_keywords = ['fuzzy', 'slimy', 'powdery', 'velvety', 'cottony', 'woolly', 'hairy', 'smooth']
    smell_keywords = ['musty', 'earthy', 'sour', 'sweet', 'stale', 'moldy']
    location_keywords = ['wall', 'ceiling', 'corner', 'window', 'door', 'floor', 'bathroom', 'kitchen', 'basement']
    
    found_keywords = {
        'colors': [kw for kw in color_keywords if kw in description_lower],
        'textures': [kw for kw in texture_keywords if kw in description_lower],
        'smells': [kw for kw in smell_keywords if kw in description_lower],
        'locations': [kw for kw in location_keywords if kw in description_lower]
    }
    
    return found_keywords
