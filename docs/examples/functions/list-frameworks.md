```python
from appwrite_console.client import Client
from appwrite_console.services.functions import Functions
from appwrite_console.models import FunctionFrameworkList

client = Client()
client.set_endpoint('https://<REGION>.cloud.appwrite.io/v1') # Your API Endpoint
client.set_project('<YOUR_PROJECT_ID>') # Your project ID

functions = Functions(client)

result: FunctionFrameworkList = functions.list_frameworks(
    queries = [], # optional
    total = False # optional
)

print(result.model_dump())
```
