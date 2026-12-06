---
title: "[事件] Sophos剖析AMOS冒充Notion、Trello、Arc与Slack投放搜索广告并将Filegrabber核心迁移至Python投放器规避静态查杀案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-112B"
ui_self_check: "搜索下载Notion、Trello、Arc浏览器、Slack或Todoist时点击置顶恶意广告进入仿冒官网下载未公证安装包，按页面提示右键打开后，外层Python投放器直接接管原本位于Mach-O内的Filegrabber与AppleScript索密逻辑。"
---

# [事件] Sophos剖析AMOS冒充Notion、Trello、Arc与Slack投放搜索广告并将Filegrabber核心迁移至Python投放器规避静态查杀案

## 0. §四.4 界面诱骗一句话自检
> 搜索下载Notion、Trello、Arc浏览器、Slack或Todoist时点击置顶恶意广告进入仿冒官网下载未公证安装包，按页面提示右键打开后，外层Python投放器直接接管原本位于Mach-O内的Filegrabber与AppleScript索密逻辑。

## 1. 事件摘要与核心载体
Sophos 威胁研究团队基于半年内 macOS 端侧遥测（信息窃取木马占全部 macOS 检出量逾 **`50%`**，且 `AMOS` 黑产订阅价在一年内暴涨 `3` 倍）深度拆解了 `AMOS` 针对办公效率软件人群的精准伪装与架构抗检测演化。攻击者批量注册高仿 `Notion`、`Trello`、`Arc` 浏览器、`Slack` 与 `Todoist` 的域名配合搜索引擎恶意广告（Malvertising）及 GitHub 仓库托管恶意载荷，诱导未在 Mac App Store 下载软件的办公用户按教程**“右键打开（Right-click -> Open）”**绕过未公证应用拦截；在代码抗检测层面，作者不仅高度混淆函数名与字符串，更将原本写在主 Mach-O 二进制内的关键敏感字符串与 **`Filegrabber()` 文件搜刮函数整体迁移至外层 Python 投放器（Python Dropper）中重写**，再由 Python 直接调用 AppleScript 窃取钥匙串、浏览器自动填充加密数据与加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. **L0 搜索广告精准仿冒五大办公协作软件**：劫持 `Notion`、`Trello`、`Arc`、`Slack`、`Todoist` 下载搜索词，将受害者导入像素级克隆官网或恶意 GitHub 仓库。
2. **L1 引导右键打开绕过未公证应用拦截**：针对未经过苹果加密验证与公证的第三方安装包，页面图文指导用户通过右键菜单手动放行。
3. **L2 Python投放器接管Filegrabber与AppleScript索密**：外层 Python 脚本替代主 Mach-O 承载核心敏感字符串与 `Filegrabber()` 搜刮逻辑，调用 AppleScript 弹出密码框。
4. **L4 同盘窃取浏览器加密库与密钥并流入Logs黑市**：一次性拿走浏览器本地加密自动填充库与对应解密密钥，打包流入地下 Logs 交易市场。

## 3. 权威披露原话与界面诱骗信号
> Sophos 遥测证实，信息窃取工具已占 macOS 恶意检出半壁江山，攻击者一方面紧盯 Notion、Slack、Arc 等办公刚需软件投放假官网广告，另一方面把 Filegrabber 等核心窃密函数外移至 Python 投放器彻底削弱主 Mach-O 静态特征。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在扫描 macOS 办公软件安装包时，除检测 Mach-O 静态特征外，必须同步审计捆绑的 Python 脚本中调用 `osascript` / `Filegrabber` 枚举桌面与浏览器路径的逻辑。
- **page-tagger（页面打标）**：识别搜索引擎推广结果中域名与 `notion.so`、`slack.com`、`trello.com` 官方主域不符且在下载页提示“右键打开”的仿冒软件站。
- **HSDR + 3B Agent**：推行浏览器主密码或硬件生物识别加密（阻止同盘明文提取解密键），并拦截 `Python` 解释器子进程派生 `osascript` 索密与外传压缩包。

## 5. 权威一手信源
- [Atomic macOS Stealer Leads Sensitive Data Theft: Spoofing Notion, Trello, Arc & Slack and Migrating Filegrabber to Python Droppers - Sophos](https://www.sophos.com/ja-jp/blog/atomic-macos-stealer-leads-sensitive-data-theft-on-macos)
