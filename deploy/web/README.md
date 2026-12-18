# Web 应用部署与验证

## 本机独立体验

安装 Git 和带 Compose v2 的 Docker。首次构建需能访问 Docker Hub、npm、PyPI、Debian 软件源和 SQLite 下载站点。请在新目录中执行以下命令。

```sh
git clone --single-branch --branch codex/energy-web-handoff-20261015 https://github.com/Viyao691/XJTU-energy-learning-platform.git
cd XJTU-energy-learning-platform
docker compose -f compose.web.local.yml --env-file .env.web.local.example up -d --build
docker compose -f compose.web.local.yml ps
```

打开 [论文库问答](http://127.0.0.1:3188/knowledge)。默认使用独立数据卷、单用户模式和 Mock，免账号与密钥。只绑定本机，禁止将此配置对公网开放。首次启动自动运行 Alembic 迁移。若端口已占用，将模板复制为 `.env.web.local`，修改 REVIEW_PORT，再将命令中的环境文件名改成该文件名。

1. 在论文库导入有使用权、含文字层的 PDF。打开问答页建立索引。
2. 查询文中的材料编号，检查候选摘录及原页入口。Mock 只验证流程，无索引时页面应提示先更新索引。
3. 通过 `docker compose -f compose.web.local.yml logs --tail 50 backend` 排查迁移或启动问题。用 `docker compose -f compose.web.local.yml down` 停止服务并保留数据卷。

## 论文库问答与模型能力

普通请求仍返回 JSON。前端通过 POST 请求的 Accept 头选择 text/event-stream，接收检索、生成、引用检查和结果事件。停止接收可中止前端读取，已发出的服务商请求仍可能计费。旧模型可关闭流式回答。

启用科研助手时，兼容 Chat Completions 的 openai_compatible、deepseek、zhipu 配置需要同时支持 tools 和流式响应。每次问答最多两次模型工具决策和一次生成，另有向量请求。仅开放 inspect_table 和 compare_values。工具只读本轮证据，支持完整英文表头、储热材料代码及固定列顺序，覆盖潜热、熔点、密度、比热容、导热系数、热容比与充热效率。缺少表头、跨来源或重复匹配时应回到原表确认。摘要和笔记不能作为参数表。模型标注的证据编号仅表示其引用意图。

默认全库和单篇问答以向量相似度为基础，结合字母数字词和表头排序。对非 Mock 检索使用 0.15 的初始相似度下限，按明确的相变材料代码筛选。阈值不代表正确概率，更换向量模型后应重新检查误拒与漏拒。

## 公网多用户部署

使用 `compose.web.yml`。本机体验的单用户数据与正式账号相互独立。将 `.env.web.example` 复制为 `.env.web`，限制为部署用户可读。依赖见 backend/requirements.web.txt、frontend/package.json 和 frontend/package-lock.json。

- 设置 WEB_ORIGIN 为自己的 HTTPS 域名，ENERGY_EDGE_NETWORK 为现有反向代理的 Docker 网络。前端服务别名为 energy-web，内部端口 3000。代理须转发 Host 与协议头，关闭 SSE 路由缓冲，配置足够的读取超时。
- 设置 AUTH_ADMIN_EMAIL、随机 AUTH_CODE_SECRET 和 AUTH_SMTP_*。仅在可信代理覆盖转发头时启用 AUTH_TRUST_PROXY。使用邮箱验证码注册独立测试用户，再设置密码。不要在仓库中记录账号、密钥或用户数据。
- 按环境模板配置后端模型、向量模型及服务商费用预算。预留上限为零时远端调用关闭。生产镜像应使用独立版本标签，发布前备份数据库和上传文件。在构建主机完成构建并将相同标签的镜像传至服务器。
- 部署后检查容器健康、网页登录、个人数据隔离、索引、回答和原页回查。在一个用户下上传的论文不得出现在另一账号中。

```sh
docker compose -f compose.web.yml --env-file .env.web config --quiet
docker compose -f compose.web.yml --env-file .env.web build
docker compose -f compose.web.yml --env-file .env.web run --rm --no-deps backend python -m alembic upgrade head
docker compose -f compose.web.yml --env-file .env.web up -d --no-build
docker compose -f compose.web.yml --env-file .env.web ps
```

