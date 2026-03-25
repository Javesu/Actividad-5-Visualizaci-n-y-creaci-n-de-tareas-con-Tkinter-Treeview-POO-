from service.task_service import TaskService
from app_window import AppWindow

service = TaskService()
app = AppWindow(service)
app.mainloop()