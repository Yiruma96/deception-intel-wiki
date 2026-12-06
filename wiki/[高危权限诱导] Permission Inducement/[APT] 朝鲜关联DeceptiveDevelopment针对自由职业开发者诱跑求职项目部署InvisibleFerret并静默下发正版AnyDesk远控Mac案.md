---
title: "[APT] 朝鲜关联DeceptiveDevelopment针对自由职业开发者诱跑求职项目部署InvisibleFerret并静默下发正版AnyDesk远控Mac案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球自由职业软件与Web3开发者工作站"
date: "2025-02"
hop: "Hop-107B"
ui_self_check: "自由职业Mac开发者在求职或外包平台收到高薪项目测试邀请，克隆运行面试代码包不仅在无感知下被BeaverTail偷走浏览器密码库，二阶段Python后门InvisibleFerret更在后台自动下载拉起合法远程控制软件AnyDesk，诱导或借既有权限开放持久化图形桌面接管。"
---

# [APT] 朝鲜关联DeceptiveDevelopment针对自由职业开发者诱跑求职项目部署InvisibleFerret并静默下发正版AnyDesk远控Mac案

## 0. §四.4 界面诱骗一句话自检
> 自由职业Mac开发者在求职或外包平台收到高薪项目测试邀请，克隆运行面试代码包不仅在无感知下被BeaverTail偷走浏览器密码库，二阶段Python后门InvisibleFerret更在后台自动下载拉起合法远程控制软件AnyDesk，诱导或借既有权限开放持久化图形桌面接管。

## 1. 事件摘要与核心载体
ESET研究团队深度揭露与朝鲜关联的跨平台定向攻击集群`DeceptiveDevelopment`专门瞄准全球自由职业软件与区块链开发者（Freelance Developers）的双阶段供应链与合法远控（RMM）寄生链：攻击者在自由职业接单与职场社交平台伪装项目雇主，以面试技术考核或调试现有项目代码为诱饵诱导Mac、Linux与Windows开发者下载并在本地开发环境中执行携带后门的工程源码；首阶段`BeaverTail`迅速提取浏览器登录数据库与加密钱包扩展并拉取二阶段模块化Python间谍软件**`InvisibleFerret`**；除常规键盘记录与文件窃取外，`InvisibleFerret`专门内置自动下载并部署**合法远程桌面管理软件`AnyDesk`**的后渗透模块——借正版签名远控工具躲避杀软查杀，并在诱导授予macOS屏幕录制（Screen Recording）与辅助功能（Accessibility）TCC权限后实现长期交互式桌面控制。

## 2. 端侧交互行为链（4 阶段）
1. 在自由职业与招聘平台伪装雇主发布高薪开发任务，诱导Mac开发者克隆并在本地终端/IDE运行含毒面试测试工程 → 2. 首阶段`BeaverTail`静默导出全量主流浏览器登录凭据库与Web3钱包插件目录，同时拉取独立Python环境与二阶段`InvisibleFerret` → 3. `InvisibleFerret`挂载跨平台监控与反向Shell，并从网络自动下载部署持有真实官方数字签名的正版远控工具`AnyDesk` → 4. 借正版`AnyDesk`白进程身份规避恶意代码扫描，结合屏幕录制与辅助功能TCC权限持久掌控开发者桌面会话

## 3. 权威披露原话与界面诱骗信号
> ESET Research披露，针对自由职业开发者的DeceptiveDevelopment行动通过求职测试诱饵投递BeaverTail窃取浏览器密码库，随后部署模块化Python恶意软件InvisibleFerret，并自动下载合法远程管理软件AnyDesk实施后续持久化远程控制。

## 4. 3B Agent 端侧防御与检测要点
在研发工作站HSDR层建立“异常父进程静默拉取商业RMM白工具”拦截规则：凡由`python`/`node`脚本子进程在非用户主动浏览器下载路径下静默拉取安装`AnyDesk`、`ScreenConnect`等远程协助软件并尝试修改其配置文件或索取TCC录屏/辅助功能权限者，立即挂起进程树告警。

## 5. 权威一手信源
- [DeceptiveDevelopment Targets Freelance Developers on macOS/Windows/Linux with BeaverTail, InvisibleFerret & Legitimate AnyDesk - ESET Research](https://www.welivesecurity.com/en/eset-research/deceptivedevelopment-targets-freelance-developers/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_AnyDesk_202602_BrazilianSigned_Weaponized_PSLauncher_MSI_a34d832b|Windows 2026-02 巴西葡语签名 AnyDesk 武器化 MSI（内置 PowerShellScriptLauncher.dll 提权执行脚本实样）]]（`a34d832b1049`，`Windows`，永久落盘验证）
