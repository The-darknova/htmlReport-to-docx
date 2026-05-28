# HTML Report to DOCX Converter

This tool converts HTML reports (such as EDR reports) containing Canvas/SVG charts into a formatted Microsoft Word document (.docx). EDRs often use heavy JavaScript frameworks to render graphs which do not copy/paste cleanly into word documents. This script solves that by fully rendering the page in a headless browser, converting the active Canvas charts into frozen base64 image strings, and then compiling the final result into a DOCX file.

## Prerequisites

- Python 3.7+
- [Pandoc](https://pandoc.org/installing.html) installed on your system (Required by `pypandoc` to compile the layout into Word)

## Installation

1. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Install the necessary Playwright browsers (required for headless rendering):
   ```bash
   playwright install chromium
   ```

## Usage

Run the script by providing the path to your input HTML file.

```bash
python html-to-docx-render.py <input_html_file> [-o <output_docx_file>]
```

### Examples

**Basic usage:**
Automatically generates the `.docx` file in the same directory using the same name as the input file.
```bash
python html-to-docx-render.py ManagementReport.html
```

**Specifying an output file name:**
```bash
python html-to-docx-render.py ManagementReport.html -o CustomReportName.docx
```


