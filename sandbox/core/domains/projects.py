from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import Project, Task, ProjectStatus, TaskStatus, Employee

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── Projects ──────────────────────────────────────────────
# Model: Project, Task

def create_project(project_name: str, start_date: str, end_date: str, budget: float, status: str) -> dict:
    valid_statuses = [c[0] for c in ProjectStatus.choices]
    if status not in valid_statuses:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        
    project = Project.objects.create(
        ProjectName=project_name,
        StartDate=date.fromisoformat(start_date),
        EndDate=date.fromisoformat(end_date),
        Budget=budget,
        Status=status
    )
    return _serialize(project)

def get_project(project_id: int) -> dict:
    try:
        project = Project.objects.get(pk=project_id)
        return _serialize(project)
    except Project.DoesNotExist:
        raise ValueError(f"Project with id {project_id} not found")

def list_projects(status: str = None) -> list:
    qs = Project.objects.all()
    if status is not None:
        valid_statuses = [c[0] for c in ProjectStatus.choices]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        qs = qs.filter(Status=status)
    return [_serialize(p) for p in qs]

def update_project(project_id: int, **fields) -> dict:
    ALLOWED = {'ProjectName', 'StartDate', 'EndDate', 'Budget', 'Status'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")
        
    if 'Status' in fields:
        valid_statuses = [c[0] for c in ProjectStatus.choices]
        if fields['Status'] not in valid_statuses:
            raise ValueError(f"Invalid status '{fields['Status']}'. Must be one of: {valid_statuses}")

    try:
        project = Project.objects.get(pk=project_id)
    except Project.DoesNotExist:
        raise ValueError(f"Project with id {project_id} not found")

    if 'StartDate' in fields and isinstance(fields['StartDate'], str):
        fields['StartDate'] = date.fromisoformat(fields['StartDate'])
    if 'EndDate' in fields and isinstance(fields['EndDate'], str):
        fields['EndDate'] = date.fromisoformat(fields['EndDate'])

    for k, v in fields.items():
        setattr(project, k, v)
    project.save()
    return _serialize(project)

def create_task(project_id: int, assigned_to: int, task_name: str, start_date: str, due_date: str, status: str) -> dict:
    try:
        project = Project.objects.get(pk=project_id)
    except Project.DoesNotExist:
        raise ValueError(f"Project with id {project_id} not found")
        
    try:
        employee = Employee.objects.get(pk=assigned_to)
    except Employee.DoesNotExist:
        raise ValueError(f"Employee with id {assigned_to} not found")

    valid_statuses = [c[0] for c in TaskStatus.choices]
    if status not in valid_statuses:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")

    task = Task.objects.create(
        ProjectID=project,
        AssignedTo=employee,
        TaskName=task_name,
        StartDate=date.fromisoformat(start_date),
        DueDate=date.fromisoformat(due_date),
        Status=status
    )
    return _serialize(task)

def get_task(task_id: int) -> dict:
    try:
        task = Task.objects.get(pk=task_id)
        return _serialize(task)
    except Task.DoesNotExist:
        raise ValueError(f"Task with id {task_id} not found")

def list_tasks(project_id: int = None, assigned_to: int = None, status: str = None) -> list:
    qs = Task.objects.all()
    if project_id is not None:
        try:
            project = Project.objects.get(pk=project_id)
            qs = qs.filter(ProjectID=project)
        except Project.DoesNotExist:
            raise ValueError(f"Project with id {project_id} not found")
            
    if assigned_to is not None:
        try:
            employee = Employee.objects.get(pk=assigned_to)
            qs = qs.filter(AssignedTo=employee)
        except Employee.DoesNotExist:
            raise ValueError(f"Employee with id {assigned_to} not found")

    if status is not None:
        valid_statuses = [c[0] for c in TaskStatus.choices]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        qs = qs.filter(Status=status)

    return [_serialize(t) for t in qs]

def update_task(task_id: int, **fields) -> dict:
    ALLOWED = {'ProjectID', 'AssignedTo', 'TaskName', 'StartDate', 'DueDate', 'Status'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    if 'Status' in fields:
        valid_statuses = [c[0] for c in TaskStatus.choices]
        if fields['Status'] not in valid_statuses:
            raise ValueError(f"Invalid status '{fields['Status']}'. Must be one of: {valid_statuses}")

    try:
        task = Task.objects.get(pk=task_id)
    except Task.DoesNotExist:
        raise ValueError(f"Task with id {task_id} not found")

    if 'ProjectID' in fields:
        try:
            project = Project.objects.get(pk=fields['ProjectID'])
            fields['ProjectID'] = project
        except Project.DoesNotExist:
            raise ValueError(f"Project with id {fields['ProjectID']} not found")
            
    if 'AssignedTo' in fields:
        try:
            employee = Employee.objects.get(pk=fields['AssignedTo'])
            fields['AssignedTo'] = employee
        except Employee.DoesNotExist:
            raise ValueError(f"Employee with id {fields['AssignedTo']} not found")

    if 'StartDate' in fields and isinstance(fields['StartDate'], str):
        fields['StartDate'] = date.fromisoformat(fields['StartDate'])
    if 'DueDate' in fields and isinstance(fields['DueDate'], str):
        fields['DueDate'] = date.fromisoformat(fields['DueDate'])

    for k, v in fields.items():
        setattr(task, k, v)
    task.save()
    return _serialize(task)
