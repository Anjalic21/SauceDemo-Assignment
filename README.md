## Purpose
The purpose of this project was to test the functionality of the SauceDemo website and understand how it works. I performed manual testing to identify and document bugs and used Python with Selenium to automate three important user flows. I wanted to verify that users can log in successfully, complete the checkout process and that locked-out users are correctly prevented from logging in. Through this project, I aimed to check whether the website behaves as expected in both positive and negative testing scenarios.


## Tools Used
I used Python to write the code and Selenium to automate the testing process. Google Chrome and Brave were used to test the website and VS Code was used to write, edit & run the automation scripts.

## Project Structure
I divided my project into three main folders. The automation folder contains the three Python scripts for login, checkout and locked-out user testing. The test-plan folder contains the test cases and scenarios, while the bug-reports folder contains the issues I identified during manual testing.

## Installation
To set up the project, I first installed Python and Google Chrome. I created a Python virtual environment named .venv to keep the project dependencies separate.

I created the virtual environment using:   python3 -m venv .venv

I activated it using the following command:     source .venv/bin/activate

## Dependencies
I used Selenium for browser automation. I installed the required dependencies using the following command: pip install -r requirements.txt

## Execution Instructions
I used the VS Code terminal to run each automation script separately:
python automation/test_login.py
python automation/test_checkout.py
python automation/test_locked_user.py

## Test Results
All three automation tests passed successfully. The login test verified successful login, the checkout test verified that an order could be completed, and the locked-out user test verified that access was correctly denied.

## Known Limitations
While running the scripts in my tested environment, a LibreSSL warning appeared in the terminal. It did not affect the execution of my automation scripts or the test results but its effect may depend on the environment in which the project is run.