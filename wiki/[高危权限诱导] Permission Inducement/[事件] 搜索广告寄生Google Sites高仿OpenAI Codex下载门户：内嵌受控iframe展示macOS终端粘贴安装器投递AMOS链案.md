---
title: "[事件] 搜索广告寄生Google Sites高仿OpenAI Codex下载门户：内嵌受控iframe展示macOS终端粘贴安装器投递AMOS链案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-109B"
ui_self_check: "搜索“codex macos download”点击排在OpenAI官网上方的赞助商结果，落地页域名竟是正规的sites.google.com，页面内嵌高仿安装引导框诱骗复制命令打开Mac终端粘贴运行。"
---

# [事件] 搜索广告寄生Google Sites高仿OpenAI Codex下载门户：内嵌受控iframe展示macOS终端粘贴安装器投递AMOS链案

## 0. §四.4 界面诱骗一句话自检
> 搜索“codex macos download”点击排在OpenAI官网上方的赞助商结果，落地页域名竟是正规的sites.google.com，页面内嵌高仿安装引导框诱骗复制命令打开Mac终端粘贴运行。

## 1. 事件摘要与核心载体
Cato Networks CTRL 威胁研究团队拆解了一起将“权威搜索竞价排名 + 谷歌官方免代码建站服务（`Google Sites`）+ 知名 AI 开发工具品牌（`OpenAI Codex`）”三重信任叠加的 macOS 终端诱导行动。攻击者针对 `"codex macos download"` 等开发者高频检索词投放恶意赞助商广告压制正版结果，点击后跳转至托管在 `sites.google.com` 合法高信誉域名下的仿冒 OpenAI Codex 下载门户（展示 macOS 与 Linux 选项，但仅对 macOS 激活恶意投递）；页面通过内嵌攻击者受控的外部 `iframe` 渲染虚假安装步骤与一键复制的 `Terminal` 命令，诱使开发者绕过 Gatekeeper 手动粘贴执行，拉起与 `AMOS` 高度同源的多阶段窃密链。

## 2. 端侧交互行为链（4 阶段）
1. **L0 搜索广告置顶劫持AI开发工具词**：在搜索引擎购买 `codex macos download` 竞价广告位，排在真实 OpenAI 官方结果正上方。
2. **L1 寄生Google Sites合法域名消解网关拦截**：点击广告进入 `sites.google.com` 托管的高仿 Codex 下载中心，利用谷歌自有域名信誉穿透企业 URL 声誉过滤。
3. **L2 跨域iframe按macOS按需注入终端诱导框**：内嵌外部受控 `iframe` 针对 Mac 访客弹出“复制以下命令至终端完成 CLI/桌面安装”交互面板。
4. **L4 终端免隔离执行拉取AMOS多阶段窃密**：受害者在 `Terminal.app` 粘贴回车后直接拉取无隔离标记脚本，弹出密码索取框并窃取开发凭据、钥匙串与钱包。

## 3. 权威披露原话与界面诱骗信号
> 该案例展示了信任链的层层借用：顶层是搜索引擎官方广告位，中间层是合法的 Google Sites 托管壳，底层则通过跨域受控 iframe 向 macOS 开发者精准投喂绕过 Gatekeeper 的终端粘贴载荷。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：对 `sites.google.com` 等公共建站页面中嵌入外部低信誉域名 `iframe` 且内含 `navigator.clipboard.writeText` 终端命令复制组件的页面结构建模识别。
- **page-tagger（页面打标）**：识别仿冒 OpenAI `Codex`/`Claude Code` 下载页却不提供签名安装包、仅要求复制混淆 `curl`/`bash` 进终端的典型诱导页。
- **HSDR + 3B Agent**：在企业网络边界对未分类外部 `iframe` 源实施阻断，并在端侧拦截从浏览器剪贴板粘贴至 `Terminal` 的远端管道执行指令。

## 5. 权威一手信源
- [Cato CTRL Insights: Sponsored Search Ads to Google Sites Hosting Fake OpenAI Codex iframe ClickFix Delivering macOS AMOS - Cato Networks](https://www.catonetworks.com/blog/cato-ctrl-when-trust-becomes-payload-in-fake-codex-clickfix-campaign/)
