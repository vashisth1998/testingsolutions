import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Student Request Form", page_icon="📩", layout="centered")
st.title("Student Information & Request Form")
st.write("Apni details bharein aur submit karein.")

# Apna Web3Forms Access Key yahan paste karein
ACCESS_KEY = "fe06934d-0950-40ac-a7aa-b02d176d76bd"

form_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
  * {{ box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
  body {{ margin: 0; padding: 4px; background: transparent; color: #1f2937; }}
  .row {{ display: flex; gap: 14px; margin-bottom: 14px; }}
  .col {{ flex: 1; }}
  label {{ display: block; font-size: 14px; font-weight: 500; margin-bottom: 6px; color: #374151; }}
  input, select, textarea {{
    width: 100%; padding: 10px 12px; border: 1px solid #d1d5db; border-radius: 8px;
    font-size: 14px; background: #f9fafb; transition: border-color 0.2s;
  }}
  input:focus, select:focus, textarea:focus {{
    outline: none; border-color: #1a73e8; background: #ffffff;
  }}
  textarea {{ resize: vertical; min-height: 100px; }}
  .field {{ margin-bottom: 14px; }}
  button {{
    width: 100%; padding: 12px; background: #1a73e8; color: white; border: none;
    border-radius: 8px; font-size: 15px; font-weight: 600; cursor: pointer;
  }}
  button:hover {{ background: #1557b0; }}
  button:disabled {{ background: #9ca3af; cursor: not-allowed; }}
  .msg {{
    margin-top: 14px; padding: 12px; border-radius: 8px; font-size: 14px; display: none;
  }}
  .success {{ background: #dcfce7; color: #166534; border: 1px solid #86efac; }}
  .error {{ background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }}
  @media (max-width: 520px) {{ .row {{ flex-direction: column; gap: 14px; }} }}
</style>
</head>
<body>

<form id="studentForm">
  <div class="row">
    <div class="col">
      <label>Student Name *</label>
      <input type="text" id="name" required placeholder="Enter full name">
    </div>
    <div class="col">
      <label>Roll Number *</label>
      <input type="text" id="roll_no" required placeholder="Enter roll number">
    </div>
  </div>

  <div class="row">
    <div class="col">
      <label>Course & Semester *</label>
      <input type="text" id="course" required placeholder="e.g. B.Tech CSE - 5th Sem">
    </div>
    <div class="col">
      <label>Student Email *</label>
      <input type="email" id="email" required placeholder="student@gmail.com">
    </div>
  </div>

  <div class="field">
    <label>Request Type *</label>
    <select id="request_type" required>
      <option value="Bonafide Certificate">Bonafide Certificate</option>
      <option value="NOC / Recommendation">NOC / Recommendation</option>
      <option value="Document Verification">Document Verification</option>
      <option value="Other">Other</option>
    </select>
  </div>

  <div class="field">
    <label>Details / Information Needed *</label>
    <textarea id="details" required placeholder="Jo information chahiye uski details likhein..."></textarea>
  </div>

  <button type="submit" id="submitBtn">Send Request</button>
  <div id="statusMsg" class="msg"></div>
</form>

<script>
  const ACCESS_KEY = {json.dumps(ACCESS_KEY)};
  const form = document.getElementById("studentForm");
  const btn = document.getElementById("submitBtn");
  const statusMsg = document.getElementById("statusMsg");

  form.addEventListener("submit", async function(e) {{
    e.preventDefault();
    btn.disabled = true;
    btn.textContent = "Sending...";
    statusMsg.style.display = "none";

    const name = document.getElementById("name").value.trim();
    const rollNo = document.getElementById("roll_no").value.trim();
    const course = document.getElementById("course").value.trim();
    const email = document.getElementById("email").value.trim();
    const requestType = document.getElementById("request_type").value;
    const details = document.getElementById("details").value.trim();

    const payload = {{
      access_key: ACCESS_KEY,
      subject: `${{name}} (${{rollNo}}) - ${{requestType}}`,
      from_name: name,
      replyto: email,
      "Student Name": name,
      "Roll Number": rollNo,
      "Course & Semester": course,
      "Student Email": email,
      "Request Type": requestType,
      "Details": details
    }};

    try {{
      const response = await fetch("https://api.web3forms.com/submit", {{
        method: "POST",
        headers: {{
          "Content-Type": "application/json",
          "Accept": "application/json"
        }},
        body: JSON.stringify(payload)
      }});

      const result = await response.json();
      if (result.success) {{
        statusMsg.className = "msg success";
        statusMsg.textContent = "Aapki request successfully send ho gayi hai!";
        statusMsg.style.display = "block";
        form.reset();
      }} else {{
        throw new Error(result.message || "Submission failed");
      }}
    }} catch (err) {{
      statusMsg.className = "msg error";
      statusMsg.textContent = "Error: " + err.message;
      statusMsg.style.display = "block";
    }} finally {{
      btn.disabled = false;
      btn.textContent = "Send Request";
    }}
  }});
</script>

</body>
</html>
"""

components.html(form_html, height=580)
