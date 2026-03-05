# 🛡️ SentinelAI Reviewer
**The Autonomous Security Gatekeeper for GitLab**

## 🚀 Elevator Pitch
**SentinelAI Reviewer** is an autonomous DevOps tool using **Gemini 1.5 Pro** to instantly audit GitLab Merge Requests. It flags bugs and security risks with auto-labels and comments in <30 seconds, turning a slow manual process into an instant automated safeguard.

---

## 📖 The Story

### **The Inspiration**
We noticed a huge bottleneck in development: the "waiting for review" phase. While code is written in minutes, waiting for a human to spot a security flaw can take hours. We built an "AI First Responder" to review code the second it's pushed.

### **How I Built It**
* **The Trigger:** A `.gitlab-ci.yml` file that wakes up on every Merge Request.
* **The Brain:** A Python engine using the **Google Gemini 1.5 Pro API** to "read" and reason through code changes.
* **The Action:** The `python-gitlab` library, which allows the bot to post comments and security labels directly on the GitLab UI.

### **Challenges Faced**
The biggest challenge was the "Invisible ID." Initially, the script couldn't find the Merge Request ID because it was running in "Branch" mode. I had to master **Environment Injection** to pass the `$CI_MERGE_REQUEST_IID` from GitLab's cloud directly into the Python script.

### **What I Learned**
I learned that AI is most powerful when it is "invisible"—working quietly in the background of tools developers already use. I mastered secure API authentication using GitLab's masked variables instead of risky local files.

---

## 🛠️ Built With
**Python 3.9, Google Gemini 1.5 Pro API, GitLab Cloud, GitLab CI/CD (YAML), GitLab Shared Runners (Docker), `google-genai` SDK, `python-gitlab` library, `python-dotenv`.**

---

## ⚙️ How It Works
1. **Push:** Developer pushes code to a branch.
2. **Trigger:** GitLab CI/CD spins up a Docker container.
3. **Analyze:** The script fetches the "diff," sends it to Gemini, and gets a security report.
4. **Report:** The bot automatically labels the MR (e.g., `Security-Alert`) and leaves a detailed comment for the developer.

---
*Developed for the GitLab AI Hackathon 2026*
