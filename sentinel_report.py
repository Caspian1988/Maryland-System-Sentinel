import psutil
import platform
import os
from datetime import datetime

def create_report():
    # 1. Gather Details
    cpu_usage = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 2. Build the HTML
    html_content = f"""
    <html>
    <body style="background: #121212; color: #00ff00; font-family: monospace; padding: 50px;">
        <h1>SYSTEM SENTINEL: ONLINE</h1>
        <hr>
        <p>LOCATION: Maryland Station</p>
        <p>TIMESTAMP: {timestamp}</p>
        <p>CPU USAGE: {cpu_usage}%</p>
        <p>RAM USAGE: {ram.percent}%</p>
    </body>
    </html>
    """
    
    # 3. THE FIX: Force the file into your project folder
    target_dir = r"C:\Users\ramin\Downloads\Python Projects"
    
    # Create the folder if it somehow vanished
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        
    file_path = os.path.join(target_dir, "index.html")
    
    with open(file_path, "w") as f:
        f.write(html_content)
    
    print(f"\n[!!!] INSPECTION COMPLETE")
    print(f"[!!!] REPORT GENERATED AT: {file_path}")

# THIS PART IS CRITICAL - DO NOT FORGET IT
if __name__ == "__main__":
    create_report()