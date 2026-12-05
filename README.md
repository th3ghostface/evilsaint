# EvilSaint — Wireless Security Toolkit

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Platform](https://img.shields.io/badge/Platform-Linux-blue)
![Language](https://img.shields.io/badge/Language-Python-blue)
![Category](https://img.shields.io/badge/Category-Cybersecurity-red)
![Purpose](https://img.shields.io/badge/Purpose-Ethical%20Hacking-green)
![Architecture](https://img.shields.io/badge/Architecture-MVC-purple)

## Overview

EvilSaint is a cybersecurity project currently under development,
focused on Wi-Fi and Bluetooth security auditing, penetration
testing, and wireless vulnerability research.

The main objective is to provide a centralized, modular, and
accessible environment for wireless security assessments
and cybersecurity education.

## Project Objectives

- Wi-Fi security auditing.
- Bluetooth security auditing.
- Wireless network discovery and analysis.
- Wireless vulnerability assessment.
- Security research and experimentation.
- Cybersecurity education.
- Modular and scalable architecture.

## Requirements

- Linux operating system.
- Python 3.
- Git.
- Pip.
- Compatible wireless and Bluetooth hardware.

## Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/th3ghostface/evilsaint.git
cd evilsaint
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 5. Run EvilSaint

```bash
python main.py
```

### Update the toolkit

```bash
git pull origin main
pip install -r requirements.txt
```

### Deactivate the virtual environment

```bash
deactivate
```

## Project Architecture

EvilSaint follows an MVC + Services architecture to improve
maintainability, scalability, and separation of responsibilities.

| Directory      | Description                              |
| -------------- | ---------------------------------------- |
| `controllers/` | Application logic and execution flow     |
| `models/`      | Data structures and entities             |
| `views/`       | Terminal interface and user interaction  |
| `services/`    | External libraries and system operations |
| `utils/`       | Reusable utility functions               |
| `config/`      | Application configuration                |
| `assets/`      | ASCII art and visual resources           |
| `main.py`      | Application entry point                  |

## Project Status

> This project is currently under active development.

Features may be incomplete, unstable, or subject to change.
Technical documentation and additional features will be
published as development progresses.

## Intended Audience

- Cybersecurity students.
- Ethical hackers.
- Penetration testers.
- Security researchers.
- Wireless security enthusiasts.

## Disclaimer

This project is intended exclusively for educational purposes,
security research, and authorized penetration testing.

Only use this software on networks and devices that you own
or have explicit permission to assess.

The author does not encourage unauthorized or illegal activities.

## Contributing

Suggestions, feedback, and contributions are welcome as
the project evolves.

---

**Built for learning. Designed for security research.**
