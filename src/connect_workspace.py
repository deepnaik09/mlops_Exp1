from azureml.core import Workspace

# Method 1: Using config file
ws = Workspace.from_config()

# Method 2: Direct connection
ws = Workspace(
    subscription_id='f0823e20-101f-4a13-b972-86182f6afa57',
    resource_group='ml_rg',
    workspace_name='ml_workspace'
)

# Print workspace details
print(f'Workspace: {ws.name}')
print(f'Resource Group: {ws.resource_group}')
print(f'Location: {ws.location}')
