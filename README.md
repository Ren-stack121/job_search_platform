# Job Search Platform

一个基于 **FastAPI** 的简历项目，用于展示服务端能力。

## 功能

- 提供岗位信息 API（支持 GET / POST）
- 提供简单前端页面展示岗位信息
- 可扩展接入数据库和爬虫

## 启动方式

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

访问接口文档: http://127.0.0.1:8000/docs  
访问前端页面: frontend/sample_jobs.html
