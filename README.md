# Construction Management

**Construction Management** is an Odoo module to help you manage
construction projects from planning through execution and reporting. It
lets you track all project materials, labour, and expenses, and
automatically calculates profits. Key features include:

-   **Material Planning (MRP):** Plan required materials for each
    project and manage inventory levels.\
-   **Material Requests:** Create requests for materials per project,
    specifying quantities and prices. These requests can be converted
    into purchase orders (leveraging Odoo's `purchase.order`) to procure
    needed items.\
-   **Material Tracking:** Compare planned materials against actual
    usage on each project, and update statuses (Draft, Requested,
    Ordered, Received).\
-   **Labour Tracking:** Record employee work hours and costs for each
    project. (This uses Odoo's **Timesheet** functionality under the
    hood.)\
-   **Expense Tracking:** Log additional project expenses
    (e.g. equipment rental, permits) with categories and dates.\
-   **Profit & Loss Reporting:** Generate a PDF report summarizing a
    project's revenue (contract/sale value), material costs, labour
    costs, other expenses, and net profit. The P&L report is created
    with Odoo's QWeb reporting engine.

## Installation

1.  **Dependencies:** This module depends on Odoo's standard apps:
    **Project**, **Purchase**, **Stock**, **HR (Timesheets)**, and
    **Accounting**. Make sure these are installed first.\
2.  **Add to Addons Path:** Copy the module folder
    (e.g. `construction_management`) into your Odoo addons directory.\
3.  **Update App List:** In Odoo, go to *Apps* and click **Update Apps
    List** (or use the command line).\
4.  **Install Module:** Search for "Construction Management" in the Apps
    menu and install it. Ensure that any demo data (if needed) is loaded
    by enabling the demo mode or by running the provided demo data XML.

## Usage

1.  **Create a Construction Project:** Under *Projects* (or a new
    *Construction* menu), create a new **Construction Project** record.
    Enter the *Project Name*, *Start Date*, *End Date*, and the
    *Contract Value* (planned revenue). The project starts in the
    **Planned** (Draft) state.\
2.  **Plan Materials:** In the project form, use the **Material Plans**
    section to list all materials you expect to use (item name,
    quantity, notes). Change each plan's state from Draft to *Planned*
    once you've finalized requirements.\
3.  **Request Materials:** For actual material procurement, create
    **Material Requests** linked to the project. Select the product
    (from your catalog), quantity, and unit price. The total price will
    be computed automatically. Submit the request to set its state to
    *Requested*.\
4.  **Create Purchase Orders:** From a material request, you can
    generate a **Purchase Order** to procure the item. This integrates
    with Odoo's Purchase app, so all purchased materials are tracked in
    inventory. Once the order is received, update the request (and plan)
    status to *Received*.\
5.  **Track Material Usage:** As materials arrive or are used, update
    the Material Plan/Request records to reflect actual quantities. This
    helps you compare planned vs actual usage.\
6.  **Record Labour:** Go to the **Labour Entries** for the project and
    add records for each employee's work. Specify the date, number of
    hours worked, and the hourly rate. The system computes the total
    labour cost (`hours × rate`) for each entry.\
7.  **Record Other Expenses:** In the **Expenses** section of the
    project, enter any additional costs (e.g. tools, travel, permits).
    Include a description, date, amount, and category.\
8.  **Monitor Project Costs:** The project's form will automatically
    summarize total material costs, labour costs, and other expenses.
    These are computed fields that sum the respective entries.\
9.  **View Profit & Loss:** Once you have data entered, use the **Profit
    & Loss Report** to see the financial summary of the project. This
    report (a QWeb PDF) shows the project's revenue (contract value),
    all costs (materials, labour, expenses), and net profit (revenue
    minus total costs).

## Configuration

-   Ensure that employees who will log hours have their **Timesheet
    Cost** set (in the HR Employee form) so labour costs reflect true
    company expenses.\
-   Make sure products (materials) have correct units of measure and
    cost/pricing.\
-   If using analytic accounting, link the project to an analytic
    account for deeper reporting (optional).

## Demo Data

A sample data file (`demo_data.xml`) is provided. If installed in demo
mode, it will create example projects, material plans/requests, labour
entries, and expenses to illustrate how the module works.

## License

This module is released under the **LGPL-3** license. Feel free to
modify it for your needs, but remember to share improvements under the
same license.

## Author & Credits

Developed by Your Name. Contributions and improvements are welcome via
pull requests.
