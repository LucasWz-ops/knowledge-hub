# Lucas Knowledge Hub V1.0

公开资源门户；只允许存储已授权公开的资料。当前为三个虚构示例。

## 本地运行

Python 3.10+：

```sh
python -m pip install -r requirements.txt
python scripts/build_catalog.py
mkdocs serve
```

打开终端提示的本地链接。`mkdocs build --strict` 可生成 `site/`。

## GitHub 部署

1. Settings → Pages → Build and deployment → Source 选择 GitHub Actions。
2. 在 Actions 执行 Build and publish knowledge hub，确认 build/deploy 都成功。
3. 使用未登录浏览器验证首页、搜索、下载及独立资源链接；预期网址为 https://lucaswz-ops.github.io/knowledge-hub/。

## 后续归档

将明确获准公开的资源放入 `docs/assets/`（Markdown 原文件使用 `.md.txt` 后缀以避免被转换），在 `content/catalog.json` 新增唯一 ID、标题、分类、类型、版本、摘要、文件路径及 `release: public`，执行 `python scripts/build_catalog.py` 后提交。分类可在 `content/categories.json` 维护。已有 ID 不应修改，保持资源链接稳定；同一资源版本更新时维护版本字段，Git 历史记录变更。Office/PDF 可作为附件，但不自动全文索引，摘要应包含可搜索的关键词。

公开仓库及其提交历史可能被任何人读取。不要把私有/内部文件、密钥、未脱敏内容提交到本仓库，即使没加入目录也不安全。清单验证只防止误发布未登记的资产，不能代替发布前人工审核。指定人员共享与公司资料使用独立授权平台。

## 验证状态

本地已执行目录生成和资源白名单校验。实际 MkDocs 构建、在线搜索和部署尚待验证。
