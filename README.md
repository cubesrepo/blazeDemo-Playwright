**Hello**🖐 **Automated Testing for Blaze Demo Website with Playwright, Pytest, POM, Allure Reports, and Jenkins Pipeline**

This project automates testing of the Blaze Demo application, covering key features like Search for booking, Purchase Booking ticket. 

___________________________________________

🎯 **Pre-requisites:**
- Python 3.11.9
- Any browsers(Chrome, Firefox, Edge)
- Browsers: Chrome, Firefox, Edge 
- Playwright installed (pip install playwright)
___________________________________________

▶ **Test Execution**

Run commands: 
1. Install Dependecies:

       pip install -r utilities/requirements.txt
2. Install Playwright browsers:

       playwright install
2. Run the test with Allure report:

       pytest -v --alluredir=reports/allure-result
   or specifying browser

       pytest -v --alluredir=reports/allure-result
    

**To run this on jenkins**
1. Add item name, click Pipeline and click OK
   <br>
   ![img.png](img.png) 
2. Scroll down and navigate to Pipeline then select "pipeline script from SCM" > Select Git > Paste the Repo URL and click Apply and Save
   <br>
   ![img_1.png](img_1.png)
3. Click build now
   <br>
   ![img_2.png](img_2.png)



    
   
   
    