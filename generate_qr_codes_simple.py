"""
QR Code Generator for Graduation Party Check-In System (No Dependencies Version)
Generates guest list CSV and HTML page with QR codes for printing
"""

import csv
import os

# Sample data - Replace this with your actual graduands and invitees
GRADUANDS = [
    {"id": "GRAD001", "name": "John Doe"},
    {"id": "GRAD002", "name": "Jane Smith"},
    {"id": "GRAD003", "name": "Mike Johnson"},
    {"id": "GRAD004", "name": "Sarah Williams"},
    {"id": "GRAD005", "name": "David Brown"},
]

# Other invitees not related to graduands
OTHER_INVITEES = [
    {"id": "INV001", "name": "Dr. Professor Anderson"},
    {"id": "INV002", "name": "Dean Margaret Clark"},
    {"id": "INV003", "name": "Alumni Representative"},
]

def generate_guest_list():
    """Generate the complete guest list with all attendees"""
    guests = []
    
    # Add graduands (automatically invited)
    for grad in GRADUANDS:
        guests.append({
            "ID": grad["id"],
            "Name": grad["name"],
            "Type": "Graduand",
            "GraduandID": grad["id"],
            "CheckedIn": "No",
            "CheckInTime": ""
        })
        
        # Add 2 invitees for each graduand
        for i in range(1, 3):
            invitee_id = f"{grad['id']}-INV{i}"
            guests.append({
                "ID": invitee_id,
                "Name": f"{grad['name']}'s Guest {i}",
                "Type": "Invitee",
                "GraduandID": grad["id"],
                "CheckedIn": "No",
                "CheckInTime": ""
            })
    
    # Add other invitees
    for inv in OTHER_INVITEES:
        guests.append({
            "ID": inv["id"],
            "Name": inv["name"],
            "Type": "Special Invitee",
            "GraduandID": "",
            "CheckedIn": "No",
            "CheckInTime": ""
        })
    
    return guests

def generate_printable_qr_html(guests, filename='printable_qr_codes.html'):
    """Generate an HTML page with all QR codes for printing"""
    
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Graduation Party QR Codes - Print</title>
    <style>
        @page {
            size: A4;
            margin: 10mm;
        }
        
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
        }
        
        .qr-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 20px;
            margin: 20px 0;
        }
        
        .qr-card {
            border: 2px solid #333;
            padding: 15px;
            text-align: center;
            break-inside: avoid;
            page-break-inside: avoid;
            background: white;
            border-radius: 10px;
        }
        
        .qr-card h2 {
            margin: 0 0 10px 0;
            font-size: 18px;
            color: #667eea;
        }
        
        .qr-card .qr-code {
            margin: 15px 0;
        }
        
        .qr-card .guest-name {
            font-size: 16px;
            font-weight: bold;
            margin: 10px 0;
            color: #333;
        }
        
        .qr-card .guest-type {
            font-size: 14px;
            color: #666;
            margin: 5px 0;
        }
        
        .qr-card .guest-id {
            font-size: 12px;
            color: #999;
            font-family: monospace;
            margin: 5px 0;
        }
        
        .header {
            text-align: center;
            margin-bottom: 30px;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
        }
        
        .header h1 {
            margin: 0 0 10px 0;
        }
        
        .instructions {
            background: #fffbea;
            border: 2px solid #f9ca24;
            padding: 15px;
            margin: 20px 0;
            border-radius: 10px;
        }
        
        .instructions h3 {
            margin-top: 0;
            color: #856404;
        }
        
        .instructions ul {
            margin: 10px 0;
            padding-left: 20px;
        }
        
        @media print {
            .instructions {
                display: none;
            }
            
            .header {
                background: #667eea !important;
                -webkit-print-color-adjust: exact;
                print-color-adjust: exact;
            }
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🎓 Graduation Party QR Codes</h1>
        <p>Check-In Passes - Keep these safe!</p>
    </div>
    
    <div class="instructions">
        <h3>📋 Instructions:</h3>
        <ul>
            <li><strong>Print this page:</strong> Use File → Print or Ctrl/Cmd + P</li>
            <li><strong>Cut out each card:</strong> Give to the respective graduand or invitee</li>
            <li><strong>On event day:</strong> Guests present their QR code for scanning</li>
            <li><strong>Tip:</strong> You can also show the QR code on a phone screen</li>
        </ul>
    </div>
    
    <div class="qr-grid">
"""
    
    for guest in guests:
        # Generate QR code using Google Charts API (free, no API key needed)
        qr_url = f"https://chart.googleapis.com/chart?cht=qr&chs=300x300&chl={guest['ID']}&choe=UTF-8"
        
        html_content += f"""
        <div class="qr-card">
            <h2>🎓 Graduation Party</h2>
            <div class="qr-code">
                <img src="{qr_url}" alt="QR Code for {guest['ID']}" width="200" height="200">
            </div>
            <div class="guest-name">{guest['Name']}</div>
            <div class="guest-type">{guest['Type']}</div>
            <div class="guest-id">ID: {guest['ID']}</div>
        </div>
"""
    
    html_content += """
    </div>
    
    <script>
        // Optional: Auto-print when page loads (uncomment if needed)
        // window.onload = function() { window.print(); }
    </script>
</body>
</html>
"""
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"\n📄 Printable QR codes saved to '{filename}'")
    print(f"   Open this file in a browser and print (Ctrl/Cmd + P)")

def save_guest_list_csv(guests, filename='guest_list.csv'):
    """Save guest list to CSV file for importing to Google Sheets"""
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['ID', 'Name', 'Type', 'GraduandID', 'CheckedIn', 'CheckInTime']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for guest in guests:
            writer.writerow(guest)
    
    print(f"\n📊 Guest list saved to '{filename}'")
    print(f"   Import this CSV into Google Sheets")

def print_summary(guests):
    """Print summary statistics"""
    graduands = len([g for g in guests if g['Type'] == 'Graduand'])
    invitees = len([g for g in guests if g['Type'] == 'Invitee'])
    special = len([g for g in guests if g['Type'] == 'Special Invitee'])
    
    print("\n" + "="*50)
    print("📋 GUEST LIST SUMMARY")
    print("="*50)
    print(f"Graduands:         {graduands}")
    print(f"Graduand Invitees: {invitees}")
    print(f"Special Invitees:  {special}")
    print(f"{'─'*50}")
    print(f"TOTAL GUESTS:      {len(guests)}")
    print("="*50)

if __name__ == "__main__":
    print("\n" + "🎓" * 20)
    print("GRADUATION PARTY QR CODE GENERATOR")
    print("🎓" * 20 + "\n")
    
    # Generate guest list
    guests = generate_guest_list()
    
    # Print summary
    print_summary(guests)
    
    # Save CSV
    save_guest_list_csv(guests)
    
    # Generate printable HTML with QR codes
    generate_printable_qr_html(guests)
    
    print("\n" + "="*50)
    print("✅ SETUP COMPLETE!")
    print("="*50)
    print("\nNext steps:")
    print("1. Import 'guest_list.csv' into Google Sheets")
    print("2. Open 'printable_qr_codes.html' in your browser")
    print("3. Print the QR codes (File → Print)")
    print("4. Cut and distribute to graduands and invitees")
    print("5. Deploy the Google Apps Script")
    print("6. Use the check-in app on the event day!")
    print("\n")
