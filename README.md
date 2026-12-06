# Pandas Data Cleaner Website
#### Video Demo:  <https://youtu.be>
#### Description:
- In partial completion of the CS50x grading system.
- A small web app that takes in up to 10 MB CSV or XLSX (single sheet) files and cleans it through the user's selected cleaning operations. It returns the cleaned file in the user's desired output file type while also displaying the changes made. 
## Project structure and file breakdown
### app.py
- The file that handles the data validation and server routes. 
#### GET /
- Simply renders the template *index.html* while passing it the constants *CLEANING_OPERATIONS* and *MISSING_VALUE_OPTIONS*.
#### POST /clean
- Gets the data the user passed in and validates it to prevent cheeky behaviour.
- Passes the dataframe and operations selected to the cleaning function *clean_df* from the helper file *cleaners.py* for cleaning.
- Renders the *results.html* template while passing it the needed data for the download of cleaned file and changelog in said HTML file.
#### GET /download/<file_id>
- The route that allows the users to download their cleaned file through the special id from the *POST /clean* route.
### helpers.py
- Has the helper function *apology* which was inspired by the helper function of the same name and usage from CS50 Finance.
#### apology(error_code: int=400, error_text: str="Something went wrong") -> tuple
###  cleaners.py
- The main file of the repository.
- Uses 9 cleaning functions to clean the dataframe, done in the order of the 2-dimensional tuple *PIPELINE_ORDER*.
#### clean_df(df: pandas.DataFrame, ops: list) -> tuple
- The main function of this file; the only one to be called in app.py.
### requirements.txt
- Has the needed libraries & modules.
- Run *pip install -r requirements.txt* for the packages to install.
### templates/
- Has all of the template HTML files.
#### layout.html
- The layout file; extended in every other file in the templates directory.
- Uses dark mode, mostly because I made it in a dark Linux rice.
- The logo is simply an emoji; a choice I made to save space, and so I won't have to spend time foolishly trying to find a suitable image.
#### index.html
- The home and upload page.
- Uses Jinja2 for the cleaning operations selection by looping through the items of *ops* and *missing_ops* via a for loop.
#### apology.html
- Displays the error code and error text to the user.
- Meant to help the user not return back here.
#### results.html
- Allows the user to download their newly cleaned file.
- Displays the following:
* Before vs After shape
* Changelog
- Via a Jinja2 for loop.
* Data Preview
- Shows the first 20 rows of the newly cleaned file.
- Uses Jinja2 for loops.
### test_tables
- Has the test tables I use for testing during development.
- Only has *messy.csv*, no XLSX options, but it'll work the same.
## Design Choices
### Single sheet XLSX scope
- If a user uploads a valid XLSX file with multiple sheets in it, the data cleaner will only clean the first sheet.
- It is this way to prevent further mental agony.
### PIPELINE_ORDER sequence
- The *PIPELINE_ORDER* constant from *cleaners.py* is structured so because every operation affects the structure, data types, etc. which later operations depend on.
- For example, *trim_whitespace* came before *drop_empty_rows* because if a cell had contents "  ", *drop_empty_rows* would not see it as empty, but once *trim_whitespace* worked, it would be replaced by *pd.NA*, which *drop_empty_rows* does recognize.
