# 🚀 MAKS-ECLSS

> **Environmental Control and Life Support System (ECLSS) Simulator**  
> Keep your crew breathing, hydrated, and fed—before guesswork turns a mission into a crisis.

---

## 🧠 Why It Exists
On a space mission or planetary base, crew size and activity level directly dictate how fast **O₂**, **food**, and **water** burn down. Guessing supply levels or reacting too late puts everyone at risk. **MAKS-ECLSS** eliminates the guesswork with real-time resource tracking and shortage alerts.

---

## ✨ Key Features
* **📊 Resource Need & Supply Checker**  
  Calculates required O₂, food, and water based on **crew size** and **activity level** (`low`, `medium`, `high`), then compares those demands against current stock.
* **🚨 Shortage Alerts & Action Advice**  
  Flags critically low supplies and serves immediate next steps:
  * **Low Water:** Recycle urine
  * **Low O₂:** Refill oxygen tanks
  * **Low Food:** Source/acquire more rations
* **⏳ Days-Remaining Estimator**  
  Runs a day-by-day simulation loop to calculate exactly how many days of breathable air, clean water, and food remain—updating dynamically whenever crew settings or crisis conditions change.

---

## 🛠️ Tech Stack
* **Language:** Python

---

## 🚦 Getting Started
```bash
# Clone the repository
git clone [https://github.com/](https://github.com/)<your-username>/MAKS-ECLSS.git
cd MAKS-ECLSS

# Run the simulator
python main.py