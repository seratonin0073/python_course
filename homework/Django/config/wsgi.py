import os
import sys
from pathlib import Path

from django.core.wsgi import get_wsgi_application


project_dir = Path(__file__).resolve().parent.parent
existing = sys.modules.get("site")
if existing is not None:
	module_file = getattr(existing, "__file__", "") or ""
	if not module_file.startswith(str(project_dir)):
		sys.modules.pop("site", None)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_wsgi_application()
