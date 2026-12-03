##### SauceDemo – Test Plan

1. # Objective
    The purpose of this testing is to check whether the SauceDemo website works properly and provides a smooth shopping experience. I will mainly focus on checking the login process, browsing products, sorting products, managing the shopping cart and completing an order. I will also try different user accounts and incorrect login details to see how the website responds in different situations. My aim is to find any unexpected behaviour or issues that could affect the users.

2. # Scope
    ## In Scope
        The testing will cover the main features that a customer uses while shopping on the website which includes:
        -Checking if users can log in and log out successfully.
        -Viewing products & opening their details.
        -Sorting products by name and price.
        -Adding products to the shopping cart and removing them.
        -Entering checkout information and completing an order.
        -Checking how the website responds to incorrect or empty login details.
        -Testing the different user accounts provided by SauceDemo.
        -Observing page loading speed and checking basic behaviour across browsers.
  
    ## Out of Scope
        Some areas are not included in this testing because they are outside the scope that includes:
        a-Testing real payments or payment gateway integration.
        b-Checking the internal database and backend code.
        c-Performing advanced security or penetration testing.
        d-Performing load or stress testing with a large number of users.
        e-Testing a separate mobile application.

## 3. Testing Types
    The following are the types of testing that will be performed to check different aspects of the SauceDemo application:

    a-  Functional Testing: To check whether features such as login, product sorting, all of the cart operations and checkout work correctly.
    b- UI Testing: To check whether buttons, text fields, product images, messages, and other ui elements are displayed properly and work properly.
    c- Negative Testing: To check how the application responds to incorrect login details, empty fields and other invalid inputs.
    d- Edge Case Testing: To check situations that may not happen during normal usage such as adding multiple products or removing multiple products and handling unusual input combinations.
    e- Cross-Browser Testing: To check whether the website works consistently across different browsers.

## 4. Test Environment
    The following are the environment conditions in which I did this testing:
    a-Application URL: https://www.saucedemo.com/
    b-Operating System: MacOS
    c-Device: MacBook Air
    d-Browsers Used: Brave and Google Chrome
    e-Testing Approach: Manual testing
    f-Automation Tool : Selenium WebDriver
    g-Programming Language : Python


## 5. Test Accounts
    The following test accounts were used for the testing:
    a- standard_user : Used to check the normal working of the website.
    b- locked_out_user : Used to check how everything works for the user that has been locked out.
    c- problem_user : Used to check all the unexpected problems and behaviour of all the different features of the website.
    d- performance_glitch_user : Used to observe website's performance & its response time.


## 6. Test Cases

  ### Test Case - 1 (a)
    Feature : Login
    Account : standard_user
    Precondition : User needs to be on the login page with id, password.
    Test Steps : a- Enter the user name standard_user and password secret_sauce.
                 b- Click on login.
    Expected Result : User should reach the products page.
    Actual Result : User reached the product page.
    Status : Pass
  ### Test Case - 1 (b)
    Feature : Login
    Account : locked_out_user
    Precondition : User needs to be on the login page with id, password.
    Test Steps : a- Enter the user name locked_out_user and password secret_sauce.
                 b- Click on login.
    Expected Result : User should not get logged in and must show the message "This user has been locked out".
    Actual Result : User was not able to login and got the error message "This user has been locked out".
    Status : Pass



  ### Test Case - 2
    Feature : Product sorting 
    Account : problem_user
    Precondition : User needs to be on the products page.
    Test Steps : a- Open the sorting dropdown list.
                 b- Select the option Name (A to Z) and observe the changes in products placement.
                 c- Repeat for Name(Z to A) and then observe again.
                 d- Again Repeat for Price (low to high) and then observe again.
                 e- Again Repeat for Price(high to low) and then observe again.
    Expected Result : a- A to Z should display product names in ascending alphabetical order.
                      b- Z to A should display product names in ascending alphabetical order.
                      c- Low to high should display prices in ascending order.
                      d- High to low should display prices in descending order.
    Actual Result : Nothing changed during all the four sortings and the products remained in their original order in each option.
    Status : Fail



   ### Test Case - 3
    Feature : Cart Functionality 
    Account : standard_user
    Precondition : User needs to be on the login page.
    Test Steps : a- Log in using standard_user.
                 b- Add any product to the cart.
                 c- Verify that the number of products in the cart updates.
                 d- Open the cart and verify the product.
                 e- Remove the product.
                 f- Verify that the number of products in the cart updates again.
    Expected Result : a- Products should be added in the cart.
                      b- Number of products in cart should update.
                      c- Correct product should be present in the cart.
                      d- Product should be removed from the cart on clicking remove.
                      e- Number of product in cart should update again.
    Actual Result : Everything worked properly 
                    - Products added, removed, number of products in cart also got updated while adding or removing the products, correct products are added in cart.
    Status : Pass



   ### Test Case - 4
    Feature : Checkout Form Validation
    Account : problem_user
    Precondition : User needs to be on the login page.
    Test Steps : a- Log in using problem_user.
                 b- Add any product in the cart.
                 c- Open the cart click on checkout.
                 d- Enter first name and observe what happens.
                 e- Enter the last name and again observe what happens.
                 f- Enter zip/postal code and click on continue and observe what happens now.
    Expected Result : a- First name should get entered successfully without any change of value & remain the same what you have entered.
                      b- First name should get entered successfully without any change of value & remain the same what you have entered.
                      c- The postal code field should accept the entered postal code.
                      d- All the entered information should remain visible in their respective fields.
                      e- After clicking on continue you must move forward to the Checkout overview page.
    Actual Result : a- First name got entered sccessfully.
                    b- On entering last name, the last name field got empty and the value of first name changed to the letter that you write in last name field and last name field remains empty.
                    c- The postal code field worked correctly.
                    d- You can't use the the continue button due to missing information.
    Status : Fail



   ### Test Case - 5
    Feature : End-to-End Purchase and Order Confirmation
    Account : standard_user
    Precondition : You should be logged in and on the Products page.
    Test Steps : a- Select a product & add it to the cart.
                 b- Open the cart and verify that the selected product is present and click on checkout.
                 c- Enter your first name, last name and zip code and click on continue.
                 d- Verify the product details and total amount on the Checkout Overview page & click on finish.
                 e- Verify that the order confirmation page appears.
                 f- Verify that you can generate order receipt on clicking Generate PDF order.
    Expected Result : a- The selected product should appear in the cart.
                      b- Checkout information should be accepted.
                      c- The Checkout Overview page should display the correct product and price.
                      d- Clicking Finish should complete the order.
                      e- The order confirmation page should appear.
                      f- On clicking Generate PDF order the order receipt should get downloaded.
    Actual Result : a- Selected product appeared in the cart.
                    b- Checkout information got accepted.
                    c- The Checkout Overview page displayed the correct product and price.
                    d-Clicking Finish completed the order.
                    e- The order confirmation page appeared.
                    f- On clicking Generate PDF order the order receipt got downloaded.
    Status : Pass
 

