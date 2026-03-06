# Access Control Module

class Role:
    """User roles"""
    ADMIN = 'admin'
    COMMANDER = 'commander'
    ANALYST = 'analyst'
    USER = 'user'

class AccessControl:
    """Handle access control and authorization"""
    
    # Role-based permissions
    PERMISSIONS = {
        Role.ADMIN: ['read', 'write', 'delete', 'manage_users'],
        Role.COMMANDER: ['read', 'write', 'initiate_defense'],
        Role.ANALYST: ['read', 'write', 'analyze'],
        Role.USER: ['read']
    }
    
    @staticmethod
    def has_permission(user_role, action):
        """Check if user has permission for action"""
        if user_role not in AccessControl.PERMISSIONS:
            return False
        
        return action in AccessControl.PERMISSIONS[user_role]
    
    @staticmethod
    def get_user_permissions(user_role):
        """Get all permissions for a role"""
        return AccessControl.PERMISSIONS.get(user_role, [])
    
    @staticmethod
    def check_access(user_role, required_permission):
        """Check access and raise error if denied"""
        if not AccessControl.has_permission(user_role, required_permission):
            raise PermissionError(f"User with role {user_role} cannot perform {required_permission}")
        return True
    
    @staticmethod
    def add_role(role_name, permissions):
        """Add new role"""
        AccessControl.PERMISSIONS[role_name] = permissions
    
    @staticmethod
    def remove_role(role_name):
        """Remove a role"""
        if role_name in AccessControl.PERMISSIONS:
            del AccessControl.PERMISSIONS[role_name]

if __name__ == "__main__":
    ac = AccessControl()
    print(f"Admin permissions: {ac.get_user_permissions(Role.ADMIN)}")
