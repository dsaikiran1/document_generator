import os
import gitlab
import google.generativeai as genai
from dotenv import load_dotenv

# 1. Setup
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
gemini = genai.GenerativeModel('gemini-2.5-flash')

# 2. Connect to GitLab
gl = gitlab.Gitlab('https://gitlab.com', private_token=os.getenv('GITLAB_TOKEN'))
project = gl.projects.get(os.getenv('GITLAB_PROJECT_ID'))

def analyze_mr(mr_iid):
    try:
        # 3. Fetch the Merge Request and the code changes (diffs)
        mr = project.mergerequests.get(mr_iid)
        changes = mr.changes()
        
        diff_content = ""
        for change in changes['changes']:
            diff_content += f"File: {change['new_path']}\n{change['diff']}\n\n"

        if not diff_content:
            print("No code changes found in this MR.")
            return

        # 4. Prompt Gemini to act as a Security & QA Engineer
        prompt = f"""
        Analyze these code changes for bugs and security risks. 
        Start your response with exactly one of these tags: [GREEN], [YELLOW], or [RED].
        [GREEN]: No issues found.
        [YELLOW]: Minor suggestions or style improvements.
        [RED]: Critical security risks or bugs found.
        
        CHANGES:
        {diff_content}
        """

        print(" Gemini is analyzing the code changes...")
        response = gemini.generate_content(prompt)

        # 5. Logic to apply GitLab Labels based on Gemini's grade
        labels = ["AI-Reviewed"] # Always keep this to show the bot ran
        
        # We check Gemini's response for the tags we asked for in the prompt
        if "[RED]" in response.text:
            labels.append("Security-Alert")
            print(" Critical issues found. Labeling RED.")
        elif "[YELLOW]" in response.text:
            labels.append("Needs-Work")
            print(" Minor issues found. Labeling YELLOW.")
        elif "[GREEN]" in response.text:
            labels.append("AI-Approved")
            print(" Code looks clean. Labeling GREEN.")

        # Update the MR with the new labels
        mr.labels = labels
        mr.save()

        # Post the comment
        mr.notes.create({
            'body': f"##  AI Security & QA Report\n\n{response.text}"
        })

        print(f"Success! AI review posted to MR !{mr_iid}")

    except Exception as e:
        print(f" Error during integration: {e}")

# Replace your __main__ block with this:
if __name__ == "__main__":
    # GitLab CI provides the MR IID automatically as 'CI_MERGE_REQUEST_IID'
    mr_id = os.getenv("CI_MERGE_REQUEST_IID")
    if mr_id:
        analyze_mr(mr_id)
    else:
        mr_id = input("Enter the Merge Request IID (the number after the !): ")
        if mr_id:
            analyze_mr(mr_id)
        else:
            print("This script is running outside of a Merge Request pipeline.")