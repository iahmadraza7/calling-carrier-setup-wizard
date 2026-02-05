"""
Comprehensive Project Test Suite
Tests all components of the carrier setup wizard
"""
import requests
import json
import time
from typing import Dict, Any

# ANSI color codes for pretty output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
RESET = '\033[0m'

def print_header(text: str):
    """Print a formatted header"""
    print(f"\n{BLUE}{'=' * 70}{RESET}")
    print(f"{BLUE}{text:^70}{RESET}")
    print(f"{BLUE}{'=' * 70}{RESET}\n")

def print_test(test_name: str, passed: bool, details: str = ""):
    """Print test result"""
    status = f"{GREEN}PASS{RESET}" if passed else f"{RED}FAIL{RESET}"
    print(f"[{status}] {test_name}")
    if details:
        print(f"      {details}")

def print_section(text: str):
    """Print a section header"""
    print(f"\n{MAGENTA}--- {text} ---{RESET}")

# Test Configuration
BACKEND_URL = "http://localhost:8001"
FRONTEND_URL = "http://localhost:8501"

def test_backend_health() -> Dict[str, Any]:
    """Test backend health endpoint"""
    print_section("Backend Health Check")
    results = {}
    
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        passed = response.status_code == 200
        results['health'] = passed
        print_test("Backend health endpoint", passed, 
                  f"Status: {response.status_code}")
        
        if passed:
            data = response.json()
            print(f"      Response: {json.dumps(data, indent=2)}")
    except requests.exceptions.RequestException as e:
        results['health'] = False
        print_test("Backend health endpoint", False, f"Error: {str(e)}")
    
    return results

def test_backend_api_docs() -> Dict[str, Any]:
    """Test that API docs are accessible"""
    print_section("Backend API Documentation")
    results = {}
    
    try:
        response = requests.get(f"{BACKEND_URL}/docs", timeout=5)
        passed = response.status_code == 200
        results['docs'] = passed
        print_test("API documentation", passed, 
                  f"URL: {BACKEND_URL}/docs")
    except requests.exceptions.RequestException as e:
        results['docs'] = False
        print_test("API documentation", False, f"Error: {str(e)}")
    
    return results

def test_provider_endpoints() -> Dict[str, Any]:
    """Test provider management endpoints"""
    print_section("Provider Endpoints")
    results = {}
    
    # Test list providers
    try:
        response = requests.get(f"{BACKEND_URL}/providers", timeout=5)
        passed = response.status_code == 200 and len(response.json().get('providers', [])) > 0
        results['list_providers'] = passed
        print_test("List providers", passed)
        
        if passed:
            providers = response.json()['providers']
            print(f"      Available providers: {', '.join(providers)}")
    except Exception as e:
        results['list_providers'] = False
        print_test("List providers", False, f"Error: {str(e)}")
    
    # Test Twilio provider info
    try:
        response = requests.get(f"{BACKEND_URL}/providers/twilio", timeout=5)
        passed = response.status_code == 200
        results['twilio_provider'] = passed
        print_test("Twilio provider info", passed)
        
        if passed:
            data = response.json()
            print(f"      Provider: {data['provider']}")
            print(f"      Required fields: {', '.join(data['required_fields'])}")
    except Exception as e:
        results['twilio_provider'] = False
        print_test("Twilio provider info", False, f"Error: {str(e)}")
    
    return results

def test_storage_system() -> Dict[str, Any]:
    """Test that storage system is working"""
    print_section("Storage System")
    results = {}
    
    # Test webhook events listing
    try:
        response = requests.get(f"{BACKEND_URL}/webhooks", timeout=5)
        passed = response.status_code == 200
        results['webhook_list'] = passed
        print_test("Webhook events storage", passed)
        
        if passed:
            events = response.json().get('events', [])
            print(f"      Stored events: {len(events)}")
    except Exception as e:
        results['webhook_list'] = False
        print_test("Webhook events storage", False, f"Error: {str(e)}")
    
    return results

def test_webhook_endpoints() -> Dict[str, Any]:
    """Test webhook receiver endpoints"""
    print_section("Webhook Endpoints")
    results = {}
    
    # Test Twilio voice endpoint (returns TwiML)
    try:
        response = requests.post(f"{BACKEND_URL}/twilio/voice", timeout=5)
        passed = (response.status_code == 200 and 
                 'application/xml' in response.headers.get('content-type', ''))
        results['twilio_voice'] = passed
        print_test("Twilio voice webhook (TwiML)", passed)
        
        if passed:
            print(f"      Content-Type: {response.headers.get('content-type')}")
            print(f"      TwiML length: {len(response.text)} bytes")
    except Exception as e:
        results['twilio_voice'] = False
        print_test("Twilio voice webhook (TwiML)", False, f"Error: {str(e)}")
    
    # Test call status webhook
    try:
        test_data = {
            "CallSid": "TEST123",
            "CallStatus": "completed",
            "Direction": "inbound"
        }
        response = requests.post(f"{BACKEND_URL}/webhooks/twilio/call-status", 
                               data=test_data, timeout=5)
        passed = response.status_code == 200
        results['call_status'] = passed
        print_test("Twilio call status webhook", passed)
    except Exception as e:
        results['call_status'] = False
        print_test("Twilio call status webhook", False, f"Error: {str(e)}")
    
    return results

