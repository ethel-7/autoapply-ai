"""
A tiny FastAPI mock job site with a simple job application form.
This is intentionally simple and safe for testing.
"""
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI()

@app.get("/apply", response_class=HTMLResponse)
def apply_form():
    return HTMLResponse(content=f"""
    <html>
      <head><title>Mock Job - Apply</title></head>
      <body>
        <h1>Mock Job Application</h1>
        <form action="/submit" method="post">
          <label>Full Name: <input name="full_name" /></label><br/>
          <label>Email: <input name="email" /></label><br/>
          <label>Resume: <textarea name="resume"></textarea></label><br/>
          <button type="submit">Submit</button>
        </form>
      </body>
    </html>
    """)

@app.post("/submit")
def submit(full_name: str = Form(...), email: str = Form(...), resume: str = Form(None)):
    # Return a simple JSON success response.
    return JSONResponse({"status": "ok", "message": "Application received", "name": full_name})

@app.get("/")
def home():
    return {"message": "Mock job site running"}
