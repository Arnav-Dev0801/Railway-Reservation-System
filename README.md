🚆 Railway Reservation System (Python GUI)
==========================================

A **GUI-based Railway Reservation System** built using **Python and Tkinter**, featuring **auto-generated unique IDs**, **waiting list management**, **persistent storage**, and a **modern dark-themed interface with background image**.

This project simulates a real-world railway ticket booking workflow and is designed to be **simple, stable, and hackathon-ready**.

✨ Features
----------

*   🎟️ **Ticket Booking System**
    
    *   Automatically assigns seat numbers
        
    *   Generates **unique passenger IDs**
        
*   ⏳ **Waiting List Handling**
    
    *   FIFO queue when seats are full
        
    *   Auto-upgrade from waiting list on cancellation
        
*   🔄 **Auto Refresh**
    
    *   Confirmed list updates automatically after every action
        
*   📊 **Live Seat Counter**
    
    *   Displays available seats in real time
        
*   💾 **Persistent Storage**
    
    *   Booking data is saved in a JSON file
        
    *   Data reloads automatically on restart
        
*   🖥️ **Modern GUI**
    
    *   Dark theme
        
    *   Card-style layout
        
    *   Background image support
        

🛠️ Technologies Used
---------------------

*   **Python 3**
    
*   **Tkinter** – GUI framework
    
*   **Pillow (PIL)** – Image handling
    
*   **JSON** – Data persistence
    
*   **Collections (deque)** – Waiting list queue
    

📁 Project Structure
--------------------

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   Hackathon/1st/  │  ├── Railway_Design_1.py  ├── data.json               # Auto-generated (persistent storage)  └── Metro_Train_Animated.jpg   `

🚀 How to Run
-------------

### 1️⃣ Install Requirements

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   pip install pillow   `

### 2️⃣ Ensure Files Are Present

*   Railway\_Design\_1.py
    
*   Metro\_Train\_Animated.jpg (background image)
    

### 3️⃣ Run the Application

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   python Railway_Design_1.py   `

🧪 How It Works
---------------

### Booking a Ticket

1.  Enter passenger name
    
2.  Click **Book Ticket**
    
3.  System assigns:
    
    *   Seat number (if available)
        
    *   Auto-generated Unique ID (UID)
        

### Cancelling a Ticket

1.  Enter the **Unique ID**
    
2.  Click **Cancel Ticket**
    
3.  If waiting list exists:
    
    *   Next passenger is auto-confirmed
        

### Viewing Data

*   **View Confirmed** → shows confirmed passengers
    
*   **View Waiting List** → shows waiting queue
    

🧠 Design Decisions
-------------------

*   **Unique ID System**Prevents duplicate passengers and ensures safe cancellation.
    
*   **JSON Persistence**Chosen for simplicity and reliability without databases.
    
*   **FIFO Waiting List**Implemented using deque to mimic real reservation systems.
    
*   **Card UI over Background**Ensures readability while maintaining aesthetics.
    

🎯 Use Case
-----------

This project is ideal for:

*   Hackathons
    
*   First-year Python projects
    
*   GUI application practice
    
*   Understanding queues & file handling
    

📌 Future Enhancements (Optional)
---------------------------------

*   Export tickets to PDF/CSV
    
*   Seat selection per coach
    
*   Multiple train support
    
*   Confirmation dialog before cancellation
    
*   Convert to .exe for distribution
    

👨‍💻 Author
------------

**Arnav Yadav**First-year studentPython • GUI Development • Problem Solving

🏁 Conclusion
-------------

This Railway Reservation System demonstrates **real-world logic**, **clean UI design**, and **robust state handling**, making it a strong submission for hackathons and academic projects.