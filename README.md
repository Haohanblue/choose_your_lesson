# Choose Your Lesson FastAPI 服务

该项目使用 [uv](https://github.com/astral-sh/uv) 管理 Python 环境，并基于 FastAPI 搭建了一个提供模拟教学数据的服务端示例。

## 先决条件

- 已安装 `uv` 命令行工具
- Python 3.12 或 uv 自动管理的 Python 版本

## 初始化环境

```bash
uv sync
```

> 如果当前环境无法访问 PyPI，请在具备网络的环境中执行 `uv sync` 以安装依赖。

## 启动开发服务器

```bash
uv run serve
```

服务器默认会监听 `http://127.0.0.1:8000`，访问 `http://127.0.0.1:8000/docs` 可以查看自动生成的 OpenAPI 文档。

## 可用接口

- `GET /courses`：获取全校课程信息
- `GET /students/{student_id}/enrollments`：查询指定学生的选课信息
- `GET /students/{student_id}/curriculum`：查询指定学生的培养方案
- `GET /students/{student_id}/grades`：查询指定学生的成绩

所有接口均返回模拟数据，方便在前端或其他服务中进行联调和开发测试。
