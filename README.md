# 🛡️ Port Status Checker

A simple Python-based Port Status Checker that scans common network ports on a target website or IP address and identifies whether they are **Open** or **Closed**. This project demonstrates the basics of socket programming and network security.

---

## 🚀 Features

- 🌐 Scan any website or IP address
- 🔍 Check the status of common TCP ports
- 🟢 Detect Open Ports
- 🔴 Detect Closed Ports
- ⏱️ Display total scan time
- 💻 Simple command-line interface
- 🛡️ Beginner-friendly cybersecurity project

---

## 🛠️ Technologies Used

- Python 3
- Socket Module
- Datetime Module

> No external libraries are required.

---

## 📂 Project Structure

```
Port-Status-Checker/
│
├── port_status_checker.py
├── README.md
└── requirements.txt
```

---

## ⚙️ How It Works

### Step 1: Enter a Target

The user provides a website name or IP address.

Example:

```
google.com
```

or

```
8.8.8.8
```

---

### Step 2: Resolve Hostname

The program converts the website name into its IP address using Python's socket library.

Example:

```
google.com → 142.250.xxx.xxx
```

---

### Step 3: Scan Common Ports

The program checks commonly used TCP ports, including:

| Port | Service |
|------:|----------|
| 20 | FTP Data |
| 21 | FTP |
| 22 | SSH |
| 23 | Telnet |
| 25 | SMTP |
| 53 | DNS |
| 80 | HTTP |
| 110 | POP3 |
| 135 | RPC |
| 139 | NetBIOS |
| 143 | IMAP |
| 443 | HTTPS |
| 445 | SMB |
| 3306 | MySQL |
| 3389 | Remote Desktop (RDP) |
| 8080 | HTTP Alternate |

---

### Step 4: Display Results

For each scanned port, the program displays:

- 🟢 OPEN
- 🔴 CLOSED

---

### Step 5: Show Scan Duration

After scanning, the total execution time is displayed.

---

## ▶️ How to Run

### Clone the repository

```bash
git clone https://github.com/your-username/Port-Status-Checker.git
```

### Navigate to the project folder

```bash
cd Port-Status-Checker
```

### Run the program

```bash
python port_status_checker.py
```

or

```bash
py port_status_checker.py
```

---

## 💻 Example

### Input

```
Enter Website or IP:
google.com
```

### Output

```
==================================================
        PORT STATUS CHECKER
==================================================

Scanning: google.com
IP Address: 142.250.xxx.xxx

Scanning...

🟢 Port 80 : OPEN
🟢 Port 443 : OPEN
🔴 Port 22 : CLOSED
🔴 Port 3306 : CLOSED
🔴 Port 3389 : CLOSED

Scan Completed
Time Taken: 0:00:02.34
```

---

## 📌 Applications

- Learn basic network programming
- Understand TCP port scanning
- Practice Python socket programming
- Perform basic network diagnostics
- Educational cybersecurity demonstrations

---

## 🔒 Limitations

- Scans only predefined TCP ports
- Does not detect filtered or stealth ports
- No UDP scanning support
- Intended for educational purposes only

---

## 🚀 Future Enhancements

- Scan custom port ranges
- Multi-threaded scanning for faster performance
- Service and banner detection
- Export scan results to CSV/PDF
- Graphical User Interface (Tkinter)
- Network-wide scanning
- Save scan history
- Colorful terminal output
- Port filtering options

---

## 📚 Learning Outcomes

By completing this project, you will gain knowledge of:

- Python Programming
- Socket Programming
- TCP/IP Networking
- Hostname Resolution
- Port Scanning Concepts
- Exception Handling
- Cybersecurity Fundamentals

---

## ⚠️ Disclaimer

This tool is intended **only for educational and authorized testing purposes**. Scan only systems that you own or have explicit permission to test. Unauthorized port scanning may violate laws, regulations, or network policies.

---

## 👩‍💻 Author

**Monisha S**

Bachelor of Engineering – Computer Science and Engineering (Cybersecurity)

RMK College of Engineering and Technology

---

## ⭐ If you found this project useful, consider giving it a star on GitHub!
