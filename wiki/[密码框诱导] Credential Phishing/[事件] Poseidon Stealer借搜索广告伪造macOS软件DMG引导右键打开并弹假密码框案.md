---
title: "[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "北美 / 全球"
date: "2024-06"
hop: "Hop-69B"
ui_self_check: "受害者在Google搜索广告跳转的虚假macOS效率软件下载页获取DMG镜像后，按镜像窗口图文指引右键打开绕过安全拦截，并在循环弹出的伪造系统密码输入框中填入开机密码导致凭据被盗。"
---

# [事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google搜索广告跳转的虚假macOS效率软件下载页获取DMG镜像后，按镜像窗口图文指引右键打开绕过安全拦截，并在循环弹出的伪造系统密码输入框中填入开机密码导致凭据被盗。

## 1. 事件摘要与核心载体
攻击者投放仿冒热门macOS效率与AI创作工具的搜索广告导向高仿下载页，挂载DMG镜像后图文引导用户右键点击选择打开绕过Gatekeeper拦截，随后循环弹出高仿macOS系统密码框校验开机密码并窃取钥匙串与钱包。

## 2. 端侧交互行为链（4 阶段）
1. 点击伪装热门效率软件的搜索赞助广告进入高仿下载页 → 2. 挂载恶意DMG镜像并按窗口提示右键点击打开绕过系统拦截 → 3. 弹出循环校验的伪造macOS系统密码对话框诱导输入开机密码 → 4. 凭本机密码解锁窃取钥匙串、加密钱包与浏览器凭据外传

## 3. 权威披露原话与界面诱骗信号
> the script enters a loop where it repeatedly shows a fake dialog box to trick the user into entering their macOS password, thinking it's a legitimate system prompt

## 4. 3B Agent 端侧防御与检测要点
严禁按非官方DMG安装向导提示通过右键菜单绕过macOS安全拦截，对脚本生成的无上下文密码弹窗实施端侧来源核验告警。

## 5. 权威一手信源
- ['Poseidon' Mac stealer distributed via Google ads - Malwarebytes](https://www.malwarebytes.com/blog/news/2024/06/poseidon-mac-stealer-distributed-via-google-ads)
- [Poseidon Stealer Uses Sora AI Lure to Infect macOS | eSentire](https://www.esentire.com/blog/poseidon-stealer-uses-sora-ai-lure-to-infect-macos)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202611_FakeICollections_GitHubPagesSEO_DMG_09eec12e|macOS 2026-11 滥用 GitHub Pages 托管的仿冒桌面整理软件 iCollections_9.7.2.dmg（657 KB 伪版本号 DMG 钓鱼分发实样）]]（`2026-11-03` | `macOS` | `09eec12e7b01`）
- [[samples/[sample] macOS_AmosStealer_AppleApp_APM_dscl_Loop_DMG_62688cb3|macOS AmosStealer AppleApp.dmg（经典 Apple_partition_map + dscl 密码框循环与 C2 91[.]103[.]252[.]213 实样）]]（`62688cb34bc8`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_Poseidon_2024Jun_SwissGovAGOVAccess_DMG_474ee78c|[sample] macOS_Poseidon_2024Jun_SwissGovAGOVAccess_DMG_474ee78c（2024-06-28 PoseidonStealer定向瑞士联邦政务认证AGOV-Access.dmg：172KB地理围栏高仿欧洲官方电子身份客户端窃密）]]（`sha256:474ee78c6636` · 本地实样已落盘）
- [[samples/[sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3|[sample] macOS_PoseidonStealer_2024Aug_SetupDMG_d1ef64c3（2024-08-19 PoseidonStealer Setup.dmg实样：1.13MB磁盘映像借搜索广告诱导右键绕过拦截与密码框窃密）]]（`sha256:d1ef64c3be31` · 本地实样已落盘）
- [[samples/[sample] macOS_MB_FakeWSJ_WallStreetJournal_DMG_ab631968|[sample] macOS_MB_FakeWSJ_WallStreetJournal_DMG_ab631968（仿华尔街日报WSJ macOS磁盘映像实样：179KB Ad-Hoc签名DMG借财经新闻品牌诱骗金融高管挂载窃密）]]（`sha256:ab6319681e94` · 本地实样已落盘）
- [[[sample] Poseidon_mdworker_43e4dfdd]] — 2026-07-14 捕获的 Poseidon 通用双架构（Universal Fat，431 KB）Mach-O 窃密载荷，文件名伪装成 Apple Spotlight 系统索引进程 `mdworker_shared`，Ad-Hoc 临时签名并高度加密字符串，仅暴露 `_popen`/`_system` 符号用于运行期唤起假密码弹窗与外传。
- [[[sample] MacStealer_DLVPlayerBeacon_78b4478c]] — 仅 12.5 KB 的极薄无签名 macOS 加载器，冒充影音播放器升级心跳接口向 `api[.]dlvplayer[.]com/version5/hbnew?machine_id=` 上报主机指纹后按目标按需下发二阶段窃密与弹窗载荷。
