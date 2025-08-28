import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
ANTHROPIC_API_KEY = 

# Test Case Categories
TEST_CATEGORIES = [
    "Connectivity", "UI/UX", "Compatibility", "Hardware", "Security", 
    "Software", "Audio", "Performance", "Usability", "Battery", 
    "Camera", "Storage", "Network", "Biometrics", "System"
]

# Test Case Subcategories
TEST_SUBCATEGORIES = {
    "Connectivity": ["WiFi", "Bluetooth", "Mobile Data", "GPS", "NFC"],
    "UI/UX": ["Layout", "Navigation", "Icons", "Themes", "Settings"],
    "Compatibility": ["OS Compatibility", "App Compatibility", "Peripheral"],
    "Hardware": ["Display", "Battery", "Camera", "Speaker", "Microphone", "Ports"],
    "Security": ["Biometrics", "Encryption", "Secure Boot", "App Permissions"],
    "Software": ["App Installation", "System Apps", "OS Functionality", "Updates"],
    "Audio": ["Speaker", "Microphone", "Headphone", "Audio Quality"],
    "Performance": ["Memory Usage", "CPU Usage", "Battery Life", "Response Time"],
    "Usability": ["Navigation", "Help System", "Accessibility", "User Interface"],
    "Battery": ["Battery Life", "Charging", "Power Management", "Battery Health"],
    "Camera": ["Photo Quality", "Video Recording", "Camera Features", "Image Processing"],
    "Storage": ["Internal Storage", "External Storage", "File Management", "Storage Performance"],
    "Network": ["WiFi", "Mobile Data", "Network Stability", "Data Transfer"],
    "Biometrics": ["Fingerprint", "Face Recognition", "Security Features"],
    "System": ["OS Updates", "System Performance", "Background Processes", "System Stability"]
}

# Device Types - Focus on Android only
DEVICE_TYPES = [
    "Android Device"
]

# Test Priorities
PRIORITIES = ["Low", "Medium", "High", "Critical"]



