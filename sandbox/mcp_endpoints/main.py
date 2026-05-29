import subprocess
import sys
import os
import time

if __name__ == "__main__":
    endpoints_dir = os.path.dirname(os.path.abspath(__file__))
    
    servers = [
        "hr_server.py",
        "projects_server.py",
        "finance_server.py",
        "sales_server.py",
        "procurement_server.py",
        "inventory_server.py",
        "support_server.py",
        "auth_server.py",
        "skill_server.py"
    ]
    
    procs = []
    print("Starting MCP Servers...")
    
    try:
        for server in servers:
            script_path = os.path.join(endpoints_dir, server)
            p = subprocess.Popen([sys.executable, script_path])
            procs.append((server, p))
            print(f"Launched {server}")
            time.sleep(0.5) # Slight delay to stagger Django setups
            
        print("\nAll servers launched. Press Ctrl+C to terminate.")
        
        # Wait for all processes
        for server, p in procs:
            p.wait()
            
    except KeyboardInterrupt:
        print("\nTerminating all servers...")
        for server, p in procs:
            p.terminate()
            p.wait()
        print("Shutdown complete.")
