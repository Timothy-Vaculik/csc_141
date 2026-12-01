import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from admin_module import Admin  # type: ignore[import-not-found]

admin_user = Admin("eric", "matthes", 30, "alaska")
admin_user.describe_user()
admin_user.privileges.show_privileges()