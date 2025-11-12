import requests
import os
from dotenv import load_dotenv

load_dotenv()

# secrets
url = os.getenv("url")
API_KEY = os.getenv("API_KEY")
email = os.getenv("email")

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}

# Step 1: create the data silo
createSilo_mutation = """
mutation Mutation($input: [CreateDataSilosInput!]!) {
  createDataSilos(input: $input) {
    clientMutationId
    dataSilos {
      id
      title
    }
  }
}
"""

createSilo_variables = {
  "input": [
    {
      "name": "promptAPerson",
      "title": "Charlie_PaullIntegrationXI",
      "description": "email automation integration"
    }
  ]
}

res = requests.post(url, json={"query": createSilo_mutation, "variables": createSilo_variables}, headers=headers)
silo = res.json()
print("Mutation Response success")
# Extract the Data Silo ID
silo_id = silo['data']['createDataSilos']['dataSilos'][0]['id']
print(f"\nExtracted Silo ID: {silo_id}")

# Step 2: updating mutation to set identifer to email
emailID_mutation = """
mutation UpdateDataSilo($input: UpdateDataSilosInput!) {
  updateDataSilos(input: $input) {
    dataSilos {
      id
      title
      notifyEmailAddress
      promptAVendorEmailCompletionLinkType
    }
  }
}
"""

emailID_variables = {
   "input": {
       "dataSilos": [
           {
                "id": silo_id,
                "identifiers": ["email"],
                "notifyEmailAddress": email,
                "promptAVendorEmailCompletionLinkType": "UNAUTHENTICATED_EXTERNAL_USER"
           }
       ]
   }
}
res = requests.post(url, json={"query": emailID_mutation, "variables": emailID_variables}, headers=headers)
print("Update Data Silo Response:")
print(res.json())

# Step #3: add datapoints, then make sure ACCESS is enabled
createDatapoint_mutation = """
mutation UpdateOrCreateDataPoint($input: UpdateOrCreateDataPointInput!) {
  updateOrCreateDataPoint(input: $input) {
    dataPoint {
      id
      name
    }
  }
}
"""

# Create first datapoint
createDatapoint1_variables = {
  "input": {
    "dataSiloId": silo_id,
    "name": "Datapoint 1",
    "enabledActions": ["ACCESS"]
  }
}

# Create second datapoint
createDatapoint2_variables = {
  "input": {
    "dataSiloId": silo_id,
    "name": "Datapoint 2",
    "enabledActions": ["ACCESS"]
  }
}

dataPoint_data1 = requests.post(url, json={"query": createDatapoint_mutation, "variables": createDatapoint1_variables}, headers=headers)
print("\nCreate Datapoint 1 Response:")
print(dataPoint_data1.json())

dataPoint_data2 = requests.post(url, json={"query": createDatapoint_mutation, "variables": createDatapoint2_variables}, headers=headers)
print("\nCreate Datapoint 2 Response:")
print(dataPoint_data2.json())