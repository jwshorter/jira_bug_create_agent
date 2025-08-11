# main.py
import time
from google.cloud import pubsub_v1
import config
import jira_client
import gemini_client

def process_message(message: pubsub_v1.subscriber.message.Message) -> None:
    """Callback function to process a single Pub/Sub message."""
    try:
        error_log = message.data.decode("utf-8")
        print(f"📩 Received error log: {error_log[:100]}...", flush=True)

        # 1. Get a fix suggestion from Gemini
        suggestion = gemini_client.get_fix_suggestion(error_log)
        print(f"💡 Gemini Suggestion: {suggestion}", flush=True)

        # 2. Create the Jira ticket
        jira_summary = f"Automated Bug Report: {error_log.splitlines()[0]}"
        jira_description = (
            "An automated error was detected in the logs.\n\n"
            "h2. Error Details\n"
            f"{{code:java}}\n{error_log}\n{{code}}\n\n"
            "h2. AI-Powered Suggestion\n"
            f"{suggestion}"
        )
        print("Creating JIRA ticket", flush=True)
        jira_client.create_jira_ticket(jira_summary, jira_description)

    except Exception as e:
        print(f"❌ Failed to process message: {e}", flush=True)
    finally:
        # Acknowledge the message so Pub/Sub doesn't resend it
        message.ack()

def main():
    """Starts the Pub/Sub subscriber to listen for messages indefinitely."""
    subscriber = pubsub_v1.SubscriberClient()
    subscription_path = subscriber.subscription_path(
        config.GCP_PROJECT_ID, config.GCP_PUBSUB_SUBSCRIPTION_ID
    )

    # The `with` statement ensures that the subscriber is properly closed when the block exits.
    with subscriber:
        streaming_pull_future = subscriber.subscribe(subscription_path, callback=process_message)
        print(f"🚀 Agent is running. Listening for messages on {subscription_path}...", flush=True)

        try:
            # Block the main thread to listen for messages.
            # This will also raise any exceptions encountered in the background thread.
            streaming_pull_future.result()
        except Exception as e:
            print(f"❌ An error occurred while listening for messages: {e}", flush=True)
            streaming_pull_future.cancel()  # Trigger the shutdown.
            streaming_pull_future.result()  # Block until the shutdown is complete.
            print("\nAgent shut down.", flush=True)

if __name__ == "__main__":
    main()