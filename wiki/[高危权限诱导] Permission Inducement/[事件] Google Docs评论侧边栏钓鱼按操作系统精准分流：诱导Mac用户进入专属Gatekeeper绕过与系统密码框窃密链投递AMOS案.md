---
title: "[事件] Google Docs评论侧边栏钓鱼按操作系统精准分流：诱导Mac用户进入专属Gatekeeper绕过与系统密码框窃密链投递AMOS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-09"
hop: "Hop-108B"
ui_self_check: "点击Google在线文档右侧评论侧边栏中的协作链接后，网页自动识别出当前设备为Mac并弹出专属安装/验证引导与开机密码输入框，输完密码即静默释放低可见度AMOS变种。"
---

# [事件] Google Docs评论侧边栏钓鱼按操作系统精准分流：诱导Mac用户进入专属Gatekeeper绕过与系统密码框窃密链投递AMOS案

## 0. §四.4 界面诱骗一句话自检
> 点击Google在线文档右侧评论侧边栏中的协作链接后，网页自动识别出当前设备为Mac并弹出专属安装/验证引导与开机密码输入框，输完密码即静默释放低可见度AMOS变种。

## 1. 事件摘要与核心载体
Huntress 披露一起利用真实 Google Docs 在线文档评论侧边栏（Sidebar）作为高信誉跳板的双平台精准分流恶意投递事件。攻击者在共享 Google 文档的侧边栏评论中植入外部协作诱饵链接，受害者点击后落地页根据浏览器 `User-Agent` 与平台指纹动态切换攻击路径：Windows 用户被导入一套载荷，而 macOS 用户则被精准导入专门定制的 Gatekeeper 绕过与开机密码骗取流程，诱导运行低可见度 `AMOS` 变种（其静默持久化架构与六阶段 `MacSync` 高度相似），一次性打包窃取浏览器凭据、Cookie、Apple 备忘录（Notes）、Telegram 会话、加密钱包与 macOS 登录钥匙串。

## 2. 端侧交互行为链（4 阶段）
1. **L0 Google Docs侧边栏高信誉引流**：利用真实 Google Docs 文档侧边栏评论通知发送看似正常的协作审阅链接，穿透企业邮件网关拦截。
2. **L1 端侧指纹识别与macOS路径分流**：中转页检测访客运行 macOS 后，动态渲染适配苹果系统的专属“文档插件/安全验证”Gatekeeper 绕过指引。
3. **L2 弹出Gatekeeper绕过密码提示框**：载荷启动后弹出高仿系统级密码输入提示框索要 Mac 登录口令，通过本地校验后解锁系统钥匙串。
4. **L4 六类高价值资产静默打包回传**：低噪驻留并窃取登录钥匙串、Apple Notes 备忘录、浏览器登录态、Telegram 数据与本地加密钱包。

## 3. 权威披露原话与界面诱骗信号
> 事件调查表明，攻击者利用受信任的 Google Docs 侧边栏建立初始信任，再按操作系统把 Mac 用户精准引向专属 Gatekeeper 绕过与密码弹窗链路，实现针对钥匙串、备忘录与钱包的低可见度收割。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：识别落地页前端脚本根据 `navigator.platform` / `User-Agent` 为 `MacIntel`/`MacARM` 分支动态拼装终端指令或 DMG 下载链的分流逻辑。
- **page-tagger（页面打标）**：对从云端协作文档评论区跳出后立即要求打开终端或输入 Mac 系统开机密码的页面触发跨上下文钓鱼告警。
- **HSDR + 3B Agent**：阻断未签名或刚落地的脚本/二进制同时批量读取 `NoteStore.sqlite`、`login.keychain-db` 与多款浏览器扩展目录。

## 5. 权威一手信源
- [Google Doc Sidebar Sends Mac and Windows Users Down Different Paths to Gatekeeper-Bypass Password Prompt & AMOS - Huntress](https://www.huntress.com/blog/google-doc-sidebar-malware-mac-windows)
