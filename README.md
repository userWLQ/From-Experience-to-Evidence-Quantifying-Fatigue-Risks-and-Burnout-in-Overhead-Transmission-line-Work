# Research on From Experience to Evidence: Quantifying Fatigue Risks and Burnout in Overhead Transmission-line Work

> **The purpose of this document is to serve as a user guide for the program underlying this thesis.**

## Installation

- **Prerequisites**: 

  ######    **Python Environment**:

  - Python 3.8+ (Tested with Python 3.13)
  - Ensure your editor has the Chinese language pack installed.
  VS Code: You can install it by following these steps: Open VS Code and press Ctrl+Shift+X (Windows/Linux) or Cmd+Shift+X (Mac) to open the Extensions Marketplace. Search for "Chinese (Simplified) Language Pack for Visual Studio Code" and install it. After installation, press Ctrl+Shift+P (Windows/Linux) or Cmd+Shift+P (Mac) to open the command palette, type "Configure Display Language," and select "zh-cn" (Simplified Chinese).Restart VS Code.
  PyCharm: Plugins (Ctrl+Alt+S).Search for "Chinese".Install "Chinese (Simplified) Language Pack / 中文语言包" estart PyCharm and the interface will switch to Chinese automatically.
  If using other editors, you can search for the corresponding operation process yourself.
  - Required packages:

    ```bash
    pip install numpy matplotlib scipy
    ```

  ######    **Data Files**:

  Prepare the following input files in the project root directory:

  - `risk_Mental Health Questionnaire.txt`, `risk_Occupational Psychology Questionnaire.txt`, `risk_Fatigue Inventory.txt` - Raw Data
  - `info_processed.txt` - Feature Information File with Sensitive Data Redacted

  ###### Program file

  Prepare the following program files in the project root director

  - ```
    - Related.py
    - pearson_num.py
    - Scale.py
    - Table_Calculation.py
    - plot_features_per_questionnaire.py
    ```
    
  
  

- **Installation Steps**:

  1. **Clone the repository**:

     ```bash
     git clone https://github.com/userWLQ/From-Experience-to-Evidence-Quantifying-Fatigue-Risks-and-Burnout-in-Overhead-Transmission-line-Work
     cd projectname
     ```

  2. ***Prepare directory structure**:*
     Ensure the following files are in the project root:
  
     ```
     ├── risk_Mental Health Questionnaire.txt
     ├── risk_Occupational Psychology Questionnaire.txt
     ├── risk_Fatigue Inventory.txt
     ├── info_processed.txt
     ├── Related.py
     ├── pearson_num.py
     ├── Scale.py
     ├── Table_Calculation.py
     ├── plot_features_per_questionnaire.py
     ```
  
- ### Execution Order

Run scripts in the following sequence for full analysis:

1. `Related.py` - Preprocess the data and generate Fatigue.txt .
2. `pearson_num.py` - Calculate the Pearson correlation coefficient.
3. `Scale.py` - Calculate the transformation matrix and statistical indicators.
4. `Table_Calculation.py` - Calculate user scores and sort them.
5. ` plot_features_per_questionnaire.py` - Generate various boxplots.

## Usage

* Download all working files;

* install required packages: numpy matplotlib scipy;

  ```bash
  pip install numpy matplotlib scipy
  ```

* Run the `Related.py` file; it will generate  `pearson*.txt` and  `Fatigue.txt` ;

* Run the `pearson_num.py` file:

  Use `pearsonMHQ.txt` as input to obtain the correlations between Mental Health Questionnaire items and fatigue.  
  Use `pearsonOPQ.txt` as input to obtain the correlations between Occupational Psychology Questionnaire items and fatigue.

* Run the `Scale.py` file,  it will generate  `Fatigue.txt`and `matrix*.txt`;

* Run the `Table_Calculation.py` file

  Use `matrixMHQ.txt` as input to obtain the correlations between Mental Health Questionnaire's scores and associated `boxplot*.txt` .  
  Use `matrixOPQ.txt` as input to obtain the correlations between Occupational Psychology Questionnaire's scores and associated `boxplot*.txt` .


-  Run the `CalculateScoresplot_*.py` file, generate various boxplots.

