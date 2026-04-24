# ═══════════════════════════════════════════════════
#  Start Script
# ═══════════════════════════════════════════════════
import uvicorn
import os
from dotenv import load_dotenv

# .env file load karo
load_dotenv()

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════╗
    ║   🧠 Universal Code Analyzer                ║
    ║   Local Server Started                      ║
    ╠══════════════════════════════════════════════╣
    ║   URL: http://localhost:8000                 ║
    ╚══════════════════════════════════════════════╝
    """)
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )