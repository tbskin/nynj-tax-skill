# NY/NJ Dual-State Tax Skill

A completely independent, tailored workflow repository allowing AI assistants (like Claude, ChatGPT, or Gemini) to prepare and file federal and dual-state taxes specifically for **New Jersey residents who work in New York City**.

## 🚀 How to Use This Repo With Your AI Tool

This repository provides your AI with a "brain" (`SKILL.md`) dedicated entirely to NY/NJ tax code, and a set of safe Python tools so it can do the math securely.

### Step 1: Download & Setup
1. Clone or download this repository to your local computer.
2. In your terminal, navigate to the downloaded folder:
   ```bash
   cd nynj-tax-skill
   ```
3. Install the required strictly-native Python packages so the AI can use them:
   ```bash
   pip install -r scripts/requirements.txt
   ```

### Step 2: Prepare Your Documents
Place all of your raw tax documents (W-2s, 1099s, prior year returns, Schedule K-1s) into the `source/` directory.

### Step 3: Run the AI
Open your preferred AI assistant (we recommend Claude via Claude Code, or an IDE with a powerful agent like Cursor/Cline) and point it to this directory.

Provide this exact prompt to the AI:
> "Please do my taxes using this repository. Read the `SKILL.md` file for exact rules on how to handle my NY/NJ dual-state return."

### Step 4: Follow the Guide
1. The AI will securely extract text from your `source/` documents using the local script (`pdf_extract.py`), ensuring your PDF files are never unsafely streamed as raw images.
2. The AI will ask you **mandatory localized questions** based on the prompt in `SKILL.md` (e.g., asking how many days you physically commuted to NY vs worked from NJ).
3. The AI will download blank IRS, NY (IT-203), and NJ (1040) PDF forms to the `forms/` directory.
4. It will calculate everything automatically—applying the critical NJ Credit for Taxes Paid to Other Jurisdictions (COJ)—saving its math securely to the `work/` folder.
5. Finally, the AI will use the `pdf_fill.py` script to generate your fully complete, ready-to-sign tax returns in the `output/` folder!

---

## 📂 Repository Structure

*   `SKILL.md`: The central rulebook. Instructs the AI on the exact questionnaire and tax math workflow.
*   `GUIDELINES.md`: Outlines specific edge cases like the NY "Convenience of the Employer" rule and exactly how the NJ Credit ratio works.
*   `scripts/`: Contains lightweight Python scripts the AI uses to safely extract text from PDFs, discover form fields, and fill PDFs programmatically.
*   `source/`: Drop your raw tax PDFs here.
*   `forms/`: Where the AI places downloaded blank forms.
*   `work/`: Scratchpad for the AI to store extractions and computations.
*   `output/`: Where the final, filled PDF forms will be saved.

## ⚠️ Disclaimer

This is an automated workflow script provided "as-is". It is not financial or legal advice. Always review the final filled PDF forms yourself or with a CPA before submitting them to the IRS or state tax authorities.
