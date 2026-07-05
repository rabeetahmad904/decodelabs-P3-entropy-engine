import sys
import argparse
from engine import generate_secure_password
from logger import log_provisioning_event

def run_interactive_loop():
    """Fallback interactive terminal configuration loop."""
    print("====================================================")
    print("      DECODELABS RANDOM ENTROPY ENGINE v1.3         ")
    print("   NIST 2024 Compliant Security Provisioning        ")
    print("====================================================\n")
    print("Type 'quit' or 'exit' at any prompt to terminate.\n")

    while True:
        length_input = input("Enter target password length (Minimum 15): ").strip().lower()
        
        if length_input in ['quit', 'exit']:
            print("\nShutting down Entropy Engine. Secure your environment.")
            sys.exit(0)
            
        try:
            length = int(length_input)
        except ValueError:
            print("❌ System Error: Input must be a valid base-10 integer.\n")
            continue
            
        if length < 15:
            print(f"❌ Security Policy Violation: Minimum length must be 15.\n")
            continue
            
        filter_input = input("Exclude ambiguous characters (l, I, 1, o, O, 0)? (y/n): ").strip().lower()
        exclude = filter_input in ['y', 'yes']
        
        execute_provisioning(length, exclude)

def execute_provisioning(length: int, exclude_ambiguous: bool, silent: bool = False):
    """Orchestrates generation, visualization, and logging layers uniformly."""
    password, entropy = generate_secure_password(length, exclude_ambiguous=exclude_ambiguous)
    
    if entropy >= 128:
        strength = "Ultra-Secure"
    elif entropy >= 80:
        strength = "Strong"
    else:
        strength = "Marginal"
        
    final_pool_size = 88 if exclude_ambiguous else 94
    
    # In automated script mode, we might just want the raw password string printed
    if silent:
        print(password)
    else:
        print("\n================ PRODUCTION PROVISION ================")
        print(f"Generated Password : {password}")
        print(f"Final Pool Size    : {final_pool_size} characters")
        print(f"Calculated Entropy : {entropy} bits")
        print(f"Strength Category  : {strength}")
        print("======================================================")
        
    # Commit tracking log entries quietly in both execution styles
    log_provisioning_event(
        length=length, 
        pool_size=final_pool_size, 
        entropy=entropy, 
        strength=strength, 
        password=password
    )
    
    if not silent:
        print("------------------------------------------------------\n")

def main():
    # Set up argument parser interface
    parser = argparse.ArgumentParser(
        description="DecodeLabs Enterprise Cryptographic Random Entropy Engine."
    )
    parser.add_argument(
        "-l", "--length", 
        type=int, 
        help="Target length of the generated password (Minimum 15)."
    )
    parser.add_argument(
        "-e", "--exclude-ambiguous", 
        action="store_true", 
        help="Filter out highly ambiguous characters (l, I, 1, o, O, 0)."
    )
    parser.add_argument(
        "-s", "--silent", 
        action="store_true", 
        help="Output ONLY the raw generated password string (useful for shell scripting variables)."
    )

    args = parser.parse_args()

    # Routing Logic: If the operator passed a length flag, execute immediately.
    if args.length is not None:
        if args.length < 15:
            print("❌ Security Policy Violation: CLI length argument must be >= 15.", file=sys.stderr)
            sys.exit(1)
        execute_provisioning(args.length, args.exclude_ambiguous, args.silent)
    else:
        # No arguments passed? Boot into safe human-interactive mode.
        run_interactive_loop()

if __name__ == "__main__":
    main()