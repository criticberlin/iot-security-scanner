# IoT Home Network Security Scanner

## Cyber Information Security Course Final Project

**El Sewedy University Of Technology - SU TECH**

### Our Team
- **Mohamed Ahmed** - 230101143
- **Mohamed Ashraf** - 230105239
- **Mohamed Mahmoud** - 240103463
- **Ahmed Mostafa** - 24102559
- **Amr Ayman** - 230105882

---

## About This Project

Welcome to your personal network security lab! This tool helps you discover what IoT devices are lurking on your home network and whether they're secure or screaming "hack me!" 🔍

This scanner will tell you:

- What devices are connected to your network
- Which ports are open on those devices  
- If they're using embarrassingly weak passwords like "admin/admin"
- How serious the security risks are
- What you should do to fix them

**Important**: This is for learning and protecting YOUR network only. Don't be that person who goes poking around networks they don't own.

## What You Need

You're on Kali Linux, so you're already halfway there. Here's what you need:

- **Python 3.10+** (you've got 3.13, perfect!)
- **nmap** (already installed on Kali)
- **A few Python libraries** (we'll install these in a second)

## Getting Started

### Step 1: Install Dependencies

Open your terminal and head to the project folder:

```bash
cd /home/kali/Documents/iot-security-scanner
```

Create a virtual environment (keeps things tidy):

```bash
python3 -m venv venv
source venv/bin/activate
```

You'll see `(venv)` pop up in your terminal. That means you're good to go.

Now install the required libraries:

```bash
pip install python-nmap paramiko
```

Done! That was easy, right?

### Step 2: Run Your First Scan

Let's start with something safe - scan just your own computer:

```bash
sudo python3 main.py 127.0.0.1/32
```

(You need `sudo` because nmap needs special permissions to do its magic)

Want to scan your whole home network? First, figure out your network range:

```bash
ip addr show | grep "inet "
```

Look for something like `192.168.1.100/24` or `192.168.29.128/24`. The `/24` part means "scan everything from .1 to .254".

Then run:

```bash
sudo python3 main.py 192.168.1.0/24
```

Replace that IP with whatever matches your network.

## What Happens During a Scan

The scanner works in three phases:

### Phase 1: Discovery
"Hey, who's out there?" 

It pings every device on your network to see who responds. You'll get a list of live IP addresses, MAC addresses, and sometimes device vendors (like "Raspberry Pi Foundation" or "TP-Link").

### Phase 2: Security Assessment  
"Let me check if your door is locked."

For each device found, it:
- Checks common IoT ports (22 for SSH, 23 for Telnet, 80/443 for web interfaces)
- Tries a short list of super common default passwords (only ONE attempt per password - no brute forcing)
- Notes if Telnet is enabled (huge red flag 🚩)

### Phase 3: Report Generation
"Here's what I found."

You get:
- A nice summary in your terminal
- A detailed JSON report saved to the `reports/` folder
- Risk levels for each device (None, Low, Medium, High, Critical)
- Specific security recommendations

## Understanding Risk Levels

| Risk | What It Means |
|------|---------------|
| **Critical** | Telnet is on AND using default passwords. This is basically a welcome mat for hackers. |
| **High** | Telnet is enabled OR SSH has weak passwords. Fix this ASAP. |
| **Medium** | Some security concerns like unencrypted web interfaces. Should fix when you can. |
| **Low** | Minor issues. Not urgent but worth addressing. |
| **None** | Looking good! No obvious problems found. |

## What's Inside

Here's how the code is organized:

```
iot-security-scanner/
├── scanner/                    # Where the magic happens
│   ├── discovery.py           # Finds devices on your network
│   ├── port_scan.py           # Checks what ports are open
│   ├── ssh_checker.py         # Tests SSH passwords
│   ├── telnet_checker.py      # Tests Telnet passwords  
│   ├── risk_engine.py         # Decides how risky each device is
│   └── reporter.py            # Makes pretty reports
│
├── data/
│   └── default_credentials.json   # List of common weak passwords
│
├── reports/                   # Your scan results go here
├── main.py                    # The conductor of this orchestra
└── requirements.txt           # Python packages you need
```

## Customizing Your Scans

Want to add more passwords to test? Edit `data/default_credentials.json`:

```json
{
  "credentials": [
    {
      "username": "admin",
      "password": "admin"
    },
    {
      "username": "root",  
      "password": "toor"
    }
  ]
}
```

You can add any username/password combos you want to test.

## A Note on Ethics

Look, this tool can find security holes. That's powerful stuff. Here's the deal:

✅ **DO:**
- Use it on your own home network
- Use it to learn about network security  
- Use it in a controlled lab environment
- Use it to make your devices more secure

❌ **DON'T:**
- Scan networks you don't own
- Use it to break into anything
- Try to be a "hacker" by attacking others
- Use it for anything illegal or unethical

We built this for education and defense, not offense. Be cool.

## Setting Up Test Environment for Demonstration

Your production network might not have vulnerable devices (which is good for security, bad for demos!). Here's how to create a safe test environment to demonstrate the scanner's capabilities.

### Quick Setup (Recommended for Class Demo)

We've included helper scripts for easy setup:

**1. Set up vulnerable environment:**
```bash
./setup_test_env.sh
```

This creates:
- SSH server with weak credentials (admin:admin)
- HTTP server on port 8080
- Safe, isolated test environment

**2. Run your scan:**
```bash
./scan.sh 127.0.0.1/32
```

You should see:
- ✅ Port 22 (SSH) detected as open
- ✅ Weak credentials found: admin:admin
- ✅ Risk Level: Medium or High
- ✅ Security recommendations generated

**3. Clean up after demo:**
```bash
./cleanup_test_env.sh
```

### Manual Setup (Step-by-Step)

If you want to understand what's happening or customize the setup:

**Enable SSH with Weak Credentials:**
```bash
# Install and start SSH
sudo apt install openssh-server -y
sudo systemctl start ssh

# Create test user with weak password
sudo useradd -m -s /bin/bash admin
echo "admin:admin" | sudo chpasswd
```

**Add HTTP Service (Optional):**
```bash
# Start HTTP server on port 8080
python3 -m http.server 8080 &
```

**Run Your Scan:**
```bash
./scan.sh 127.0.0.1/32
```

**Cleanup:**
```bash
# Stop services
sudo systemctl stop ssh
pkill -f "http.server"

# Remove test user
sudo userdel -r admin
```

### Expected Results from Test Environment

After setup, your scan should show:

```
Risk Distribution:
  Critical: 0
  High:     0
  Medium:   1    ← SSH with weak credentials
  Low:      1    ← HTTP service (if enabled)
  None:     0

[Device 1] localhost (127.0.0.1)
  Risk Level: Medium
  Open Ports: 22, 8080
  Security Issues:
    - SSH accessible with default/weak credentials
    - HTTP service running (unencrypted)
  Recommendations:
    - Change SSH credentials to strong passwords
    - Enable SSH key-based authentication
    - Enable HTTPS for web interface
```

### Alternative: Docker-Based Testing

For better isolation, use Docker containers:

```bash
# Run vulnerable SSH container
docker run -d --name test-ssh \
  -p 2222:22 \
  -e SSH_USERS="admin:admin:1001" \
  panubo/sshd

# Scan Docker network
./scan.sh 172.17.0.0/24

# Cleanup
docker stop test-ssh && docker rm test-ssh
```

### Tips for Academic Presentation

1. **Before the demo**: Run `./setup_test_env.sh` to prepare
2. **During presentation**: 
   - Show the scan running in real-time
   - Explain each phase (Discovery → Vulnerability Scanning → Reporting)
   - Open the JSON report to show detailed findings
3. **After demo**: Run `./cleanup_test_env.sh` to restore normal state

This gives you a controlled, reproducible demonstration of IoT security vulnerabilities! 🎓

## Troubleshooting

**"Permission denied" error**
- You forgot to use `sudo`. Try: `sudo python3 main.py <subnet>`

**"No module named 'nmap'" error**  
- Activate your virtual environment first: `source venv/bin/activate`
- Or use the venv Python directly: `sudo ./venv/bin/python3 main.py <subnet>`

**Scan is taking forever**
- Try a smaller range: `sudo python3 main.py 192.168.1.1-50`
- Make sure your network connection is solid

**No devices found**
- Double-check your subnet is correct
- Make sure you're connected to the network
- Try: `ip addr show` to verify your network

## Sample Output

Here's what a typical scan looks like:

```
======================================================================
 IoT HOME NETWORK SECURITY SCANNER
 Educational Security Assessment Tool
======================================================================

[*] Target Subnet: 192.168.1.0/24
[*] Loaded 15 credential pairs for testing

[PHASE 1] Network Discovery
----------------------------------------------------------------------
[+] Found device: 192.168.1.1
[+] Found device: 192.168.1.50  
[+] Found device: 192.168.1.105
[*] Discovery complete. Found 3 device(s)

[PHASE 2] Security Assessment
----------------------------------------------------------------------
[*] Scanning ports on 192.168.1.50...
[+] Port 22 open: OpenSSH 7.4
[!] SSH vulnerable - Credentials found: admin:admin

[PHASE 3] Report Generation  
----------------------------------------------------------------------
IoT NETWORK SECURITY SCAN SUMMARY

Total Devices Scanned: 3
Vulnerable Devices: 1
Devices with Telnet Enabled: 0

Risk Distribution:
  Critical: 0
  High:     1
  Medium:   0
  Low:      0
  None:     2
```

The full details will be in your JSON report file with timestamps, recommendations, and everything else.

## What You'll Learn

By using and exploring this code, you'll understand:

- How network discovery actually works (it's not magic!)
- Why some services are way riskier than others
- How authentication testing differs from brute forcing
- Why Telnet should have died in the '90s
- How to write clean, modular Python code
- The basics of responsible security research

## License & Credit

This is an educational project. Use it responsibly. Share it with friends who want to learn. Modify it. Break it. Make it better.

Just remember: with knowledge comes responsibility. Use it to make things more secure, not less.

---

Built for learning, secured by you. 🛡️

Have fun and stay secure!
