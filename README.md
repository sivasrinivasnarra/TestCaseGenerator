# 📱 Mobile Test Case Generator

An AI-powered tool that generates comprehensive test cases for mobile devices using Claude Opus AI. Upload mobile phone specifications and get detailed test cases in Excel format for automated testing.

## 🚀 Features

- **AI-Powered Generation**: Uses Claude Opus AI to analyze specifications and generate relevant test cases
- **Comprehensive Coverage**: Covers connectivity, hardware, software, performance, security, and more
- **Excel Export**: Download test cases in Excel format matching your requirements
- **Customizable Filters**: Filter by device type, priority, categories, and more
- **User-Friendly Interface**: Clean Streamlit web interface with real-time preview
- **Multiple Input Formats**: Support for text files, PDFs, Word documents, and manual input

## ✅ Python Environment Setup

**The project now works with both conda and system Python environments:**

### Method 1: Conda Environment (Recommended)
```bash
# Use the conda streamlit directly to ensure compatibility
./run_conda.sh

# Or manually:
/Users/sivasrinivasnarra/anaconda3/bin/streamlit run app.py
```

### Method 2: System Python
```bash
/usr/bin/python3 -m streamlit run app.py
```

### Method 3: Create New Conda Environment
```bash
conda env create -f environment.yml
conda activate testcase-generator
streamlit run app.py
```

**Note**: The conda environment has been updated to use anthropic 0.60.0 which is compatible with Claude API.

## 📋 Test Case Categories

The generator creates test cases across these categories:

- **Connectivity**: WiFi, Bluetooth, Mobile Data, GPS, NFC
- **Hardware**: Display, Battery, Camera, Speaker, Microphone, Ports
- **Software**: App Installation, System Apps, OS Functionality, Updates
- **Security**: Biometrics, Encryption, Secure Boot, App Permissions
- **Performance**: Memory Usage, CPU Usage, Battery Life, Response Time
- **Audio**: Speaker, Microphone, Headphone, Audio Quality
- **Camera**: Photo Quality, Video Recording, Camera Features
- **Storage**: Internal/External Storage, File Management
- **UI/UX**: Layout, Navigation, Icons, Themes, Settings
- **System**: OS Updates, System Performance, Background Processes

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd TestCaseGenerator
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API key**:
   The API key is already configured in `config.py`. If you need to use a different key, update the `ANTHROPIC_API_KEY` variable.

## 🚀 Usage

1. **Start the application** (choose one method):
   ```bash
   # Method 1: Simple script (recommended)
   ./run_app_simple.sh
   
   # Method 2: System Python
   /usr/bin/python3 -m streamlit run app.py
   
   # Method 3: If using conda, deactivate first
   conda deactivate
   streamlit run app.py
   ```

2. **Open your browser** and navigate to `http://localhost:8501`

3. **Upload specifications**:
   - Upload a specifications file (TXT, PDF, DOCX, DOC)
   - OR enter specifications manually in the text area

4. **Configure settings**:
   - Set number of test cases (10-200)
   - Choose device type filter
   - Select priority levels
   - Pick test categories

5. **Generate test cases**:
   - Click "Generate Test Cases" button
   - Wait for AI processing
   - Preview generated test cases

6. **Download results**:
   - Click "Download Excel File" to get the test cases

## 📊 Output Format

The generated Excel file contains the following columns:

| Column | Description |
|--------|-------------|
| Test ID | Unique identifier (TC_0001, TC_0002, etc.) |
| Category | Test category (Connectivity, Hardware, etc.) |
| Subcategory | Specific subcategory (WiFi, Display, etc.) |
| Test Case Description | Detailed test case description |
| Priority | Priority level (Low, Medium, High, Critical) |

## 🔧 Configuration

Edit `config.py` to customize:

- **API Settings**: Update API key if needed
- **Test Categories**: Add/modify test categories and subcategories
- **Device Types**: Add new device types
- **Priorities**: Modify priority levels
- **Build Versions**: Update available build versions
- **Testers**: Add/modify tester identifiers

## 📁 Project Structure

```
TestCaseGenerator/
├── app.py                 # Main Streamlit application
├── test_case_generator.py # Core test case generation logic
├── config.py             # Configuration and constants
├── requirements.txt      # Python dependencies
├── run_app_simple.sh     # Simple run script (recommended)
├── start_app.sh          # Advanced startup script
├── demo.py               # Demo script
├── test_app.py           # Test script
├── README.md            # Project documentation
└── mobile_test_data.xlsx # Generated test cases (after running)
```

## 🤖 AI Model

This project uses **Claude Opus 4 (2025-05-14)** via Anthropic API for:

1. **Specification Analysis**: Extracting key technical details from uploaded documents
2. **Test Case Generation**: Creating relevant, specific test cases based on device specifications
3. **Intelligent Categorization**: Automatically categorizing test cases appropriately

## 💡 Example Usage

### Input Specifications:
```
Device: Samsung Galaxy S24 Ultra
Screen: 6.8-inch Dynamic AMOLED 2X, 3088x1440 resolution, 120Hz refresh rate
Battery: 5000mAh, 45W wired charging, 15W wireless charging
Camera: 200MP main, 12MP ultra-wide, 50MP telephoto with 5x zoom
Connectivity: 5G, WiFi 7, Bluetooth 5.3, NFC
OS: Android 14 with One UI 6.1
Storage: 256GB/512GB/1TB
Processor: Snapdragon 8 Gen 3
Security: Ultrasonic fingerprint sensor, Face recognition
```

### Generated Test Cases:
- "Execute tap gesture on Settings app icon and verify app launches successfully"
- "Launch Camera app and capture photo using rear camera"
- "Connect to WiFi network and verify stable internet connection"
- "Test fingerprint sensor by registering new fingerprint"
- "Navigate to Settings > Display > Brightness and adjust slider to 50%"

## 🔒 Security

- API keys are stored in configuration files
- No sensitive data is logged or stored
- All processing is done locally except for AI API calls

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues:

1. **Python Environment Issues**: Use `./run_app_simple.sh` instead of `streamlit run app.py`
2. Check the console output for error messages
3. Verify your API key is correct
4. Ensure all dependencies are installed
5. Check that your specifications format is readable

## 🔄 Updates

- **v1.0.0**: Initial release with basic test case generation
- **Future**: Enhanced AI prompts, more test categories, batch processing

---

**Built with ❤️ using Streamlit and Claude Opus AI** 