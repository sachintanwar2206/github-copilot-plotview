import datetime
import logging
import os
import json
import requests
from azure.storage.blob import BlobServiceClient
from azure.identity import DefaultAzureCredential
import azure.functions as func

app = func.FunctionApp()

@app.timer_trigger(schedule="0 0 4 * * *", arg_name="myTimer", run_on_startup=False,
              use_monitor=False) 
def GitHubCopilotMetricsCollector(myTimer: func.TimerRequest) -> None:
    if myTimer.past_due:
        logging.info('The timer is past due!')

    logging.info('Python timer trigger function executed.')
    
    try:
        # Get environment variables
        github_token = os.environ.get('GITHUB_TOKEN')
        github_enterprise = os.environ.get('GITHUB_ENTERPRISE')
        storage_account_name = os.environ.get('STORAGE_ACCOUNT_NAME')
        container_name = os.environ.get('CONTAINER_NAME')
        
        # Validate required environment variables
        if not all([github_token, github_enterprise, storage_account_name, container_name]):
            logging.error("Missing required environment variables")
            return

        # Fetch GitHub Copilot metrics
        metrics = fetch_copilot_metrics(github_token, github_enterprise)
        
        if not metrics:
            logging.error("Failed to fetch Copilot metrics")
            return
        
        # Store metrics in Azure Blob Storage using managed identity
        store_metrics_to_blob(metrics, storage_account_name, container_name)
        
        logging.info("Successfully fetched and stored Copilot metrics")
    
    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")

def fetch_copilot_metrics(token, enterprise):
    """
    Fetch GitHub Copilot metrics for the enterprise using the dedicated metrics endpoint
    """
    logging.info(f"Fetching Copilot metrics for enterprise: {enterprise}")
    
    # Calculate date range (yesterday's data)
    yesterday = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)
    date_str = yesterday.strftime("%Y-%m-%d")
    
    # GitHub Copilot metrics endpoint
    url = f"https://api.github.com/enterprises/{enterprise}/copilot/metrics?since={date_str}&until={date_str}"
    
    # Headers for GitHub API authentication
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }
    
    # Make the API request
    try:
        response = requests.get(url, headers=headers, verify=False)
        response.raise_for_status()  # Raise an exception for 4xx/5xx responses
        
        result = response.json()
        
        if not result:
            logging.warning(f"No metrics data returned for date: {date_str}")
        
        return result
    
    except requests.exceptions.RequestException as e:
        logging.error(f"Request error: {str(e)}")
        return None

def store_metrics_to_blob(metrics, account_name, container_name):
    """
    Store metrics to Azure Blob Storage using managed identity
    """
    # Generate timestamp for filename
    yesterday = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)
    timestamp = yesterday.strftime("%Y-%m-%d")

    blob_name = f"copilot_metrics_{timestamp}.json"
    
    logging.info(f"Storing metrics to blob: {blob_name}")
    
    try:
        # Use DefaultAzureCredential which will use managed identity when deployed
        credential = DefaultAzureCredential()
        blob_service_client = BlobServiceClient(
            account_url=f"https://{account_name}.blob.core.windows.net",
            credential=credential,            
        )
        
        # Get container client
        container_client = blob_service_client.get_container_client(container_name)
        
        # Create container if it doesn't exist
        if not container_client.exists():
            container_client.create_container()
        
        # Get blob client
        blob_client = container_client.get_blob_client(blob_name)
        
        # Upload metrics as JSON
        metrics_json = json.dumps(metrics, indent=2)
        blob_client.upload_blob(metrics_json, overwrite=True)
        
        logging.info(f"Successfully uploaded metrics to {blob_name}")
        
    except Exception as e:
        logging.error(f"Error storing metrics to blob: {str(e)}")
        raise