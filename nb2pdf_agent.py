import json
import markdown
import pdfkit

# 👉 Set wkhtmltopdf path (IMPORTANT for Windows)
config = pdfkit.configuration(
    wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
)

# 👉 Read notebook
with open("nb2.ipynb", "r", encoding="utf-8") as f:
    data = json.load(f)

# 👉 Start HTML
html = """
<html>
<head>
<style>
body { font-family: Arial; padding: 20px; }
h1 { text-align: center; }
pre { background: #f4f4f4; padding: 10px; border-radius: 5px; }
.output { color: green; margin-bottom: 10px; }
.result { color: blue; margin-bottom: 10px; }
</style>
</head>
<body>
<h1>Notebook Report</h1>
"""

# 👉 Process cells
for cell in data["cells"]:

    # MARKDOWN
    if cell["cell_type"] == "markdown":
        text = "".join(cell["source"])
        html += markdown.markdown(text)

    # CODE
    elif cell["cell_type"] == "code":
        code = "".join(cell["source"])
        html += f"<pre>{code}</pre>"

        for output in cell.get("outputs", []):

            # print output
            if "text" in output:
                out = "".join(output["text"])
                html += f"<div class='output'>{out}</div>"

            # result output (like 5+5)
            if "data" in output and "text/plain" in output["data"]:
                out = "".join(output["data"]["text/plain"])
                html += f"<div class='result'>{out}</div>"

# 👉 End HTML
html += "</body></html>"

# 👉 Convert to PDF
pdfkit.from_string(html, "output.pdf", configuration=config)

print("✅ PDF Generated Successfully!")