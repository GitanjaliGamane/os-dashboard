# 🖥️ OS Visualization Dashboard

A **real-time Operating System monitoring and control dashboard** built using Python and PyQt.
This application provides live insights into system performance, including CPU usage, memory management, process monitoring, and disk activity, along with process control capabilities.

---

## 🚀 Features

### 📊 System Monitoring

* Real-time **CPU usage tracking**
* **Per-core CPU utilization**
* **Memory usage visualization** (RAM & Swap)
* **Disk usage and I/O monitoring**

### 🧠 Process Management

* View all running processes with:

  * PID
  * Name
  * CPU usage
  * Memory usage
  * Status
* **Kill / Suspend / Resume processes** (OS-level control)

### 📈 Visualization

* Live updating dashboard
* Structured UI with modular widgets
* CPU usage timeline (scheduler simulation)

### 🚨 Alerts System

* High CPU usage alerts
* High memory usage alerts
* Configurable thresholds

### 🧵 Multithreading

* Background thread for real-time updates
* Smooth and responsive UI

### 📝 Logging

* System activity logging
* Historical tracking for analysis

---

## 🏗️ Project Architecture

The project follows a **layered architecture**:

```
UI Layer        → Displays data (PyQt Widgets)
Services Layer  → Business logic & alerts
Core Layer      → OS interaction (psutil, system calls)
Threads Layer   → Real-time updates
Utils Layer     → Helpers & constants
```

---

## 📂 Project Structure

```
os-dashboard/
│
├── main.py
├── config.py
│
├── core/
├── services/
├── ui/
│   └── components/
├── threads/
├── utils/
├── logs/
```

---

## 🛠️ Tech Stack

* **Python**
* **PyQt5** (GUI Framework)
* **psutil** (System Monitoring)
* **Multithreading (QThread)**

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/GitanjaliGamane/os-dashboard.git
cd os-dashboard
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python main.py
```

---

## 🖥️ Usage

* Launch the dashboard to monitor system performance in real time
* Observe CPU, memory, and disk usage
* View and manage running processes
* Receive alerts for abnormal system behavior

---

## 📸 Screenshots

<img width="1198" height="833" alt="image" src="https://github.com/user-attachments/assets/af7f35b5-e76b-4ac9-bdb0-c2aca29f1a6b" />
Comparision with Task Manager
<img width="1188" height="667" alt="image" src="https://github.com/user-attachments/assets/57587ea5-a978-4d72-8ba9-442f49d0e3ee" />



---

## 🧠 OS Concepts Demonstrated

* Process Management
* CPU Scheduling (simulation)
* Memory Management
* Multithreading & Concurrency
* System Calls & Resource Monitoring

---

## 🎯 Future Enhancements

* Graph-based visualizations (charts)
* Remote system monitoring
* Web-based dashboard version
* Advanced scheduling algorithms visualization

---

## 👩‍💻 Author

**Gitanjali Gamane**

---

## 📜 License

This project is open-source and available under the MIT License.

---

## ⭐ Acknowledgements

* Python community
* psutil documentation
* PyQt framework

---

> 💡 *This project was developed as part of Operating Systems coursework to demonstrate practical implementation of core OS concepts.*
