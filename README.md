# Expense-Sharing-Application

This is a project for an Expense Sharing Application, developed for a business to manage their finance with a heirachical access structure.

## Agile Project Board

The group uses GitHub Projects to organise epics, user stories and development tasks, allocate responsibilities and track progress through the Backlog, Ready, In Progress, In Review and Done stages.

[View the group Kanban project (Luke, Yumna and Kai)](https://github.com/users/lukegit-dev/projects/1)

# Table of Contents

- Coming soon

# 1 Project Overview

Overview of topics to be discussed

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

- Coming soon

### 1.1.4 Core Behaviour

- Coming soon

## 1.2 Target Audience

Overview of who this is aimed at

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
