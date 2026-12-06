---
title: "[事件] REF8801伪装Web3安全审计机构Apex Accelerator投递恶意npm包：在macOS弹出认证框经dscl核验写隐藏配置洗劫钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-109B"
ui_self_check: "Web3项目方或开发者按高仿安全审计公司“Apex Accelerator”指引运行npm依赖包时，Mac桌面突然弹出系统认证密码框索要登录口令，后台立即调用dscl核验并将有效密码写入~/.config/cloudsync/data。"
---

# [事件] REF8801伪装Web3安全审计机构Apex Accelerator投递恶意npm包：在macOS弹出认证框经dscl核验写隐藏配置洗劫钱包案

## 0. §四.4 界面诱骗一句话自检
> Web3项目方或开发者按高仿安全审计公司“Apex Accelerator”指引运行npm依赖包时，Mac桌面突然弹出系统认证密码框索要登录口令，后台立即调用dscl核验并将有效密码写入~/.config/cloudsync/data。

## 1. 事件摘要与核心载体
Elastic Security Labs（追踪簇 `REF8801`）揭露了一起融合逼真 Web3 智能合约审计机构品牌（`Apex Accelerator`）、攻击者自建 AI 基础设施与恶意 `npm` 软件包的跨平台供应链诱骗行动。攻击者向区块链开发者与项目团队推介专业代码审计或加速服务，诱导在本地开发机执行含恶意载荷的 `npm` 包；在 macOS 端，载荷采用块洗牌（block-shuffle）自恢复混淆技术并查询 `IOPlatformUUID` 唯一标识受害主机，随后弹出伪装系统认证对话框诱骗开发者输入开机密码，调用 `/usr/bin/dscl /Local/Default -authonly <username> <password>` 实时核验，验证成功后将明文口令存入 `~/.config/cloudsync/data`，用于解密登录钥匙串、突破浏览器加密保护并通过 Telegram 通道全量回传。

## 2. 端侧交互行为链（4 阶段）
1. **L0 高仿Web3安全审计机构商务社工**：以正规化的 `Apex Accelerator` 审计平台门户与 AI 辅助工具链形象接触加密行业开发者，诱导拉取执行指定 `npm` 包。
2. **L1 npm生命周期脚本免Gatekeeper落地**：在开发者终端运行 `npm install`/启动命令时静默拉起针对 macOS 硬件指纹（`IOPlatformUUID`）画像的窃密二进制。
3. **L2 原生认证弹窗与dscl本地核验**：弹出系统风格身份验证对话框，后台调用 `/usr/bin/dscl /Local/Default -authonly` 核实密码有效性，拒绝无效假密码。
4. **L4 落盘cloudsync隐藏文件并经Telegram外传**：将真实密码写入 `~/.config/cloudsync/data`，提取钥匙串、浏览器会话与多链钱包数据打包发往攻击者 Telegram 机器人。

## 3. 权威披露原话与界面诱骗信号
> Elastic 逆向显示，REF8801 以安全审计人的可信身份切入 Web3 研发流，借 npm 包跨过 macOS 文件隔离防线后，最终仍依赖弹出伪系统认证框配合 dscl /Local/Default -authonly 夺取开机密码以打穿钥匙串加密。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：审计 `npm` 包安装脚本及捆绑二进制中同时调用 `IOPlatformExpertDevice`、弹窗组件与 `/usr/bin/dscl /Local/Default -authonly` 的跨平台窃密特征。
- **page-tagger（页面打标）**：对运行 `node`/`npm` 构建任务期间突然弹出的非终端 `sudo` 原生桌面密码输入框标记为供应链投毒索密告警。
- **HSDR + 3B Agent**：监控 `node` 子进程树派生 `dscl -authonly` 并向 `~/.config/cloudsync/` 写入凭据缓存及外连 `api.telegram.org` 的行为链立即阻断。

## 5. 权威一手信源
- [Auditing the Auditor: REF8801 Unmasking Apex Accelerator Web3 Lures, Malicious npm Packages & macOS dscl Auth Dialogs - Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/apex-accelerator-malicious-npm-packages)
