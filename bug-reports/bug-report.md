# Bug Report – SauceDemo

## BUG-1 – Incorrect Product Images

a- Bug Type: UI/Functional
b- Test Account: problem_user
c- Test Environment:macOS (Brave and Google Chrome browsers were used)
d- Severity: Medium
e- Priority:Medium
f- Description : Incorrect product images are visible on the products page.
g- Preconditions: Access SauceDemo website with valid credentials (user ID & password), login & access the products page.
h- Steps to Reproduce:  1- Open the SauceDemo website
                        2- Log in using the problem_user account.
                        3- You can observe the images displayed on the products page.
i- Expected Result: Each product should display its respective product image.
j- Actual Result: All six products display the same dog image instead of their actual product image.
k- Reproducibility: Observed during initial testing & reproduced during retesting.
l- Evidence: ![Bug 1](<evidence/bug - 1 - wrong product image.png>)
m- Status: Open



## BUG-2 – Product Sorting Functionality Issue

a- Bug Type: Functional
b- Test Account: problem_user
c- Test Environment:macOS (Brave and Google Chrome browsers were used)
d- Severity: Medium
e- Priority:Medium
f- Description : Product sorting functionality does not work correctly.
g- Preconditions: Access SauceDemo website with valid credentials (user ID & password), login & access the products page.
h- Steps to Reproduce:  1- Open the SauceDemo website
                        2- Log in using the problem_user account.
                        3- Open sorting dropdown list.
                        4- Select different sorting options.
                        5- Observe the order in which products are displayed.
i- Expected Result: Products should be arranged according to the selected sorting option.
j- Actual Result: Products remain in the default A–Z order despite selecting other sorting options.
k- Reproducibility: Observed during initial testing & reproduced during retesting.
l- Evidence: ![Bug 2](<evidence/bug-2- sorting problem.mov>)
m- Status: Open



## BUG-3 – Cart Addition and Removal Functionality Issue

a- Bug Type: Functional
b- Test Account: problem_user
c- Test Environment:macOS (Brave and Google Chrome browsers were used)
d- Severity: High
e- Priority: High
f- Description : Cart addition and removal functionality does not work correctly for certain products.
g- Preconditions: Access SauceDemo website with valid credentials (user ID & password), login & access the products page.
h- Steps to Reproduce:  1- Open the SauceDemo website
                        2- Log in using the problem_user account.
                        3- Try to add different products to the cart.
                        4- Now try to remove the added prducts.
                        5- Observe the results while adding and removing different products from the cart.
i- Expected Result: Users should be able to add and remove all available products without any problem.
j- Actual Result: Some products cannot be added to the cart and some added products cannot be removed.
k- Reproducibility: Observed during initial testing & reproduced during retesting.
l- Evidence: ![Bug 3](<evidence/bug -3- cart functionality issue.mov>)
m- Status: Open



## BUG-4 – Checkout Form Input Functionality Issue

a- Bug Type: Functional
b- Test Account: problem_user
c- Test Environment:macOS (Brave and Google Chrome browsers were used)
d- Severity: High
e- Priority: High
f- Description : Checkout form does not correctly accept the customer's last name.
g- Preconditions: Valid credentials and at least one product added to the cart.
h- Steps to Reproduce:  1- Open the SauceDemo website
                        2- Log in using the problem_user account.
                        3- Add a product to the cart.
                        4- Open the cart & click on checkout
                        5- Enter first name, last name and postal/zip code.
                        6- Click Continue.
i- Expected Result: All input fields should accept their respective values and allow the user to continue with checkout.
j- Actual Result: Entering the last name replaces the first name, while the last name field remains empty. The user cannot proceed with checkout.
k- Reproducibility: Observed during initial testing & reproduced during retesting.
l- Evidence: ![Bug 4](<evidence/bug-4-checkout issue.mov>)
m- Status: Open



## BUG-5 – Slow Website Performance

a- Bug Type: Performance
b- Test Account: performance_glitch_user
c- Test Environment:macOS (Brave and Google Chrome browsers were used)
d- Severity: Medium
e- Priority: Medium
f- Description : The website responds slowly while performing different actions using the performance_glitch_user account.
g- Preconditions: Access to the SauceDemo website with valid credentials.
h- Steps to Reproduce:  1- Open the SauceDemo website
                        2- Log in using performance_glitch_user.
                        3- Perform product sorting and cart operations.
                        4- Repeat the same actions using standard_user.
                        5- Compare response times.
i- Expected Result: The website should respond promptly when users perform different actions.
j- Actual Result: Login, product sorting and button responses are noticeably slower compared to the standard_user account.
k- Reproducibility: Observed during initial testing & reproduced during retesting.
l- Evidence: ![Bug 5](<evidence/bug-5 - performance of performance_glitch_user.mov>)
             ![Bug 5](<evidence/bug -5- normal performance of standard_user.mov>)
m- Status: Open