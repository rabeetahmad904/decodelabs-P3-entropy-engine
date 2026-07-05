import hashlib
import json
import os
from datetime import datetime

LOG_FILE = "audit_log.json"

def log_provisioning_event(length: int, pool_size: int, entropy: float, strength: str, password: str) -> None:
    """
    Creates a secure, non-reversible audit trail entry for compliance tracking.
    Uses SHA-256 to hash the password, securing it against storage leaks.
    """
    # Generate a secure SHA-256 signature of the plaintext payload
    password_bytes = password.encode('utf-8')
    sha256_fingerprint = hashlib.sha256(password_bytes).hexdigest()
    
    # Structure the tracking schema
    log_entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "configuration": {
            "requested_length": length,
            "allocated_pool_size": pool_size
        },
        "telemetry": {
            "entropy_bits": entropy,
            "security_tier": strength
        },
        "security_integrity": {
            "sha256_hash": sha256_fingerprint
        }
    }
    
    # Read existing logs or initialize an empty array if the file doesn't exist
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as f:
                audit_history = json.load(f)
                if not isinstance(audit_history, list):
                    audit_history = []
        except (json.JSONDecodeError, IOError):
            audit_history = []
    else:
        audit_history = []
        
    # Append the new immutable ledger token
    audit_history.append(log_entry)
    
    # Write back to disk with readable formatting
    try:
        with open(LOG_FILE, "w") as f:
            json.dump(audit_history, f, indent=4)
        print("📝 Audit Trail: Event successfully committed to ledger (Plaintext Protected).")
    except IOError as e:
        print(f"⚠️ Compliance Guard Warning: Failed to write audit trail. Internal error: {e}")