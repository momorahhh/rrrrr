#!/usr/bin/env python3
"""
Railway API Client
BUILT BY MOMO @8knw

Client for communicating with Railway Cloud API for key management
"""

import requests
import json
import hashlib
from datetime import datetime
from typing import Dict, List, Optional, Any

class RailwayAPIClient:
    """Client for Railway Cloud Key Management API"""
    
    def __init__(self, api_url: str = "https://aidb-production-5483.up.railway.app"):
        self.api_url = api_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'RailwayKeyGen/1.0'
        })
        
    def test_connection(self) -> Dict[str, Any]:
        """Test connection to Railway API"""
        try:
            response = self.session.get(f"{self.api_url}/", timeout=10)
            if response.status_code == 200:
                return {
                    "connected": True,
                    "status": "OK",
                    "data": response.json(),
                    "message": "Successfully connected to Railway API"
                }
            else:
                return {
                    "connected": False,
                    "status": "ERROR",
                    "message": f"HTTP {response.status_code}: {response.text}"
                }
        except requests.RequestException as e:
            return {
                "connected": False,
                "status": "ERROR",
                "message": f"Connection failed: {str(e)}"
            }
    
    def generate_key(self, description: str = "") -> Dict[str, Any]:
        """Generate a new key via Railway API"""
        try:
            payload = {"description": description} if description else {}
            response = self.session.post(
                f"{self.api_url}/generate-key",
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "success": True,
                    "raw_key": data.get("raw_key"),
                    "key_hash": data.get("key_hash"),
                    "description": data.get("description"),
                    "timestamp": data.get("timestamp"),
                    "message": "Key generated successfully"
                }
            else:
                return {
                    "success": False,
                    "message": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.RequestException as e:
            return {
                "success": False,
                "message": f"Network error: {str(e)}"
            }
    
    def add_custom_key(self, raw_key: str, description: str = "") -> Dict[str, Any]:
        """Add a custom key to Railway API"""
        try:
            response = self.session.post(
                f"{self.api_url}/add-key",
                json={
                    "raw_key": raw_key,
                    "description": description
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "success": True,
                    "key_hash": data.get("key_hash"),
                    "message": data.get("message"),
                    "timestamp": data.get("timestamp")
                }
            else:
                return {
                    "success": False,
                    "message": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.RequestException as e:
            return {
                "success": False,
                "message": f"Network error: {str(e)}"
            }
    
    def validate_key(self, raw_key: str, hardware_id: str = "TEST-HW-ID") -> Dict[str, Any]:
        """Validate a key via Railway API"""
        try:
            # Hash the key for API
            key_hash = hashlib.sha256(raw_key.encode()).hexdigest()
            
            response = self.session.post(
                f"{self.api_url}/validate-key",
                json={
                    "key_hash": key_hash,
                    "hardware_id": hardware_id
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "valid": data.get("valid", False),
                    "message": data.get("message", ""),
                    "timestamp": data.get("timestamp")
                }
            else:
                return {
                    "valid": False,
                    "message": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.RequestException as e:
            return {
                "valid": False,
                "message": f"Network error: {str(e)}"
            }
    
    def get_stats(self) -> Dict[str, Any]:
        """Get statistics from Railway API"""
        try:
            response = self.session.get(f"{self.api_url}/stats", timeout=10)
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "data": response.json()
                }
            else:
                return {
                    "success": False,
                    "message": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.RequestException as e:
            return {
                "success": False,
                "message": f"Network error: {str(e)}"
            }
    
    def get_all_keys(self) -> Dict[str, Any]:
        """Get all active keys from Railway API"""
        try:
            response = self.session.get(f"{self.api_url}/keys", timeout=10)
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "keys": response.json().get('keys', [])
                }
            else:
                return {
                    "success": False,
                    "message": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.RequestException as e:
            return {
                "success": False,
                "message": f"Network error: {str(e)}"
            }
    
    def deactivate_key(self, key_hash: str) -> Dict[str, Any]:
        """Deactivate/revoke a key via Railway API"""
        try:
            response = self.session.post(
                f"{self.api_url}/deactivate-key",
                json={"key_hash": key_hash},
                timeout=10
            )
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "message": "Key deactivated successfully"
                }
            else:
                return {
                    "success": False,
                    "message": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.RequestException as e:
            return {
                "success": False,
                "message": f"Network error: {str(e)}"
            }
    
    def get_key_details(self, key_hash: str) -> Dict[str, Any]:
        """Get detailed information about a specific key"""
        try:
            response = self.session.get(
                f"{self.api_url}/key-details/{key_hash}",
                timeout=10
            )
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "key_info": response.json()
                }
            else:
                return {
                    "success": False,
                    "message": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.RequestException as e:
            return {
                "success": False,
                "message": f"Network error: {str(e)}"
            }
    
    def batch_generate_keys(self, count: int, base_description: str = "Batch key") -> List[Dict[str, Any]]:
        """Generate multiple keys in batch"""
        results = []
        
        for i in range(count):
            description = f"{base_description} #{i+1:03d}"
            result = self.generate_key(description)
            results.append({
                "index": i + 1,
                "description": description,
                **result
            })
            
            # Small delay to avoid overwhelming the API
            import time
            time.sleep(0.1)
        
        return results
    
    def export_keys_to_file(self, keys: List[Dict[str, Any]], filename: str) -> bool:
        """Export generated keys to a file"""
        try:
            export_data = {
                "generated_at": datetime.now().isoformat(),
                "api_url": self.api_url,
                "total_keys": len(keys),
                "keys": []
            }
            
            for key_data in keys:
                if key_data.get("success"):
                    export_data["keys"].append({
                        "raw_key": key_data.get("raw_key"),
                        "key_hash": key_data.get("key_hash", "")[:16] + "...",
                        "description": key_data.get("description", ""),
                        "generated_at": key_data.get("timestamp", "")
                    })
            
            with open(filename, 'w') as f:
                json.dump(export_data, f, indent=2)
            
            return True
            
        except Exception as e:
            print(f"Export error: {e}")
            return False
    
    def health_check(self) -> Dict[str, Any]:
        """Perform comprehensive health check"""
        print("🔍 Performing Railway API health check...")
        
        # Test connection
        connection_result = self.test_connection()
        print(f"Connection: {'✅' if connection_result['connected'] else '❌'}")
        
        if not connection_result['connected']:
            return connection_result
        
        # Test key generation
        print("Testing key generation...")
        gen_result = self.generate_key("Health check test key")
        print(f"Key Generation: {'✅' if gen_result.get('success') else '❌'}")
        
        # Test key validation if generation succeeded
        if gen_result.get('success') and gen_result.get('raw_key'):
            print("Testing key validation...")
            val_result = self.validate_key(gen_result['raw_key'])
            print(f"Key Validation: {'✅' if val_result.get('valid') else '❌'}")
        
        # Get stats
        print("Getting API statistics...")
        stats_result = self.get_stats()
        print(f"Statistics: {'✅' if stats_result.get('success') else '❌'}")
        
        if stats_result.get('success'):
            stats = stats_result['data']
            print(f"📊 Active Keys: {stats.get('active_keys', 'unknown')}")
            print(f"📈 Total Validations: {stats.get('total_validations', 'unknown')}")
            print(f"✅ Success Rate: {stats.get('success_rate', 'unknown')}%")
        
        return {
            "overall_health": "✅ HEALTHY" if connection_result['connected'] else "❌ UNHEALTHY",
            "connection": connection_result,
            "generation": gen_result if gen_result.get('success') else {"success": False},
            "stats": stats_result
        }

# Test the client
if __name__ == "__main__":
    print("🚀 Testing Railway API Client...")
    print("   BUILT BY MOMO @8knw")
    print()
    
    client = RailwayAPIClient()
    
    # Perform health check
    health = client.health_check()
    
    print("\n" + "="*50)
    print("Railway API Client ready for use!")
    print("="*50)
