Breakup Essentials – Online Store Platform: an e-commerce platform offering self-care products for those experiencing a breakup. The store 
provides items such as: Self-care boxes, bath bombs, hoodies etc

We use:
- Frontend: HTML5, CSS3
- Backend: Django (Python)
- Database: SQLite
- Static & Media Files: Handled using Django's built-in media/static management

How to Run This Project:

Prerequisites:
- Python 3.x
- Django
- Visual Studio Code 

Guideline:

1. Extract the project folder:
   - Unzip the folder and open the "finalversion" directory in Visual Studio Code.

2. Open the terminal in VS Code and navigate to the project directory:
   > cd finalversion

3. Run the Django development server:
   > python manage.py runserver

4. Open your browser and go to:
   http://127.0.0.1:8000/

5. The first page you see will be the sign in page. Please sign in with a user account:
   You can use one of the following default ones:
   - Username: Tanay
     Password: Tanay@27
or
   - Username: Angie
     Password: Angie@10

6. If you do not want to use accounts above, you can click on sign up to create your own account
   - Click the "Sign In" link.
   - Fill in the form with your username, email, password.
   - After registering, you will be redirected to the signin page. You need to sign in with your account created before for the server to save your infor. 
   Please note that if you do not sign in after creating account, you cannot purchase products.

7. Using the platform:
   - After login, you'll land on the homepage. 
   - Use the navigation bar to go to the "Breakup Essentials" product catalog. You also can click on the breakup stages or "Explore" button on the homepage, which 
   will take you to the the "Breakup Essentials" product catalog as well.
   - On the catalog page:
     1. Use the "+" button to select quantity.
     2. Click "Add to Cart" to add an item.

8. Cart functionality:
   - Click the cart icon (top right) to view your items.
   - You can:
     - Increase or decrease quantity
     - Remove items by reducing quantity to 0
     - Click "Buy Now" to complete the purchasing process.

9. After clicking "Buy Now":
   - You will be redirected to a Thank You page saying your transaction is done.

The Django admin dashboard :
- To access the Django admin dashboard (for user management and product catalog management), go to:
  http://127.0.0.1:8000/admin
-User name: Tanay
-Password: Tanay@27


Note:
This is a project for educational purpose.
