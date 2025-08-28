import anthropic
import pandas as pd
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
import config

class TestCaseGenerator:
    def __init__(self):
        try:
            self.client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)
        except Exception as e:
            print(f"Warning: Could not initialize Anthropic client: {e}")
            self.client = None
        
    def extract_specifications(self, spec_text: str) -> Dict[str, Any]:
        """Extract key specifications from the uploaded document"""
        prompt = f"""
        Analyze the following mobile phone specifications and extract key technical details:
        
        {spec_text}
        
        Please extract and organize the following information:
        1. Device type (Android)
        2. Screen specifications (size, resolution, refresh rate)
        3. Battery specifications (capacity, charging speed)
        4. Camera specifications (main camera, front camera, features)
        5. Connectivity features (WiFi, Bluetooth, 5G, etc.)
        6. Storage and RAM specifications
        7. Operating system and version
        8. Special features (biometrics, security, etc.)
        9. Performance specifications (processor, GPU)
        10. Audio specifications (speakers, microphones)
        
        Return the information in a structured format.
        """
        
        if self.client is None:
            return {"specifications": spec_text}
            
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                temperature=0.1,
                messages=[{"role": "user", "content": prompt}]
            )
            return {"specifications": response.content[0].text}
        except Exception as e:
            print(f"Error extracting specifications: {e}")
            return {"specifications": spec_text}
    
    def generate_test_cases(self, specifications: str, num_test_cases: int = 50) -> List[Dict[str, Any]]:
        """Generate test cases using Claude Opus based on specifications"""
        
        prompt = f"""
        You are a senior Android mobile device testing engineer. Generate exactly {num_test_cases} test cases for the following Android device specifications.

        Device Specifications:
        {specifications}

        IMPORTANT: Format each test case exactly as follows:
        
        TEST_CASE_1: [Detailed test case description]
        CATEGORY_1: [Category]
        SUBCATEGORY_1: [Subcategory]
        PRIORITY_1: [High/Medium/Low/Critical]
        
        TEST_CASE_2: [Detailed test case description]
        CATEGORY_2: [Category]
        SUBCATEGORY_2: [Subcategory]
        PRIORITY_2: [High/Medium/Low/Critical]
        
        Continue this pattern for all {num_test_cases} test cases.
        
        Test case descriptions should be:
        - Action-oriented (start with verbs like "Execute", "Perform", "Navigate", "Test", "Verify")
        - Specific to the device specifications provided
        - Detailed enough for an AI agent to execute
        - Focused on practical Android testing scenarios
        
        Available categories: Connectivity, UI/UX, Compatibility, Hardware, Security, Software, Audio, Performance, Usability, Battery, Camera, Storage, Network, Biometrics, System
        
        Do not include any introductory text or explanations. Start directly with TEST_CASE_1: and continue with the exact format above.
        """
        
        if self.client is None:
            return self._generate_fallback_test_cases(num_test_cases)
            
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=4000,
                temperature=0.3,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Parse the response and create structured test cases
            test_cases = self._parse_test_cases_response(response.content[0].text, num_test_cases)
            return test_cases
            
        except Exception as e:
            print(f"Error generating test cases: {e}")
            return self._generate_fallback_test_cases(num_test_cases)
    
    def _parse_test_cases_response(self, response_text: str, num_test_cases: int) -> List[Dict[str, Any]]:
        """Parse the LLM response and convert to structured test cases"""
        test_cases = []
        
        # Split response into lines
        lines = response_text.split('\n')
        current_test = {}
        test_case_count = 0
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Parse structured format
            if line.startswith('TEST_CASE_'):
                # Save previous test case if exists
                if current_test and 'description' in current_test:
                    test_cases.append(current_test)
                    test_case_count += 1
                
                # Start new test case
                current_test = {
                    'test_id': f"TC_{test_case_count+1:04d}",
                    'description': line.split(':', 1)[1].strip() if ':' in line else line,
                    'category': 'Hardware',  # Default
                    'subcategory': 'General',  # Default
                    'device_type': 'Android Device',
                    'priority': 'Medium'  # Default
                }
                
            elif line.startswith('CATEGORY_'):
                if current_test:
                    category = line.split(':', 1)[1].strip() if ':' in line else line
                    current_test['category'] = category
                    
            elif line.startswith('SUBCATEGORY_'):
                if current_test:
                    subcategory = line.split(':', 1)[1].strip() if ':' in line else line
                    current_test['subcategory'] = subcategory
                    
            elif line.startswith('PRIORITY_'):
                if current_test:
                    priority = line.split(':', 1)[1].strip() if ':' in line else line
                    current_test['priority'] = priority
        
        # Add the last test case
        if current_test and 'description' in current_test:
            test_cases.append(current_test)
            test_case_count += 1
        
        # If structured parsing didn't work, try alternative parsing
        if len(test_cases) < num_test_cases * 0.3:
            test_cases = self._parse_alternative_format(response_text, num_test_cases)
        
        # If still not enough, use fallback
        if len(test_cases) < num_test_cases * 0.5:
            return self._generate_fallback_test_cases(num_test_cases)
        
        # Add test_id to all test cases if missing
        for i, test_case in enumerate(test_cases):
            if 'test_id' not in test_case:
                test_case['test_id'] = f"TC_{i+1:04d}"
        
        return test_cases[:num_test_cases]
    
    def _parse_alternative_format(self, response_text: str, num_test_cases: int) -> List[Dict[str, Any]]:
        """Alternative parsing for different AI response formats"""
        test_cases = []
        lines = response_text.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            if not line or len(line) < 20:  # Skip short lines
                continue
                
            # Look for action-oriented test case descriptions
            action_verbs = ['execute', 'perform', 'navigate', 'test', 'verify', 'launch', 'connect', 'capture', 'check']
            if any(verb in line.lower() for verb in action_verbs):
                test_case = {
                    'test_id': f"TC_{len(test_cases)+1:04d}",
                    'description': line,
                    'category': random.choice(config.TEST_CATEGORIES),
                    'subcategory': random.choice(list(config.TEST_SUBCATEGORIES.values())[0]),
                    'device_type': 'Android Device',
                    'priority': random.choice(config.PRIORITIES)
                }
                test_cases.append(test_case)
                
                if len(test_cases) >= num_test_cases:
                    break
        
        return test_cases
    
    def _generate_fallback_test_cases(self, num_test_cases: int) -> List[Dict[str, Any]]:
        """Generate fallback test cases when LLM parsing fails"""
        test_cases = []
        
        # Template test case descriptions for agentic LLM Android testing
        test_templates = [
            # UI Interaction Testing
            "Execute tap gesture on Settings app icon and verify app launches successfully",
            "Perform swipe up gesture from bottom edge to access recent apps menu",
            "Navigate to Settings > Display > Brightness and adjust slider to 50%",
            "Scroll through app drawer and verify smooth scrolling performance",
            "Test pinch-to-zoom gesture in Gallery app on a photo",
            "Execute long press on app icon to access quick actions menu",
            "Navigate through Settings menu using back button and verify proper navigation",
            "Test screen rotation by rotating device and verify UI adapts correctly",
            "Access notification panel by swiping down from top edge",
            "Test accessibility features by enabling TalkBack and navigating UI",
            
            # App Management
            "Install Google Play Store app and verify successful installation",
            "Launch Camera app and verify camera interface loads within 3 seconds",
            "Switch Camera app to background and verify it remains active",
            "Grant location permission to Maps app and verify permission is saved",
            "Check app version in Settings > Apps > [App Name] > App info",
            "Uninstall test app and verify complete removal from device",
            "Update app through Google Play Store and verify new version installs",
            "Force stop app through Settings and verify app stops completely",
            "Clear app data and cache through Settings and verify reset",
            "Test app launch time by measuring time from tap to fully loaded UI",
            
            # System Operations
            "Navigate to Settings > System > About phone and verify device info displays",
            "Enable airplane mode and verify all wireless connections are disabled",
            "Take screenshot using power + volume down buttons and verify image saved",
            "Access quick settings panel and toggle WiFi on/off",
            "Navigate to Settings > Security and verify security options are available",
            "Test file manager by creating new folder in Downloads directory",
            "Copy file from internal storage to SD card and verify successful transfer",
            "Delete test file and verify complete removal from storage",
            "Access recent apps and verify app thumbnails display correctly",
            "Test system update check by navigating to Settings > System > Updates",
            
            # Hardware Testing
            "Launch Camera app and capture photo using rear camera",
            "Switch to front camera and capture selfie photo",
            "Record video for 10 seconds and verify file is saved to gallery",
            "Test flash functionality by enabling flash and capturing photo in dark room",
            "Play music through device speakers and verify audio output",
            "Connect Bluetooth headphones and verify audio routing",
            "Test microphone by recording voice memo and playing back",
            "Check battery percentage in status bar and verify accuracy",
            "Test vibration by enabling vibration in Settings and triggering notification",
            "Monitor device temperature during intensive app usage",
            
            # Connectivity Testing
            "Connect to WiFi network and verify stable internet connection",
            "Test WiFi speed by downloading 10MB file and measuring time",
            "Pair Bluetooth device and verify successful connection",
            "Enable mobile data and verify internet connectivity",
            "Test GPS accuracy by opening Maps app and verifying location",
            "Switch between WiFi and mobile data and verify seamless transition",
            "Test NFC functionality by enabling NFC and attempting to read tag",
            "Verify 5G/4G signal strength indicator in status bar",
            "Test hotspot functionality by enabling mobile hotspot",
            "Check network speed using speed test app and verify results",
            
            # Performance Monitoring
            "Monitor CPU usage during app launch and verify usage spikes appropriately",
            "Check memory usage in Settings > Developer options > Memory",
            "Test app response time by measuring time between tap and action",
            "Monitor battery consumption during video playback for 30 minutes",
            "Check device temperature during gaming session",
            "Test multitasking by running 3 apps simultaneously",
            "Monitor network usage in Settings > Network & internet > Data usage",
            "Test storage read/write speed using file transfer operations",
            "Check GPU usage during graphics-intensive app usage",
            "Monitor system resources during background app updates",
            
            # Security Testing
            "Test fingerprint sensor by registering new fingerprint",
            "Verify face unlock functionality by setting up face recognition",
            "Test app permissions by granting and revoking location access",
            "Verify encryption status in Settings > Security > Encryption",
            "Test secure folder functionality if available",
            "Verify biometric authentication works for app access",
            "Test device lock functionality by setting PIN/password",
            "Verify Find My Device feature is enabled and functional",
            "Test app sandboxing by verifying apps cannot access other app data",
            "Check security patch level in Settings > Security > Security update"
        ]
        
        for i in range(num_test_cases):
            template = test_templates[i % len(test_templates)]
            category = random.choice(config.TEST_CATEGORIES)
            subcategory = random.choice(config.TEST_SUBCATEGORIES.get(category, ["General"]))
            
            test_case = {
                'test_id': f"TC_{i+1:04d}",
                'category': category,
                'subcategory': subcategory,
                'description': template,
                'priority': random.choice(config.PRIORITIES)
            }
            test_cases.append(test_case)
        
        return test_cases
    
    def _generate_random_date(self) -> str:
        """Generate a random date within the last year"""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365)
        random_date = start_date + timedelta(days=random.randint(0, 365))
        return random_date.strftime("%m/%d/%y")
    
    def create_excel_file(self, test_cases: List[Dict[str, Any]], filename: str = "mobile_test_data.xlsx") -> str:
        """Create Excel file with test cases"""
        df = pd.DataFrame(test_cases)
        
        # Ensure only the required columns are present
        required_columns = [
            'Test ID', 'Category', 'Subcategory', 'Test Case Description', 'Priority'
        ]
        
        # Map our keys to Excel column names
        column_mapping = {
            'test_id': 'Test ID',
            'category': 'Category',
            'subcategory': 'Subcategory',
            'description': 'Test Case Description',
            'priority': 'Priority'
        }
        
        # Rename columns
        df = df.rename(columns=column_mapping)
        
        # Ensure all required columns exist, add missing ones with default values
        for col in required_columns:
            if col not in df.columns:
                df[col] = ''
        
        # Select only the required columns
        df = df[required_columns]
        
        # Save to Excel
        df.to_excel(filename, index=False, engine='openpyxl')
        
        return filename 