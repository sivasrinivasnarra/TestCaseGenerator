import streamlit as st
import pandas as pd
import io
from test_case_generator import TestCaseGenerator
import config

# Page configuration
st.set_page_config(
    page_title="Mobile Test Case Generator",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .upload-section {
        background-color: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        border: 2px dashed #dee2e6;
        margin: 1rem 0;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .info-box {
        background-color: #e7f3ff;
        border: 1px solid #b3d9ff;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">Mobile Test Case Generator</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Generate comprehensive test cases for mobile devices using AI</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Number of test cases
        num_test_cases = st.slider(
            "Number of Test Cases",
            min_value=10,
            max_value=1000,
            value=50,
            step=10,
            help="Select how many test cases to generate"
        )
        
        # Device type filter - Android only
        device_type = "Android Device"
        
        # Priority filter
        priority_filter = st.multiselect(
            "Priority Levels",
            config.PRIORITIES,
            default=config.PRIORITIES,
            help="Select priority levels to include"
        )
        
        # Categories filter
        categories_filter = st.multiselect(
            "Test Categories",
            config.TEST_CATEGORIES,
            default=config.TEST_CATEGORIES,
            help="Select test categories to include"
        )
        
        st.markdown("---")
        st.markdown("Statistics")
        st.markdown(f"**Available Categories:** {len(config.TEST_CATEGORIES)}")
        st.markdown(f"**Device Type:** Android Only")
        st.markdown(f"**Priority Levels:** {len(config.PRIORITIES)}")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("""
        This tool uses Claude Opus AI to generate comprehensive test cases for mobile devices based on their specifications.
        
        **Features:**
        - AI-powered test case generation
        - Excel export functionality
        - Comprehensive test coverage
        - Customizable parameters
        """)
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📄 Upload Mobile Specifications")
        
        # File upload
        uploaded_file = st.file_uploader(
            "Choose a specifications file",
            type=['txt', 'pdf', 'docx', 'doc'],
            help="Upload a document containing mobile phone specifications"
        )
        
        # Text input as alternative
        st.markdown("**OR** Enter specifications manually:")
        manual_specs = st.text_area(
            "Mobile Phone Specifications",
            height=100,
        )
        
        # Generate button
        generate_button = st.button(
            "🚀 Generate Test Cases",
            type="primary",
            use_container_width=True,
            help="Click to generate test cases based on the specifications"
        )
    
    with col2:
        # Empty column for layout balance
        pass
    
    # Generate test cases
    if generate_button:
        if uploaded_file is not None or manual_specs.strip():
            with st.spinner("🤖 Generating test cases with AI..."):
                try:
                    # Initialize generator
                    generator = TestCaseGenerator()
                    
                    # Get specifications
                    if uploaded_file is not None:
                        # Read file content
                        if uploaded_file.type == "text/plain":
                            specs_text = str(uploaded_file.read(), "utf-8")
                        else:
                            # For other file types, we'll use the filename as context
                            specs_text = f"Specifications from file: {uploaded_file.name}"
                    else:
                        specs_text = manual_specs
                    
                    # Extract specifications
                    extracted_specs = generator.extract_specifications(specs_text)
                    
                    # Generate test cases
                    test_cases = generator.generate_test_cases(
                        extracted_specs["specifications"], 
                        num_test_cases
                    )
                    
                    # Apply filters
                    filtered_test_cases = []
                    for test_case in test_cases:
                        if test_case.get('priority', '') in priority_filter and \
                           test_case.get('category', '') in categories_filter:
                            filtered_test_cases.append(test_case)
                    
                    if filtered_test_cases:
                        # Create Excel file
                        filename = generator.create_excel_file(filtered_test_cases)
                        
                        # Display results
                        st.success(f"✅ Successfully generated {len(filtered_test_cases)} test cases!")
                        
                        # Show preview
                        st.header("📊 Generated Test Cases Preview")
                        preview_df = pd.DataFrame(filtered_test_cases[:10])  # Show first 10
                        
                        # Rename columns for display
                        display_columns = {
                            'test_id': 'Test ID',
                            'category': 'Category',
                            'subcategory': 'Subcategory',
                            'description': 'Test Case Description',
                            'priority': 'Priority'
                        }
                        preview_df = preview_df.rename(columns=display_columns)
                        preview_df = preview_df[list(display_columns.values())]
                        
                        st.dataframe(preview_df, use_container_width=True)
                        
                        # Download section
                        st.header("📥 Download Test Cases")
                        
                        # Read the generated Excel file
                        with open(filename, "rb") as file:
                            excel_data = file.read()
                        
                        st.download_button(
                            label="📊 Download Excel File",
                            data=excel_data,
                            file_name=filename,
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            use_container_width=True
                        )
                        
                        # Statistics
                        st.header("📈 Generation Statistics")
                        col1, col2, col3, col4 = st.columns(4)
                        
                        with col1:
                            st.metric("Total Test Cases", len(filtered_test_cases))
                        
                        with col2:
                            categories_count = len(set(tc.get('category', '') for tc in filtered_test_cases))
                            st.metric("Categories Covered", categories_count)
                        
                        with col3:
                            priorities_count = len(set(tc.get('priority', '') for tc in filtered_test_cases))
                            st.metric("Priority Levels", priorities_count)
                        
                        with col4:
                            st.metric("Device Type", "Android Only")
                        
                        # Category breakdown
                        st.subheader("📋 Category Breakdown")
                        category_counts = {}
                        for tc in filtered_test_cases:
                            category = tc.get('category', 'Unknown')
                            category_counts[category] = category_counts.get(category, 0) + 1
                        
                        category_df = pd.DataFrame(list(category_counts.items()), columns=['Category', 'Count'])
                        st.bar_chart(category_df.set_index('Category'))
                        
                    else:
                        st.warning("⚠️ No test cases match the selected filters. Try adjusting your filter settings.")
                        
                except Exception as e:
                    st.error(f"❌ Error generating test cases: {str(e)}")
                    st.info("💡 Please check your specifications format and try again.")
        else:
            st.warning("⚠️ Please upload a specifications file or enter specifications manually.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p>🔧 Built with Streamlit & Claude Opus AI | Mobile Test Case Generator</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main() 