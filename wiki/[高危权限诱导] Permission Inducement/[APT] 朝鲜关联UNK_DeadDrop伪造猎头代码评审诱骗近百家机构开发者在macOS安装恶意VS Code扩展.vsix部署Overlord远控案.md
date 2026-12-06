---
title: "[APT] 朝鲜关联UNK_DeadDrop伪造猎头代码评审诱骗近百家机构开发者在macOS安装恶意VS Code扩展.vsix部署Overlord远控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-108B"
ui_self_check: "招聘官发来技术面试GitHub代码库链接，要求在VS Code中打开项目并按提示安装配套代码检查扩展（.vsix）或允许工作区自动任务，点击信任后后台静默拉起macOS远控Overlord。"
---

# [APT] 朝鲜关联UNK_DeadDrop伪造猎头代码评审诱骗近百家机构开发者在macOS安装恶意VS Code扩展.vsix部署Overlord远控案

## 0. §四.4 界面诱骗一句话自检
> 招聘官发来技术面试GitHub代码库链接，要求在VS Code中打开项目并按提示安装配套代码检查扩展（.vsix）或允许工作区自动任务，点击信任后后台静默拉起macOS远控Overlord。

## 1. 事件摘要与核心载体
Proofpoint 威胁研究团队披露 2026 年 4–5 月间针对金融、加密货币、科技与教育等近 `100` 家机构开发者的定向钓鱼行动 `UNK_DeadDrop`（评估与朝鲜威胁行为体高度关联）。攻击者以高薪开发者岗位招聘或架构代码评审（Code Review）为诱饵发送包含攻击者受控 GitHub 仓库链接的邮件与私信，利用开发者对集成开发环境（IDE）的习惯性信任，诱导其在 macOS/Windows/Linux 上克隆仓库并在 Visual Studio Code 中允许工作区任务或安装恶意 `.vsix` 扩展包，仅需极少界面点击即绕过传统独立安装包 Gatekeeper 警惕，静默部署跨平台开源 Go 远控框架 `Overlord` 窃取 API 令牌、SSH 密钥与加密钱包资产。

## 2. 端侧交互行为链（4 阶段）
1. **L0 猎头招聘与代码评审精准触达**：通过邮件、LinkedIn 或即时通讯向目标机构工程师发送定制化面试考核或代码审查 GitHub 仓库。
2. **L1 IDE工作区信任与.vsix扩展诱导**：诱导受害者在 macOS 的 `VS Code` 中点击“信任作者并打开工作区（Trust Folder）”或按 `README` 指引安装随附的恶意 `.vsix` 插件包。
3. **L2 继承IDE已授TCC权限静默执行**：恶意扩展或自动化任务在已获开发者赋予终端/目录访问权的 `VS Code` 进程树下直接执行恶意脚本，避开独立 `.dmg` 的 Gatekeeper 弹窗。
4. **L4 部署Overlord远控洗劫开发与链上凭据**：拉取运行跨平台 Go 框架 `Overlord`，建立持久远控通道并窃取云凭证、API 密钥及本地热钱包。

## 3. 权威披露原话与界面诱骗信号
> Proofpoint 指出，UNK_DeadDrop 将诱导界面从传统的下载双击安装器转移至开发者日常高频交互的 VS Code 扩展（.vsix）与工作区自动化流中，实现极低交互阻力的 macOS 跨平台远控植入。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：扫描外部克隆仓库中的 `.vscode/tasks.json`（含 `runOn: folderOpen`）及非官方市场侧载 `.vsix` 扩展包内的 `postinstall`/激活钩子远端拉取逻辑。
- **page-tagger（页面打标）**：对陌生招聘/外包仓库 `README` 要求手动侧载本地 `.vsix` 扩展或关闭工作区受限模式的话术弹出高危供应链诱导预警。
- **HSDR + 3B Agent**：监控 `Code Helper` 子进程异常下载外部 Go 二进制或发起面向非研发域名的加密 C2 长连接，继承隔离其对钥匙串与钱包目录的读取。

## 5. 权威一手信源
- [Don't Fear the Repo: UNK_DeadDrop Phishing Campaign Abusing VS Code .vsix Extensions to Deploy Overlord on macOS - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/dont-fear-repo-unkdeaddrop-phishing-campaign-targets-developers-steal)
