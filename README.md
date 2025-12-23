# Website Group Order

This Odoo 18 addon allows individual customers on your eCommerce website to contribute to a **Group Order**. This is ideal for companies that want to allow employees to pick their own meals or products, but pay for everything with a single consolidated invoice at the end.

## Features

- **Unique Group Codes**: Generate a "Company Code" for a group of orders.
- **Express Checkout**: Customers can "Pay as Group" directly from the cart page, skipping address entry forms.
- **Guest Support**: Captures Name and Phone Number for the individual without requiring a full user account.
- **Immediate Confirmation**: Orders linked to a group are confirmed without requiring immediate payment.
- **Consolidated Invoicing**: One-click generation of a single invoice for the entire group, billed to the secondary partner (company).

## Installation

1. Copy the `website_group_order` folder into your Odoo addons directory.
2. Restart your Odoo server.
3. Activate Developer Mode.
4. Go to **Apps > Update App List**.
5. Search for `Website Group Order` and click **Install** or **Upgrade**.

## How It Works

### 1. Setup a Group Order
An administrator or website manager creates a Group Order in the backend:
- Navigate to **Website > eCommerce > Group Orders**.
- Create a new record:
    - **Name**: e.g., "Company Lunch December 22nd"
    - **Group Code**: e.g., `LUNCH123` (must be unique).
    - **Company/Payer**: Select the partner who will be paying the final invoice.
- Ensure the state is set to **Open**.

### 2. Customer Order Flow
Individual users visit the website and shop as usual:
- Add items to the cart.
- On the **Cart** page (before Checkout), click the **Pay as Group** button.
- Enter the code `LUNCH123`, your **Name**, and **Phone Number**.
- Click **Join Group**.
- The order is immediately confirmed and the user is redirected to the confirmation page.

### 3. Finalizing and Invoicing
Once all individual orders are in:
- Open the Group Order in the backend (**Website > Orders > Group Orders**).
- You will see all linked orders in the **Orders** tab.
- Click the **Create Invoice** button in the top left.
- Odoo will generate a single `out_invoice` (draft) for the "Company/Payer" partner, containing all lines from all linked Sale Orders.

## Technical Details

- **Inherited Models**: `sale.order` (Added `group_order_id`, `group_order_user_name`, `group_order_user_phone`)
- **New Models**: `group.order`
- **Routes**:
    - `/shop/group_order/pay`: Validates the code, links the SO, assigns Company Partner, and confirms it.
