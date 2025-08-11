# jira_client.py
from jira import JIRA
import config

def create_jira_ticket(summary, description):
    """Creates a 'Bug' ticket in the specified Jira project."""
    try:
        jira = JIRA(
            options={'server': config.JIRA_SERVER},
            basic_auth=(config.JIRA_USER_EMAIL, config.JIRA_API_KEY)
        )

        issue_dict = {
            'project': {'key': 'SCRUM'},
            'summary': summary,
            'description': description,
            'issuetype': {'name': 'Bug'},
        }

        new_issue = jira.create_issue(fields=issue_dict)
        print(f"✅ Successfully created Jira ticket: {new_issue.key}", flush=True)
        return new_issue.key

    except Exception as e:
        print(f"❌ Error creating Jira ticket: {e}", flush=True)
        return None