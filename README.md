# HITCRT Control · 线上代码库入口

哈尔滨工业大学竞技机器人队控制组在线下开展机器人研发、调试与比赛。本仓库维护 GitHub 组织主页，展示控制组与项目，并提供对外交流和招新入口。各项目的代码与技术资料位于相应仓库。

## 主页内容

- **控制组介绍**：团队背景、研发方向与赛场照片。
- **项目导航**：新成员培训、历年项目和赛季研发仓库。
- **招新渠道**：招新说明、报名入口与咨询方式。
- **对外交流**：技术交流与合作联系方式。

查看[主页内容](profile/README.md)。

## 文件导航

| 文件或目录 | 用途 |
| --- | --- |
| [profile/README.md](profile/README.md) | GitHub 组织主页 |
| [profile/assets/](profile/assets/) | 主页图片 |
| [scripts/check_docs.py](scripts/check_docs.py) | 本仓库的文档链接与图片引用检查 |
| [.github/workflows/docs-check.yml](.github/workflows/docs-check.yml) | 自动运行文档检查               |

## 页面维护

团队介绍、项目入口、招新与交流信息统一在 `profile/README.md` 更新。图片保存在 `profile/assets/`。

本地可运行 `python scripts/check_docs.py` 与 `git diff --check`，检查文本格式和仓库内引用。主页图片使用相对路径，可在本地 Markdown 预览中查看；更新到 GitHub 时需同时提交主页与新增图片。