## 7. Risk Assessment
   ### Risk Case -1 - LOGIN FAILURE
    a- Risk : Users might face problems while logging in because of authentication or validation issues.     
    b- Impact: High - As Users can't access any of the pages or products without login
    c- Likelihood: Medium – Login issues can happen due to problems with credentials or input validation.
    d- Priority: High – Login is the first step, so any issue here can stop users from using the application.
    e- Mitigation: Testing login with correct and incorrect credentials, empty fields and locked out accounts to make sure everything works properly.


   ### Risk Case - 2 - PRODUCT SORTING FAILURE
    a- Risk: Users might face problems while sorting products by name or price which can make it difficult to find the products they are looking for.     
    b- Impact: Medium – Users may have difficulty finding products in their preferred order.
    c- Likelihood: High – Sorting did not work correctly during testing with problem_user.
    d- Priority: Medium – Sorting is an important feature for users who want to find products quickly.
    e- Mitigation: Testing all the four sorting options (A to Z, Z to A, low to high and high to low) & verify that products appear in the correct order.


   ### Risk Case - 3 - CART FUNCTIONALITY FAILURE
    a- Risk: Users might face problems while adding or removing products from the cart. Sometimes selected products may not get added correctly or can't be removed.    
    b- Impact: High – Users may not be able to purchase all the products they want or remove all those products that they don't want.
    c- Likelihood: Medium - Cart functions did not work correctly during testing with problem_user.
    d- Priority: High – The shopping cart is an important part of the purchasing process.
    e- Mitigation: Checking the cart functionality with different products and different user accounts & also verifying that the correct products and item count are displayed after adding or removing the items.


   ### Risk Case - 4 - CHECKOUT FAILURE
    a- Risk: Users might face problems while entering customer information during the checkout.
    b- Impact: High – Users might not be able to complete their purchases.
    c- Likelihood:High - Checkout problems occured while testing with problem_user as while entering the last name , the first name got replaced with last name and last name field remained empty.
    d- Priority: High – Checkout is the final and most important stage of the purchasing process.
    e- Mitigation: Checking whether each checkout field accepts and retains the correct information and whether customers can proceed to the next page.


 ### Risk Case - 5 - PERFORMANCE FAILURE
    a- Risk: Users might face problems due to slow login, delayed button responses & slow product sorting.
    b- Impact: Medium - Users may not complete their purchase and leave the website if it takes too long to respond.
    c- Likelihood: High - Performance issues were visible while testing with performance_glitch_user.
    d- Priority: Medium - Slow performance affects the shopping experience, even when the main features are working.
    e- Mitigation: Comparing response times for different user accounts and browsers to identify all the performance issues.