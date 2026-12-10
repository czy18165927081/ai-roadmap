from todo.models import Task

task = Task(id=1, title="学习 Git 和 GitHub")
print(task)

if __name__ == "__main__":
    print("main 作为程序入口运行")
