# NY/NJ Dual-State Tax Skill

A completely independent, tailored workflow for AI assistants (like Claude) to prepare and file federal and dual-state taxes specifically for **New Jersey residents who work in New York City**.

## What This Does

This skill provides a guided, strict set of instructions for the AI to:
1. Extract data from your tax PDFs (W-2, Schedule K-1, 1099, etc.).
2. Ask you critical questions unique to the NY/NJ relationship (e.g., physical workdays in NY, exact sourcing of Capital Gains or K-1s).
3. Compute Federal Taxes (Form 1040, 8949, Schedule D).
4. Compute New York Non-Resident Taxes (Form IT-203), factoring in proper wage allocation.
5. Compute New Jersey Resident Taxes (Form NJ-1040), automatically applying the Credit for Taxes Paid to Other Jurisdictions (COJ) to avoid double taxation.
6. Programmatically fill the downloaded blank official IRS, NY, and NJ PDF forms with the exact calculated values.

## How to Use This

To use this skill, ensure you have your raw tax documents in the `source/` folder and simply provide this entire repository to your AI assistant.

Example Prompt:
> "Please do my taxes using this repository. Read the `SKILL.md` file for exact rules on how to handle my NY/NJ dual-state return."

## Folder Structure

*   `SKILL.md`: The central "brain" of the skill. Instructs the AI on the exact workflow.
*   `scripts/`: Contains Python scripts the AI uses to safely extract text from PDFs, discover form fields, and fill PDFs programmatically.
*   `source/`: Drop your raw tax PDFs here (W-2s, 1099s, prior year returns).
*   `forms/`: Where the AI places downloaded blank forms.
*   `work/`: Scratchpad for the AI to store extractions and computations.
*   `output/`: Where the final, filled PDF forms will be saved.

## Disclaimer

This is an automated workflow script provided "as-is". It is not financial or legal advice. Always review the final filled PDF forms yourself or with a CPA before submitting them to the IRS or state tax authorities.
