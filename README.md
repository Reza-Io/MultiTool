# MultiTool
Overview & Project Identity
MultiTool is a lightweight, interactive console application developed in Python by Reza Mohaddesi (v1.6.3). Engineered with an emphasis on straightforward arithmetic, everyday measurement conversions, and console utilities, the script presents an accessible multi-function menu designed for students and novice programmers.
The application operates as a standalone CLI script with an interactive terminal loop. Upon passing an initial access passcode check, users enter an 8-function control hub that runs up to 100 interaction cycles per session. The design prioritizes readable control flow using standard conditional trees (if/elif/else), zero third-party external dependencies, and explicit console feedback across all operations.
Features & Menu Reference
MultiTool organizes distinct numerical and formatting workflows into a centralized numerical selection menu:
OptionFeatureInput RequiredOperational Logic / Output1Score & Average DiagnosisName, Grade/Avg (0.0–20.0)Categorizes academic achievement: 0–10 (Zaiif), >10–17 (Motvaset), >17–20 (Alliy), or Error.2Heart SeparatorName 1, Name 2Concatenates two string inputs with an embedded heart emoji (Name1❤ Name2).3Personal Details FormatterName, Family, National ID, DateFormats personal biographical fields with clean tab-spaced console columns ( ).4Age CalculationCalendar standard (1: Iran, 2: US/West), Birth yearCalculates relative age from reference milestones (Solar Hijri 1405 or Gregorian 2027).53-Score Average CalculatorThree independent scores (<= 20)Sequentially checks scores below 20; returns arithmetic mean (Score1 + Score2 + Score3) / 3.6Arithmetic CalculatorOperation (1: +, 2: -, 3: *, 4: /), two operandsPerforms fundamental floating-point arithmetic with built-in zero-division prevention (No Zero).7Even / Odd CheckerAny numerical valueApplies modulo operation (n % 2 == 0) to classify values as Even or Odd.8Physical Unit ConverterSub-option (1–4) and numerical quantityConverts density ($g/cm^3 \leftrightarrow kg/m^3$) and length ($cm \leftrightarrow m$) using powers of 10.9ExitNoneBreaks the program cycle gracefully with a farewell prompt.
Each routine concludes with a polite terminal closing prompt (Bye👋) and returns the terminal display directly to the central menu until an exit or cycle completion occurs.
Prerequisites & Getting Started
System Requirements
MultiTool requires any standard Python 3.x runtime. It relies purely on the Python standard library built-ins (input, print, float, and control flow mechanisms), requiring no external package installations via pip.
Execution
In accordance with standard script execution procedures documented in the Python 3 Command Line Documentation, launch the script directly from your terminal or shell prompt:
# Clone repository
git clone https://github.com/Reza-Io/MultiTool.git
cd MultiTool

# Run the password-protected version
python "هوش مصنوعی با رمز .py"

# Or execute the direct-access variant
python "هوش مصنوعی بدون رمز.py"

Authentication
For the password-protected edition, enter the predefined security key at the initial prompt:
Default Passcode: 1212
If authenticated, the program displays the centered banner and initiates the interactive selection loop. Entering an incorrect passcode terminates execution immediately.
Security, Logic Notes & Future Roadmap
Input & Logic Observations
Numeric Parsing: Calculation fields utilize Python's built-in float() parser. Users must enter valid decimal or integer digits; alphanumeric strings will trigger standard interpreter ValueError stops.
Division-by-Zero Handling: Sub-option 4 in Calculator module 6 validates against divisor 0, prints No Zero, and safely bypasses calculation using continue.
Loop Ceiling: The runtime session loop is bound to 100 continuous cycles (for i in range(100)), after which execution finishes naturally.
Roadmap
Adding structured exception handling for non-numeric input values.
Dynamic current-year retrieval for the age calculator module.
Expansion of physical unit conversion factors (volume, temperature, and imperial metrics).
Author & References
Author: Reza Mohaddesi (@Reza-Io)
Project Repository: GitHub — Reza-Io/MultiTool
Current Stable Release: Version 1.6.3
References
Python Software Foundation. (2026). Command line and environment: Interface options & script invocation. Python 3 Documentation.
