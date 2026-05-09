#!/usr/bin/env python3
"""
Simplified test script to debug the issue.
"""

import sys
print("Script started", flush=True)

try:
    print("Importing config...", flush=True)
    from config import Config
    print("Config imported", flush=True)
    
    print("Importing router...", flush=True)
    from router import PersonaRouter
    print("Router imported", flush=True)
    
    print("Creating router instance...", flush=True)
    router = PersonaRouter()
    print("Router instance created", flush=True)
    
    print("Testing router...", flush=True)
    test_post = "AI is amazing!"
    matches = router.route_post_to_bots(test_post)
    print(f"Routing results: {matches}", flush=True)
    
    print("Done!", flush=True)
except Exception as e:
    print(f"Error: {e}", flush=True)
    import traceback
    traceback.print_exc()