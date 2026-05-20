from flask import Flask

# 注册所有路由
def register_routes(app):
    @app.route("/")
    def index():
        return "欢迎来到个人博客系统！"