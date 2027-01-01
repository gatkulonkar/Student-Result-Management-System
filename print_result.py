import webbrowser
import os

def create_marksheet(student):

    html = f"""
<!DOCTYPE html>
<html>

<head>
<title>Student Marksheet</title>

<style>

body{{
    font-family:Arial;
    background:#f2f2f2;
    padding:30px;
}}

.container{{
    width:800px;
    margin:auto;
    background:white;
    padding:30px;
    border-radius:10px;
    box-shadow:0px 0px 15px gray;
}}

.print-btn{{
    position:fixed;
    top:20px;
    right:20px;
    background:#2563EB;
    color:white;
    border:none;
    border-radius:8px;
    padding:12px 22px;
    font-size:16px;
    font-weight:bold;
    cursor:pointer;
    box-shadow:0 4px 10px rgba(0,0,0,0.3);
    transition:0.3s;
}}

.print-btn:hover{{
    background:#1D4ED8;
    transform:scale(1.05);
}}

@media print{{
    .print-btn{{
        display:none;
    }}
}}

h1,h2,h3{{
    text-align:center;
}}

.info{{
    font-size:18px;
    margin-top:10px;
}}

table{{
    width:100%;
    border-collapse:collapse;
    margin-top:20px;
}}

table,th,td{{
    border:1px solid black;
}}

th,td{{
    padding:10px;
    text-align:center;
}}

.footer{{
    margin-top:40px;
    text-align:right;
    font-weight:bold;
}}

.logo{{
    width:65px;
    height:65px;
    display:block;
    margin:0 auto 10px auto;
    border-radius:50%;
    object-fit:cover;
    border:3px solid #2563EB;
    background:white;
}}

</style>

</head>

<body>

<button class="print-btn"
onclick="window.print()">
🖨 Print Marksheet
</button>

<div class="container">
<div style="text-align:center;">

<img src="logo.png" class="logo" alt="College Logo">

<h1
style="margin-bottom:5px;color:#2563EB;">
ANNASAHEB MAGAR MAHAVIDYALAYA
</h1>

<h3 style="margin-top:0;;color:#555;">
Savitribai Phule Pune University
</h3>
</div>

<hr>

<h2 style="margin:15px 0;">
STATEMENT OF MARKS
</h2>

<table style="margin-top:20px;">
<tr>
<td><b>Roll No</b></td>
<td>{student[0]}</td>

<td><b>Class</b></td>
<td>{student[2]}</td>
</tr>

<tr>
<td><b>Name</b></td>
<td>{student[1]}</td>

<td><b>Date</b></td>
<td>2026</td>
</tr>
</table>

<h3 style="margin-top:25px;">Subject Wise Marks</h3>

<table style="margin-top:10px;">
    <tr>
        <th>Sr No</th>
        <th>Subject</th>
        <th>Marks Obtained</th>
        <th>Out Of</th>
    </tr>

    <tr>
        <td>1</td>
        <td>Python Programming</td>
        <td>{student[3]}</td>
        <td>100</td>
    </tr>

    <tr>
        <td>2</td>
        <td>Java Programming</td>
        <td>{student[4]}</td>
        <td>100</td>
    </tr>

    <tr>
        <td>3</td>
        <td>Data Structures</td>
        <td>{student[5]}</td>
        <td>100</td>
    </tr>

    <tr>
        <td>4</td>
        <td>Mathematics</td>
        <td>{student[6]}</td>
        <td>100</td>
    </tr>

    <tr>
        <td>5</td>
        <td>English</td>
        <td>{student[7]}</td>
        <td>100</td>
    </tr>

    <tr style="font-weight:bold;background:#f3f7ff;">
        <td colspan="2">TOTAL</td>
        <td>{student[8]}</td>
        <td>500</td>
    </tr>
</table>

<h3>Total : {student[8]}</h3>

<h3>Percentage : {student[9]:.2f}%</h3>

<h3>Grade : {student[10]}</h3>

<h3>Result : {"PASS" if student[10] != "Fail" else "FAIL"}</h3>

<hr>

<table style="width:100%; border:none; margin-top:50px;">
<tr>

<td style="border:none; text-align:left;">
_________________<br>
Class Teacher
</td>

<td style="border:none; text-align:center;">
_________________<br>
Principal
</td>

<td style="border:none; text-align:right;">
_________________<br>
Exam Controller
</td>

</tr>
</table>

<div class="footer">
    © 2026 Student Result Management System
</div>

</div>

</body>

</html>
"""

    with open("marksheet.html", "w", encoding="utf-8") as file:
        file.write(html)

    webbrowser.open("file://" + os.path.abspath("marksheet.html"))
