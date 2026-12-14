##### \# Project3 个人博客

##### Python程序设计课程Django博客作业

##### 

##### \## 本地运行步骤

##### 1\. 克隆代码仓库

##### git clone https://github.com/IrisXu-Zaozao/project3.git

##### cd django-blog

##### 

##### 2\. 创建虚拟环境

##### python -m venv .venv

##### \# Windows激活虚拟环境

##### .venv\\Scripts\\activate

##### 

##### 3\. 安装项目依赖

##### pip install -r requirements.txt

##### 

##### 4\. 执行数据库迁移

##### python manage.py makemigrations blogs

##### python manage.py migrate

##### 

##### 5.（可选）创建后台超级管理员账号

##### python manage.py createsuperuser

##### 

##### 6\. 启动开发服务器

##### python manage.py runserver

##### 

##### 访问首页：http://127.0.0.1:8000

##### 管理后台地址：http://127.0.0.1:8000/admin

##### 

##### \## 项目功能说明

##### 1\. 访客无需登录，就可以访问首页，浏览全部博客文章。

##### 2\. 用户登录后可以新建博客文章，文章会自动把当前登录用户设置为作者。

##### 3\. 文章作者有权限编辑自己发布的文章。

##### 4\. 在视图中加入权限校验，禁止用户修改其他人写的博客，非作者编辑会被拒绝访问。

##### 

