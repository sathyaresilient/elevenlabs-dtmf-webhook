#!/usr/bin/env python3
"""
Test script for the DTMF webhook
"""

import requests
import json

BASE_URL = "http://localhost:8080"

def test_health():
    """Test the health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_send_dtmf():
    """Test sending DTMF"""
    print("Testing /send-dtmf endpoint...")
    payload = {
        "digits": "1",
        "call_sid": "CA_TEST_SID_12345"  # Replace with real Call SID for actual testing
    }
    response = requests.post(
        f"{BASE_URL}/send-dtmf",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_active_calls():
    """Test active calls endpoint"""
    print("Testing /active-calls endpoint...")
    response = requests.get(f"{BASE_URL}/active-calls")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

if __name__ == "__main__":
    print("=" * 50)
    print("ElevenLabs DTMF Webhook Test Suite")
    print("=" * 50)
    print()
    
    try:
        test_health()
        test_active_calls()
        test_send_dtmf()
        
        print("=" * 50)
        print("All tests completed!")
        print("=" * 50)
        
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to server.")
        print("Make sure the server is running: python app.py")
    except Exception as e:
        print(f"ERROR: {e}")
