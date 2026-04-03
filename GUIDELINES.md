# Dual-State Handling Guidelines and Edge Cases

When the AI prepares a dual-state return (New York Non-Resident / New Jersey Resident), intricate rules apply that standard federal preparation ignores. This file documents edge case logic the AI should leverage.

## 1. The Convenience of the Employer Rule
New York imposes a strict "Convenience of the Employer" rule. If an individual is employed by a New York employer and works remotely from New Jersey *for their own convenience*, New York will still tax those days as if they were worked in New York.
*   **Exception:** True necessity. If the employer requires the employee to work in New Jersey (e.g., they don't have an office in NY equipped to seat the employee), the employee allocates wages based on physical days.
*   **AI Handling:** Ask the user if their remote days are for their convenience or employer necessity. If "convenience," allocate 100% of the wage to NY.

## 2. Capital Gains and Property Sourcing
*   **Stock Market (Intangible):** Sourced to the state of absolute residence (New Jersey). NY does not tax non-resident stock capital gains.
*   **Real Estate (Tangible):** If the user sold an apartment in Manhattan but lived in New Jersey, that specific Capital Gain is New York-sourced. NY will tax it.
*   **AI Handling:** Always ask what exactly was sold on form 8949.

## 3. The New Jersey COJ Credit Calculation
The mechanism to prevent double taxation is the NJ *Credit for Income or Wage Taxes Paid to Other Jurisdictions*.
*   You must identify the exact dollar amount of income that was taxed by **both** states simultaneously.
*   You divide the "Doubly Taxed Income" by "Total NJ Income" to find a percentage.
*   You multiply the "Total NJ Tax" by that percentage to find the maximum allowable credit.
*   The actual credit is the lesser of the 'Maximum Allowable Credit' and the 'Actual Tax Paid to New York'.
*   **AI Handling:** Never apply a 1:1 deduction without running this ratio test.

## 4. NYC Local Tax
*   New York City imposes an income tax *only* on NYC residents. Because the user is a New Jersey resident, even if they physically report to an office in Manhattan 5 days a week, they **do not** pay NYC local tax.
*   **AI Handling:** If W-2 Box 19 (Local income tax) has withholding for NYC, but the user was an NJ resident for the entire 365-day year, the user is entitled to a full refund of that specific local withholding. Form IT-203 should be used to claim that refund.
