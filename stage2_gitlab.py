import os
import gitlab
from dotenv import load_dotenv

# 1. Load your credentials from the .env file
load_dotenv()

def run_handshake():
    # 2. Setup variables from your environment
    token = os.getenv('GITLAB_TOKEN')
    project_id = os.getenv('GITLAB_PROJECT_ID')
    
    # Validation check
    if not token or not project_id:
        print(" Error: Missing GITLAB_TOKEN or GITLAB_PROJECT_ID in .env")
        return

    try:
        # 3. Initialize the connection
        # This creates the 'gl' object to talk to GitLab
        gl = gitlab.Gitlab('https://gitlab.com', private_token=token)
        
        # 4. Access the Project
        project = gl.projects.get(project_id)
        print(f"  Connection Established!")
        print(f" Project Identified: {project.name}")

        # 5. Interaction
        # We ask for the MR number (IID) to post a test comment
        mr_iid = input("\nEnter the Merge Request IID (the number after the !): ")
        mr = project.mergerequests.get(mr_iid)
        
        print(f" Posting test comment to MR !{mr_iid}...")
        
        # 6. This creates the "Note" (comment) in the MR discussion
        mr.notes.create({
            'body': " **Doc-Sentinel Handshake Success!**\n\nMy connectivity is working. I am ready to start analyzing code changes for the GitLab Hackathon."
        })

        print(" Success! Go check your GitLab Merge Request page.")

    except Exception as e:
        print(f" Handshake Failed: {e}")

if __name__ == "__main__":
    run_handshake()