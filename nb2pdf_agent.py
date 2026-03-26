import json
import markdown
import pdfkit


config = pdfkit.configuration(
    wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
)


with open("nb2.ipynb", "r", encoding="utf-8") as f:
    data = json.load(f)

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


for cell in data["cells"]:

  
    if cell["cell_type"] == "markdown":
        text = "".join(cell["source"])
        html += markdown.markdown(text)

   
    elif cell["cell_type"] == "code":
        code = "".join(cell["source"])
        html += f"<pre>{code}</pre>"

        for output in cell.get("outputs", []):

            if "text" in output:
                out = "".join(output["text"])
                html += f"<div class='output'>{out}</div>"

            if "data" in output and "text/plain" in output["data"]:
                out = "".join(output["data"]["text/plain"])
                html += f"<div class='result'>{out}</div>"


html += "</body></html>"


pdfkit.from_string(html, "output.pdf", configuration=config)

print(" PDF Generated Successfully!")