Transitioning to Docker (The Real World)
Google Colab is a sandbox. It specifically blocks you from running Docker containers because you do not have root access to the underlying hardware.

To learn real-world containerization, we transition to GitHub Codespaces, which provides a full virtual machine in your browser.

What is Docker?
Imagine you are moving to a new house. Instead of packing your books, clothes, and dishes individually, you put them all inside standardized steel shipping containers. Every cargo ship and crane in the world knows exactly how to handle that box, regardless of what is inside it.

Docker does this for software. It takes your Python code, your dependencies, and your model weights, and puts them in a standardized "container."

The Codespaces Docker Lab
Follow these steps to build your first containerized microservice:

Phase 1: Setup Your Repository
Go to GitHub and create a new Public repository named mlops-docker-lab. Check the box to Add a README file.

Click the green <> Code button, go to the Codespaces tab, and click Create codespace on main.

Wait 30 seconds for your cloud-based Visual Studio Code environment to load.

Phase 2: Create Your Files
In your new Codespace, create the following three files. These represent the absolute minimum requirements for a production microservice.

1. requirements.txt (The Dependency Blueprint)

Plaintext
fastapi==0.110.0
uvicorn==0.28.0
pydantic==2.6.3
2. main.py (The API Engine)

Python
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Docker Inference Server")

class InferenceRequest(BaseModel):
    features: list[float]

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Container is running!"}

@app.post("/predict")
def predict_features(payload: InferenceRequest):
    return {"status": "success", "prediction": 1}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
3. Dockerfile (The Container Blueprint)
Note: This file has no extension. It is just named Dockerfile.

Dockerfile
# 1. Start with a lightweight Linux computer
FROM python:3.10-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy our requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the rest of our application code
COPY main.py .

# 5. Expose the port our app runs on
EXPOSE 8000

# 6. Define the command to start the server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
Phase 3: Build and Run
Open the terminal at the bottom of your Codespace and execute the following commands.

1. Build the Container Image
This tells Docker to read your Dockerfile and package your environment. Do not forget the period (.) at the end! It tells Docker to look in the current folder.

Bash
docker build -t my-ml-api .
2. Run the Container
This command starts your container. The -p 8000:8000 flag is critical: it drills a tunnel from port 8000 on your cloud machine directly into port 8000 inside the isolated container.

Bash
docker run -p 8000:8000 my-ml-api
Phase 4: Test Your Live Endpoint
Codespaces will detect the running port and show a pop-up. Click Open in Browser.

A new tab will open (likely showing a "Not Found" error).

Add /docs to the end of the URL in your browser's address bar (e.g., https://your-url.app.github.dev/docs).

You will see the interactive Swagger UI. Test your /health and /predict endpoints live!