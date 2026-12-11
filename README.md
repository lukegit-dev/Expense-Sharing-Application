# Expense-Sharing-Application

This is a project for an Expense Sharing Application, developed for a business to manage their finance with a heirachical access structure.

## Agile Project Board

The group uses GitHub Projects to organise epics, user stories and development tasks, allocate responsibilities and track progress through the Backlog, Ready, In Progress, In Review and Done stages.

[View the group Kanban project (Luke, Yumna and Kai)](https://github.com/users/lukegit-dev/projects/1)
[Deployment (Via Python Anywhere)](https://testhertsky25aaa.pythonanywhere.com/web/index.html)
This Deployment is temprimental and the site only provides free access one month and it requires reactivating prior to the 11th of every month. 
## Deployment Information

Download the full zip from github [lukegit-dev/Expense-Sharing-Application](https://github.com/lukegit-dev/Expense-Sharing-Application)
Execute command in the root directory of the project
```terminal 
python3 flask/flask-routing.py

alternatively
py flask/flask-routing.py
# Table of Contents

- [1.0 Project Overview](#10-project-overview)
- [1.1 Initial System Specification](#11-initial-system-specification)
- [1.2 Target Audience](#12-target-audience)
- [2.0 Features](#20-features)
- [3.0 Agile Development](#30-agile-development)
- [4.0 System Design](#40-system-design)
- [5.0 User Guide](#70-user-guide)
- [6.0 Known Limitations](#80-known-limitations)
- [7. References (code)](#10-references-code)


# 1 Project Overview

Expendix is a web based application designed to allow businesses to manage expenses and budgets in one place rather than relying on seperate spreadsheets. Standard users can submit their expenses, Team Leaders can manage their teams expenses and users, while Finance Admins can do it all create budgets allocate funds, create new users move them between teams and more. 
## 1.1 Initial System Specification

The requirements for the Expense-Sharing Application have been identified while accommodating the needs of the target users. They have been split into two categories (Functional and Nonfunctional requirements). Functional requirements show the core features and operations that the application must provide, while non-functional requirements make sure that the application is up to standards in terms of usability, accessibility, and performance. These requirements will guide the design and development of the application ensuring the applications is built to a satisfactory standard.

### 1.1.1 User Requirements

| **No.** | **Requirement**            | **Description**                                                                                          |
| ------- | -------------------------- | -------------------------------------------------------------------------------------------------------- |
| 1       | Ease-of-use                | The system should be intuitive and easy to use for all users, regardless of their technical proficiency. |
| 2       | Accessibility              | The system should be accessible to users with disabilities, including those with visual impairments.     |
| 3       | Assisted access            | The system should allow a team leader to perform actions on behalf of a team member when needed.         |
| 4       | Secure authentication      | The system should allow users to log in securely using a username or email and password.                 |
| 5       | Role-based access          | The system should restrict access to features and data based on the user’s assigned role.                |
| 6       | Budget management          | Authorised users should be able to create, edit, and manage department budgets.                          |
| 7       | Expense categorisation     | Expenses should be categorised to support clear financial review.                                        |
| 8       | Expense monitoring         | Authorised users should be able to monitor department spending against budgets at a glance.              |
| 9       | Expense history            | Submitted expenses should be tracked and viewable at later dates.                                        |
| 10      | Mobile and desktop support | The system should work on work laptops and Android mobile devices.                                       |
| 11      | Colour-safe reporting      | Charts and reports should not rely solely on red/green colour coding.                                    |
| 12      | Clear workflows            | The system should provide clear, step-by-step instructions for administrative tasks.                     |
| 13      | Self-service expenses      | Users should be able to submit their own expenses with minimal effort.                                   |
| 14      | Personal data protection   | Users should only be able to view their own submitted expenses and permitted personal information.       |

### 1.1.2 System Requirements

| **No.** | **Requirement**        | **Description**                                                                                                                                                                           |
| ------- | ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1       | User authentication    | The system must allow users to log in using their account details.                                                                                                                        |
| 2       | Account management     | The users should be able to view and update permitted personal account information (e.g. password).                                                                                       |
| 3       | Role based access      | The system must restrict access to features and information according to the users assigned roles (e.g. a team member should not have access to other team members personal information). |
| 4       | Budget management      | Authorised individuals should be able to create and edit budgets (e.g. finance staff should be able to set and manage budgets for different departments).                                 |
| 5       | Budget monitoring      | The system should allow authorised users to monitor department expense against the set out budget.                                                                                        |
| 6       | Expense entry          | Users should be able to enter work related expenses.                                                                                                                                      |
| 7       | Expense categorisation | The expenses should be categorised to effectively review where the money is going.                                                                                                        |
| 8       | User administration    | Authorised users should be able to create, update and remove user accounts.                                                                                                               |
| 9       | Department management  | Authorised users should be able to view and manage department information.                                                                                                                |
| 10      | Expense history        | The submitted expenses should be tracked and be able to be viewed at later dates.                                                                                                         |

#### 1.1.2.1 Non Functional Requirements 

| Requirement | Description |
| --- | --- |
| Usability | Forms and navigation should be consistent and easy to understand. |
| Security | Passwords should be hashed and access checked on the backend. |
| Compatibility | The application should work across the team's development environments and common browsers. |
| Maintainability | Frontend, routing and database operations should be separated. |
| Data integrity | Inputs should be validated before records are written. |


### 1.1.3 Interaction Design

During the first design stage, we produced a series of hand-drawn wireframes to establish how users would interact with the Expense Sharing Application.

The designs use a consistent navigation bar, with the application name positioned on the left and navigation options on the right. Tables, forms and graphical summaries are used to present information in a structured format. During the early stages this design was left open with the rightmost navigation entries refered to as Nav 1 through 3. 

These wireframes provided an initial reference for development and were subject to changes throughout the development process.

#### 1.1.3.1 Login Page

![Initial Login Design](docs/wireframes/03-login.png)

The login page allows users to authenticate using their username or email address and password. This placeholder text was a later addition including the getting started section as well.

That Getting Started section provides access to help documentation and contact information for the finance and IT departments. This is intended to support users who may require assistance familiarising themselves with the application.

#### 1.1.3.2 Dashboard

![Initial Dashboard Design](docs/wireframes/07-dashboard.png)

The dashboard provides users with an overview of financial activity within the application.

The first design includes a personalised welcome message,
shortcuts for expense management, and a chart displaying expenditure by category.

The information and navigation options available to users will depend on their assigned account permissions.

Later the bar chart showing previous spending by month was added to fill the User Interface and provide useful information on hand. 
#### 1.1.3.3 Expense Management

![Initial Expense List Design](docs/wireframes/04-expense-list.png)

The expense management page provides a central location for viewing and managing expense records.

The design includes a search field and filters for budget, category, status and date range. Expenses are displayed in a table containing their identification number, date, description, budget, creator and status.

Users can navigate to individual expense records or create new expenses using the relevant controls.

#### 1.1.3.4 Creating an Expense

![Initial New Expense Design](docs/wireframes/02-new-expense.png)

The expense creation page allows users to enter the information required to record an expense.

The proposed form includes department, category, amount, date and description fields, alongside an option to upload a receipt.

A budget summary is positioned alongside the form to provide financial context, including the allocated budget, remaining balance and proportion of the budget spent.

#### 1.1.3.5 Expense Details and Approval

![Initial Expense Details Design](docs/wireframes/01-expense-details.png)

The expense details page presents information relating to an individual expense, including its amount, date, category, associated budget and current status.

The initial design also includes approval and rejection controls, highlighted in red on the wireframe to indicate that these controls are intended for authorised supervisors or finance staff only.

This design supports the proposed hierarchical access structure of the application.

#### 1.1.3.6 Budget Management

![Initial Budget List Design](docs/wireframes/06-budget-list.png)

The budget management page provides authorised users with an overview of departmental budgets.

Budgets are organised into a table containing the budget identifier, department, allocated amount and controls for opening or editing individual budgets.

A financial year selection allows users to navigate between different accounting periods.

#### 1.1.3.7 Budget Details

![Initial Budget Details Design](docs/wireframes/05-budget-details.png)

The budget details page provides more detailed information about an individual departmental budget.

The initial design includes the allocated amount, current expenditure, responsible individuals and a table of recent spending activity.

Additional controls allow authorised users to review or edit budget information. The design also considers reporting functionality and navigation between
financial years.

#### 1.1.3.8 Design Considerations

The initial interface designs were produced with the following considerations:

- Consistent navigation across application pages.
- Clear separation between information and controls.
- Structured forms to simplify data entry.
- Tabular layouts for financial and administrative records.
- Search and filtering to improve access to information.
- Role-based access to sensitive functionality.
- Graphical summaries to support financial decision-making.
- Clear text labels to reduce reliance on colour alone.


### 1.1.4 Core Behaviour

When a user logs in, the backend validates their credentials and creates a session. Requests made through the interface are passed through Flask to the relevant backend resource handler, which checks permissions and retrieves or modifies records in the SQLite database. The result is returned to the frontend.

## 1.2 Target Audience

The application is aimed at employees, team leaders, finance staff and system administrators. The following profiles were developed to identify their different requirements.

### 1.2.1 User Profiles

#### 1.2.1.1 Team Leader – Omar

| **Attribute**           | **Detail**                                                          |
| ----------------------- | ------------------------------------------------------------------- |
| **Age**                 | 27                                                                  |
| **Occupation**          | Front of House Manager at FMO                                       |
| **Location**            | Boston                                                              |
| **Devices**             | Windows Laptop (work issued), and an android mobile                 |
| **Tech comfort**        | Familiar with Microsoft Office and Other office productivity tools. |
| **Accessibility needs** | N/A                                                                 |

Omar is the Front of House Manager at FMO in Boston, he is responsible for client relations, reception and outreach to local businesses. Much of his work is through WhatsApp, email and office 365, He often struggles with managing the spreadsheets for finance and requires support from a member of the finance team.

#### 1.2.1.2 Team Member – Charles Philip Arthur George

| **Attribute**           | **Detail**                                                                                    |
| ----------------------- | --------------------------------------------------------------------------------------------- |
| **Age**                 | 77                                                                                            |
| **Occupation**          | Receptionist at FMO                                                                           |
| **Location**            | Boston                                                                                        |
| **Devices**             | Windows Laptop (work issued), Landline, and an android mobile                                 |
| **Tech comfort**        | Comfortable with office tasks, and familiar with different systems such as VoIP terminals etc |
| **Accessibility needs** | macular degeneration                                                                          |

Charles is a Receptionist in Boston, much of his role is communication and he often phones and escorts people to their destination. He mostly works around his eyesight by minimising his usage of the laptop preferring "the old fashioned way". He isn't required to do much finance work bar declaring his mileage when he works at an alternate site, Omar often does this for the team.

#### 1.2.1.3 Finance Team – Kayliegh Malcolm Old

| **Attribute**           | **Detail**                                                                                    |
| ----------------------- | --------------------------------------------------------------------------------------------- |
| **Age**                 | 32                                                                                            |
| **Occupation**          | Finance Manager at FMO                                                                        |
| **Location**            | Luton                                                                                         |
| **Devices**             | Windows Laptop (work issued), and an android mobile                                           |
| **Tech comfort**        | Comfortable with basic web navigation; prefers graphical interfaces, familiar with QuickBooks |
| **Accessibility needs** | Deuteranopia (red-green) colour blindness                                                     |

Kayliegh is a Finance Manager at FMO, based in Luton. Her role mostly involves financial records management, account handling, and working with financial software such as QuickBooks. She primarily uses a Windows work laptop given to her, and an Android mobile. She is comfortable navigating web applications and prefers a graphical user interface (GUI) over command line interfaces. Due to her red-green colour blindness (deuteranopia), she sometimes finds it difficult to distinguish between certain colours, particularly when reviewing financial information presented through colour-coded charts, figures, or indicators.

#### 1.2.1.4 Systems Admin – Luca Almond

| **Attribute**           | **Detail**                                                                                                                                               |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Age**                 | 20                                                                                                                                                       |
| **Occupation**          | Systems Administrator at FMO                                                                                                                             |
| **Location**            | Welwyn Garden City                                                                                                                                       |
| **Devices**             | Linux Laptop (work issued), and an android mobile                                                                                                        |
| **Tech comfort**        | Comfortable with complex systems and interfaces; prefers graphical interfaces, familiar with many complex tools used to manage their network and systems |
| **Accessibility needs** | Mild Learning Difficulties comorbid with executive dysfunction                                                                                           |

Luca is a Systems Administrator at FMO, based in Welwyn Garden City. He is comfortable working with complex systems and interfaces, regularly using a Linux work laptop and has an Android mobile to manage networks and IT infrastructure, preferring graphical interfaces and is familiar with a range of advanced technical tools. Despite being confident with technology, Luca has mild learning difficulties alongside executive dysfunction, meaning he can sometimes struggle with organising tasks, maintaining focus, and can find working through complex problems more challenging. Despite this, when given clear instructions, he found that he can work more efficiently through a task when information is well structured and helps with his management.

# 2.0 Features

- Epic: Authentication & Sessions
- Epic: Expense Management
- Epic: Budget Management
- Epic: User/Department Admin
- Epic: UI & Accessibility
- Epic: Documentation
- Epic: Help Guide/User Manual
- Epic: High level Features of the program

## 2.1 Feature Implementation

### 2.1.1 Task: Authentication and Sessions

**Database Table (specifically authentication and users)** Develop the Database, it's handler python in regards to the authentication and users table

**Authentication pathway (python)** Develop the authentication backend, accept the provided username/email and hashed password and compare with the recorded entry in the database and if present

**Authentication UI/Functionality (HTML and python)** Develop the basic ui front end, purely the form and the making of the post request, tjhis is to test the functionality. IT does not need css, styling etc.

### 2.1.2 Expense Management

Users submit expenses through an HTML form which passes the details to the backend for validation and storage. Expenses are listed according to the user's role and department. Administrators and team leaders can approve or reject eligible expenses, with the decision recorded in the database.

### 2.1.3 Budget Management

Budgets are stored against a department or the organisation as a whole. The budget interface allows users to search, filter and view permitted budgets, whilst administrators can create new allocations. Budget and expense records are related through the assigned budget ID.

### 2.1.4 User and Department Administration

Administrators can create, view, edit and delete accounts. Team leaders can manage permitted standard accounts within their department. The user listing uses JavaScript to retrieve records from the backend and supports searching, filtering and pagination. The backend validates account details and prevents the removal of the last enabled administrator.

### 2.1.5 UI and Accessibility

We used HTML, CSS and JavaScript for the interface. Breadcrumbs allow users to navigate between pages and the shared stylesheet gives forms and tables a consistent appearance. Permissions are checked on the backend rather than relying on hiding buttons.

### 2.1.6 Backend Structure

As the Flask routing file is within its own folder for readability of the repository, Python was initially unable to import the backend dispatcher. We used `pathlib` to identify the project root without having to hardcode paths for each developer's computer.

```python
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
```


# 3.0 Agile Development

We used GitHub Projects to allocate tasks and track progress through the Kanban board. Kai primarily worked on authentication and user administration, Luke on budgets and departments and Yumna on expenses and the interface. We used Git to integrate the work, with separate commits for individual changes.

| Epic | User story |
| --- | --- |
| Authentication | As a user I want to log in so that I can access my account. |
| Expenses | As an employee I want to submit expenses so that my spending can be recorded. |
| Approvals | As a team leader I want to review my department's expenses. |
| Budgets | As an administrator I want to allocate and monitor departmental budgets. |
| Administration | As an administrator I want to manage user accounts and permissions. |
| UI | As a user I want consistent navigation so that I can find the relevant pages. |

During development we encountered a merge conflict when authentication and budget functionality were changed within the same database file. We resolved the conflict by retaining both sets of changes.

| Risk | Mitigation |
| --- | --- |
| Database conflicts | Back up the database and coordinate schema changes. |
| Different development environments | Use portable paths and document dependencies. |
| Incorrect permissions | Validate access on the backend and test different roles. |
| Limited time | Prioritise core functionality. |

# 4.0 System Design

The system is seperated into the frontend, Flask routing, resource handlers and database functions so that differetn features could be developed independent of one another 

```mermaid 
flowchart TD
    subgraph Browser["🌐 https://localhost:5000"]
        A[Web browser]
    end

    subgraph Backend["⚙️ Flask Backend"]
        B[Flask routing] --> C[Backend dispatcher]
        C --> D[Resource handler]
        D --> E[(SQLite database)]
    end

    A --> B

```

## 4.1 Database Design 
We chose SQLite as it allowed us to work on the application without needing a database centrally for all of us. This also meant we could all seperately work with our own databases without haviong to setup complicated DBMS Systems to handle development conflicts. The database we designed is split into 5 tables:


| Table | Purpose |
|---|---|
| Users | Stores user accounts, passwords (hashed) and roles. |
| Departments | Stores departments and their supervisors. |
| Budgets | Stores budget allocations and financial information. |
| Expenses | Stores expenses and their associated budgets. |
| authentication | Stores user sessions and their expiration times. |

## 4.2 System Behaviour

The application uses Flask to receive requests from the frontend and pass them to the relevant backend function. Before retrieving or modifying information, the backend checks the user's session and their permissions.

| Function | Behaviour |
|---|---|
| Authentication | Validate credentials, create session, redirect to dashboard. |
| Create | Validate permissions and input, insert record into database. |
| Read | Validate permissions, retrieve permitted records. |
| Update | Validate permissions and input, update existing record. |
| Delete | Validate permissions, remove selected record where supported. |
| Logout | Delete authentication session, return to login page. |

# 5.0 Known Limitations

Due to the time constraints of the project, we prioritised the core functionality of the application. If we were to continue development, there are several areas we would improve.

| Limitation | Future improvement |
|---|---|
| SQLite | Move to a database server such as PostgreSQL for larger deployments. |
| Accessibility | Further testing with assistive technologies. |
| Department management | Expand department administration functionality. |
| Financial reporting | Introduce downloadable reports and graphs. |
| Security | Move hardcoded credentials and secret keys outside the source code. |

# 6.0 References (Code)
FreeFrontend (n.d.) CSS Login Forms. Available at: https://freefrontend.com/css-login-forms/ (Accessed: 11 December 2026).
GeeksforGeeks (n.d.) sys.path in Python. Available at: https://www.geeksforgeeks.org/python/sys-path-in-python/ (Accessed: 2 December 2026).
GeeksforGeeks (n.d.) Python – Import Module from Different Directory. Available at: https://www.geeksforgeeks.org/python/python-import-module-from-different-directory/ (Accessed: 5 December 2026).
GeeksforGeeks (n.d.) Python SQLite. Available at: https://www.geeksforgeeks.org/python/python-sqlite/ (Accessed: 1 December 2026).
Lucas Paganini (n.d.) Early Returns – Code Patterns in JavaScript. Available at: https://www.lucaspaganini.com/academy/early-returns-code-patterns-in-javascript/ (Accessed: 11 November 2026).
MDN Web Docs (n.d.) Using the Fetch API. Available at: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch (Accessed: 01 December 2026).
MDN Web Docs (n.d.) URLSearchParams. Available at: https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams (Accessed: 11 December 2026).
MDN Web Docs (n.d.) FormData. Available at: https://developer.mozilla.org/en-US/docs/Web/API/FormData (Accessed: 11 December 2026).
MDN Web Docs (n.d.) Sending Forms Through JavaScript. Available at: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_forms_through_JavaScript (Accessed: 11 December 2026).
MDN Web Docs (n.d.) Conditional (Ternary) Operator. Available at: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator (Accessed: 8 December 2026).
MDN Web Docs (n.d.) Async Function. Available at: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function (Accessed: 1 December 2026).
MDN Web Docs (n.d.) JSON.stringify(). Available at: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify (Accessed: 8 December 2026).
Pallets (n.d.) Flask Documentation – Quickstart. Available at: https://flask.palletsprojects.com/en/stable/quickstart/ (Accessed: 11 December 2026).
Pallets (n.d.) Werkzeug Documentation – Utilities. Available at: https://werkzeug.palletsprojects.com/en/stable/utils/ (Accessed: 11 December 2026).
Python Software Foundation (n.d.) pathlib – Object-Oriented Filesystem Paths. Available at: https://docs.python.org/3/library/pathlib.html (Accessed: 9 December 2026).
Python Software Foundation (n.d.) sys – System-Specific Parameters and Functions. Available at: https://docs.python.org/3/library/sys.html (Accessed: 10 December 2026).
Python Software Foundation (n.d.) sqlite3 – DB-API 2.0 Interface for SQLite Databases. Available at: https://docs.python.org/3/library/sqlite3.html (Accessed: 10 December 2026).
RandomKeygen (n.d.) Random Hex Generator. Available at: https://randomkeygen.com/random-hex (Accessed: 10 December 2026).
Stack Overflow (n.d.) Python Directory Settings – Path(file).resolve().parent. Available at: https://stackoverflow.com/questions/78466287/python-directory-settings-path-file-resolve-parent (Accessed: 10 December 2026).
W3Schools (n.d.) CSS Flexbox. Available at: https://www.w3schools.com/css/css3_flexbox.asp (Accessed: 11 December 2026).
W3Schools (n.d.) HTML & CSS Box Model. Available at: https://www.w3schools.com/htmlcss/htmlcss_box_model.asp (Accessed: 29 November 2026).
W3Schools (n.d.) CSS Form Elements. Available at: https://www.w3schools.com/css/css_form_elements.asp (Accessed: 8 November 2026).
W3Schools (n.d.) JavaScript Array filter() Method. Available at: https://www.w3schools.com/jsref/jsref_filter.asp (Accessed: 2 December 2026).
W3Schools (n.d.) JavaScript Array sort() Method. Available at: https://www.w3schools.com/jsref/jsref_sort.asp (Accessed: 9 December 2026).
W3Schools (n.d.) JavaScript Array slice() Method. Available at: https://www.w3schools.com/jsref/jsref_slice_array.asp (Accessed: 11 November 2026).
W3Schools (n.d.) JavaScript Array Iteration. Available at: https://www.w3schools.com/js/js_array_iteration.asp (Accessed: 26 November 2026).
W3Schools (n.d.) HTML DOM Document createElement() Method. Available at: https://www.w3schools.com/jsref/met_document_createelement.asp (Accessed: 18 November 2026).
W3Schools (n.d.) HTML DOM Element addEventListener() Method. Available at: https://www.w3schools.com/jsref/met_element_addeventlistener.asp (Accessed: 11 December 2026).
W3Schools (n.d.) SQL WHERE Clause. Available at: https://www.w3schools.com/sql/sql_where.asp (Accessed: 11 December 2026).
W3Schools (n.d.) SQL UPDATE Statement. Available at: https://www.w3schools.com/sql/sql_update.asp (Accessed: 11 December 2026).
W3Schools (n.d.) SQL Examples. Available at: https://www.w3schools.com/sql/sql_examples.asp (Accessed: 11 December 2026).