def test_frontend_access() -> Dict[str, Any]:
    """Test that frontend is accessible"""
    print_section("Frontend Access")
    results = {}
    
    try:
        response = requests.get(FRONTEND_URL, timeout=5)
        passed = response.status_code == 200
        results['frontend'] = passed
        print_test("Frontend UI accessible", passed, 
                  f"URL: {FRONTEND_URL}")
    except requests.exceptions.RequestException as e:
        results['frontend'] = False
        print_test("Frontend UI accessible", False, f"Error: {str(e)}")
    
    return results

def test_file_structure() -> Dict[str, Any]:
    """Verify project file structure"""
    print_section("Project Structure")
    results = {}
    
    import os
    
    required_files = [
        "backend/app/main.py",
        "backend/app/config.py",
        "backend/app/models.py",
        "backend/app/storage.py",
        "backend/app/security.py",
        "backend/app/providers/__init__.py",
        "backend/app/providers/base.py",
        "backend/app/providers/twilio_provider.py",
        "backend/app/providers/vonage_provider.py",
        "backend/app/providers/signalwire_provider.py",
        "backend/app/routes/health.py",
        "backend/app/routes/providers.py",
        "backend/app/routes/webhooks.py",
        "backend/app/routes/twilio_voice.py",
        "backend/requirements.txt",
        "ui/streamlit_app.py",
        "ui/requirements.txt",
        "start-backend.bat",
        "start-ui.bat",
        "README.md"
    ]
    
    missing_files = []
    
    for file in required_files:
        # Check from current directory (already in carrier-setup-wizard)
        exists = os.path.exists(file)
        if not exists:
            missing_files.append(file)
    
    passed = len(missing_files) == 0
    results['structure'] = passed
    print_test("Project file structure", passed)
    
    if not passed:
        print(f"      {RED}Missing files:{RESET}")
        for file in missing_files:
            print(f"        - {file}")
    else:
        print(f"      All {len(required_files)} required files present")
    
    return results

def generate_summary(all_results: Dict[str, Dict[str, Any]]):
    """Generate final test summary"""
    print_header("TEST SUMMARY")
    
    total_tests = 0
    passed_tests = 0
    
    for category, results in all_results.items():
        for test, result in results.items():
            total_tests += 1
            if result:
                passed_tests += 1
    
    percentage = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {GREEN}{passed_tests}{RESET}")
    print(f"Failed: {RED}{total_tests - passed_tests}{RESET}")
    print(f"Success Rate: {percentage:.1f}%")
    
    if percentage == 100:
        print(f"\n{GREEN}{'=' * 70}{RESET}")
        print(f"{GREEN}ALL TESTS PASSED! PROJECT IS FULLY OPERATIONAL!{RESET:^70}")
        print(f"{GREEN}{'=' * 70}{RESET}")
    elif percentage >= 80:
        print(f"\n{YELLOW}Most tests passed. Check failures above.{RESET}")
    else:
        print(f"\n{RED}Multiple tests failed. Review results above.{RESET}")
    
    # Print access URLs
    print_header("ACCESS INFORMATION")
    print(f"{BLUE}Backend API:{RESET}    {BACKEND_URL}")
    print(f"{BLUE}API Docs:{RESET}       {BACKEND_URL}/docs")
    print(f"{BLUE}Frontend UI:{RESET}    {FRONTEND_URL}")
    print(f"\n{GREEN}Open {FRONTEND_URL} in your browser to use the wizard!{RESET}\n")

def main():
    """Run all tests"""
    print_header("CARRIER SETUP WIZARD - COMPREHENSIVE TEST SUITE")
    
    print(f"{YELLOW}Testing backend at: {BACKEND_URL}{RESET}")
    print(f"{YELLOW}Testing frontend at: {FRONTEND_URL}{RESET}")
    
    all_results = {}
    
    # Run all test categories
    all_results['backend_health'] = test_backend_health()
    all_results['api_docs'] = test_backend_api_docs()
    all_results['providers'] = test_provider_endpoints()
    all_results['storage'] = test_storage_system()
    all_results['webhooks'] = test_webhook_endpoints()
    all_results['frontend'] = test_frontend_access()
    all_results['structure'] = test_file_structure()
    
    # Generate summary
    generate_summary(all_results)

if __name__ == "__main__":
    main()
