import os
import sys
import importlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

Admin = importlib.import_module("admin_module").Admin

admin_user = Admin("eric", "matthes", 30, "alaska")
admin_user.describe_user()
admin_user.privileges.show_privileges()