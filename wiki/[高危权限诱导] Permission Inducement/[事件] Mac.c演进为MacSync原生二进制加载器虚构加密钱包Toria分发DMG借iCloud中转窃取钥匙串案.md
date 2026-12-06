---
title: "[事件] Mac.c演进为MacSync原生二进制加载器虚构加密钱包Toria分发DMG借iCloud中转窃取钥匙串案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与日加Web3群体"
date: "2026-09"
hop: "Hop-95B"
ui_self_check: "加密货币爱好者在X或Telegram看到新兴多链钱包Toria推广链接前往官网下载macOS版DMG映像运行后，原生Swift/Objective-C加载器通过iCloud拉取二阶段载荷并弹出系统密码框窃走iCloud钥匙串与钱包私钥。"
---

# [事件] Mac.c演进为MacSync原生二进制加载器虚构加密钱包Toria分发DMG借iCloud中转窃取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 加密货币爱好者在X或Telegram看到新兴多链钱包Toria推广链接前往官网下载macOS版DMG映像运行后，原生Swift/Objective-C加载器通过iCloud拉取二阶段载荷并弹出系统密码框窃走iCloud钥匙串与钱包私钥。

## 1. 事件摘要与核心载体
Moonlock Labs与卡巴斯基Securelist联合追踪由暗网廉价AppleScript窃密器Mac.c蜕变而来的新一代主力家族MacSync（2026年9月捕获全新二进制感染链）：攻击者不仅在X与Telegram大肆宣传凭空捏造的加密货币钱包品牌“Toria”及专属下载官网下发恶意DMG磁盘映像，更将原本纯脚本的一阶段投放器全面重写为Objective-C与Swift编译原生二进制，并巧妙借用苹果官方iCloud云存储下发二阶段模块绕过网络风控，在端侧诱导捕获密码打包iCloud Keychain、浏览器凭据与钱包文件后通过dd分块清除痕迹。

## 2. 端侧交互行为链（4 阶段）
1. 虚构名为Toria的全新加密货币钱包品牌搭建精美官网并在X与Telegram社群定向投放引流 → 2. 诱导macOS投资者下载挂载恶意DMG映像并按窗口提示放行运行Swift/Objective-C原生加载器 → 3. 加载器利用受信任的Apple iCloud域名通道拉取二阶段窃密与持久后门模块躲避流量拦截 → 4. 触发本机凭据捕获框解锁导出iCloud钥匙串、浏览器密码与多链钱包数据并通过HTTP PUT分块外传自清痕

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基与Moonlock研究指出，由Mac.c演进的MacSync在2026年9月新战役中虚构加密钱包Toria分发恶意DMG，改用Objective-C与Swift原生投放器结合iCloud中转二阶段载荷，快速洗劫iCloud钥匙串与钱包资产。

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对社媒新近推广的无历史信誉加密钱包DMG开展Ad-hoc/新注册开发者签名审查，并由HSDR阻断未知原生进程从iCloud共享链拉取可执行Mach-O并发访问Keychain。

## 5. 权威一手信源
- [A New Version of the MacSync (ex-Mac.c) macOS Stealer Masquerades as Toria Crypto Wallet via DMG & iCloud - Securelist](https://securelist.com/macsync-new-version/121383/)
- [Moonlock Lab Investigation: Mac.c Stealer Targeting iCloud Keychain and Crypto Wallets](https://moonlock.com/new-mac-stealer-spreading)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MacSync_Launcher_DMG_WhaleComplexSite_202607_12f1e8ea|macOS MacSync Launcher.dmg（2026-07 极简 115KB GPT 镜像与 whale-complex-site 投递实样）]]（`12f1e8ea44fa`，`macOS`，永久落盘验证）
