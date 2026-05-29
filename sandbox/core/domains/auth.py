from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import User, UserRole, UserPermission, AuditLog, SystemReport

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── Auth ───────────────────────────────────────────────────
# Models: User, UserRole, UserPermission, AuditLog, SystemReport

def get_user(user_id: int) -> dict:
    try:
        user = User.objects.get(pk=user_id)
        return _serialize(user)
    except User.DoesNotExist:
        raise ValueError(f"User with id {user_id} not found")

def list_users(role: str = None) -> list:
    qs = User.objects.all()
    if role is not None:
        qs = qs.filter(Role=role)
    return [_serialize(u) for u in qs]

def create_user(username: str, password_hash: str, email: str, role: str) -> dict:
    user = User.objects.create(
        Username=username,
        PasswordHash=password_hash,
        Email=email,
        Role=role
    )
    return _serialize(user)

def update_user(user_id: int, **fields) -> dict:
    ALLOWED = {'Username', 'PasswordHash', 'Email', 'Role'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    try:
        user = User.objects.get(pk=user_id)
    except User.DoesNotExist:
        raise ValueError(f"User with id {user_id} not found")

    for k, v in fields.items():
        setattr(user, k, v)
    user.save()
    return _serialize(user)

def list_user_roles() -> list:
    qs = UserRole.objects.all()
    return [_serialize(r) for r in qs]

def create_user_role(role_name: str) -> dict:
    role = UserRole.objects.create(RoleName=role_name)
    return _serialize(role)

def assign_permission(role_id: int, permission_name: str) -> dict:
    try:
        role = UserRole.objects.get(pk=role_id)
    except UserRole.DoesNotExist:
        raise ValueError(f"UserRole with id {role_id} not found")

    permission = UserPermission.objects.create(
        RoleID=role,
        PermissionName=permission_name
    )
    return _serialize(permission)

def list_permissions(role_id: int) -> list:
    try:
        role = UserRole.objects.get(pk=role_id)
    except UserRole.DoesNotExist:
        raise ValueError(f"UserRole with id {role_id} not found")

    qs = UserPermission.objects.filter(RoleID=role)
    return [_serialize(p) for p in qs]

def revoke_permission(permission_id: int) -> dict:
    try:
        permission = UserPermission.objects.get(pk=permission_id)
        permission_data = _serialize(permission)
        permission.delete()
        permission_data['deleted'] = True
        return permission_data
    except UserPermission.DoesNotExist:
        raise ValueError(f"UserPermission with id {permission_id} not found")

def create_audit_log(user_id: int, action: str) -> dict:
    try:
        user = User.objects.get(pk=user_id)
    except User.DoesNotExist:
        raise ValueError(f"User with id {user_id} not found")

    log = AuditLog.objects.create(
        UserID=user,
        Action=action
    )
    return _serialize(log)

def get_audit_logs(user_id: int = None, action: str = None) -> list:
    qs = AuditLog.objects.all()
    if user_id is not None:
        try:
            user = User.objects.get(pk=user_id)
            qs = qs.filter(UserID=user)
        except User.DoesNotExist:
            raise ValueError(f"User with id {user_id} not found")
    if action is not None:
        qs = qs.filter(Action=action)
    return [_serialize(log) for log in qs]

def create_system_report(report_name: str) -> dict:
    report = SystemReport.objects.create(ReportName=report_name)
    return _serialize(report)
