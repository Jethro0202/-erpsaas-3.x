# Chart of Accounts Knowledge

## General requirements

A Chart of Accounts (COA) is organization-specific. Do not assume a universal account number or account name. Each account should have:
- Organization ID.
- Account code.
- Account name.
- Account type and subtype.
- Parent account (optional).
- Normal balance.
- Currency restrictions (optional).
- Active/inactive status.
- Control-account designation.
- Cash-flow classification where needed.
- Tax mapping where applicable.
- Effective dates and audit history.

## Assets

### Current assets
- Cash on hand.
- Petty cash.
- Bank accounts.
- Short-term deposits.
- Accounts receivable.
- Allowance for expected credit losses / doubtful accounts (contra-asset).
- Inventory.
- Supplies on hand.
- Prepaid insurance.
- Prepaid rent.
- Other prepayments.
- Employee advances.
- Tax recoverable / input tax receivable where applicable.
- Other current receivables.

### Non-current assets
- Land.
- Buildings.
- Leasehold improvements.
- Machinery and equipment.
- Computers and office equipment.
- Furniture and fixtures.
- Vehicles.
- Construction in progress.
- Accumulated depreciation by asset class (contra-asset).
- Intangible assets.
- Accumulated amortization.
- Long-term investments.
- Security deposits.
- Deferred tax assets where applicable.

## Liabilities

### Current liabilities
- Accounts payable.
- Credit cards payable.
- Accrued expenses.
- Salaries and wages payable.
- Employee deductions payable.
- Taxes payable.
- VAT/GST/sales tax payable where applicable.
- Customer deposits / contract liabilities.
- Current portion of loans.
- Interest payable.
- Current lease liabilities.

### Non-current liabilities
- Long-term loans.
- Bonds payable.
- Non-current lease liabilities.
- Deferred tax liabilities.
- Long-term provisions.

## Equity
- Owner/member/share capital.
- Additional capital contributions.
- Retained earnings.
- Current-year earnings.
- Drawings/distributions.
- Dividends declared/payable.
- Other reserves.
- Treasury shares where applicable.

## Revenue
- Product sales.
- Service revenue.
- Subscription revenue.
- Project revenue.
- Rental income.
- Commission income.
- Interest income.
- Other operating income.
- Non-operating gains.
- Sales returns and allowances (contra-revenue).
- Sales discounts (contra-revenue).

## Expenses
- Cost of goods sold.
- Direct labor.
- Contract labor.
- Salaries and wages.
- Employee benefits.
- Rent.
- Utilities.
- Internet and telephone.
- Office supplies.
- Software and subscriptions.
- Advertising and marketing.
- Travel.
- Transportation and fuel.
- Meals (tax treatment jurisdiction-dependent).
- Insurance.
- Repairs and maintenance.
- Professional fees.
- Bank charges.
- Interest expense.
- Depreciation.
- Amortization.
- Bad debt / impairment expense.
- Inventory shrinkage/write-off.
- Taxes and licenses.
- Training.
- Donations (classification and deductibility jurisdiction-dependent).
- Other operating expenses.

## Classification rules

- Account type is a controlled enum, not free-form model output.
- The AI may recommend an existing account or request account creation.
- The AI must not create new COA accounts automatically unless the organization policy explicitly permits it.
- Control accounts (AR, AP, inventory, fixed assets, payroll liabilities) must reconcile to their subledgers.
- Inactive accounts cannot receive new postings.
- Contra-accounts must have correct presentation and normal-balance logic.
- Tax accounts must be enabled only when the entity's registration and tax setup support them.
