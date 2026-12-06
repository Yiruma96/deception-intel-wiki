---
title: "[事件] Cthulhu Stealer冒充CleanMyMac等热门软件磁盘映像引导右键打开并连弹双密码框窃取钥匙串案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-08"
hop: "Hop-86A"
ui_self_check: "受害者挂载伪装CleanMyMac或Adobe工具的无签名磁盘映像并按提示右键打开绕过Gatekeeper后，桌面连续弹出osascript驱动的系统密码框与MetaMask密码框。"
---

# [事件] Cthulhu Stealer冒充CleanMyMac等热门软件磁盘映像引导右键打开并连弹双密码框窃取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 受害者挂载伪装CleanMyMac或Adobe工具的无签名磁盘映像并按提示右键打开绕过Gatekeeper后，桌面连续弹出osascript驱动的系统密码框与MetaMask密码框。

## 1. 事件摘要与核心载体
Cado Security披露Go语言编写的macOS窃密即服务木马Cthulhu Stealer伪装成CleanMyMac、Grand Theft Auto与Adobe GenP磁盘映像，诱导用户右键点击“打开”绕过Gatekeeper无签名拦截后，调用原生osascript先后弹出伪造系统管理员密码框与MetaMask钱包密码框，利用获取的明文开机密码导出Keychain钥匙串与多款加密钱包资产。

## 2. 端侧交互行为链（4 阶段）
1. 下载并挂载伪装CleanMyMac或Adobe激活工具的无签名苹果磁盘映像 → 2. 按挂载窗口提示使用右键菜单点击打开绕过Gatekeeper未公证安全拦截 → 3. 调用osascript在前台先弹出伪造系统设置密码框骗取本机登录密码再弹MetaMask密码框 → 4. 利用明文系统密码解锁导出Keychain钥匙串、浏览器Cookie与桌面加密货币钱包压缩外传

## 3. 权威披露原话与界面诱骗信号
> Once the user mounts the dmg, the user is prompted to open the software. After opening the file, osascript, the macOS command-line tool for running AppleScript and JavaScript is used to prompt the user for their password, and a second prompt requests the user's MetaMask password.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控未公证磁盘映像应用首次运行即派生osascript连续弹出系统图标密码框与钱包密码框并读取Keychain数据库的行为。

## 5. 权威一手信源
- [From the Depths: Analyzing the Cthulhu Stealer Malware for macOS](https://www.darktrace.com/blog/from-the-depths-analyzing-the-cthulhu-stealer-malware-for-macos)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_CthulhuStealer_FakeCleanMyMac_21MBDMG_96f80fef|[sample] macOS_CthulhuStealer_FakeCleanMyMac_21MBDMG_96f80fef（Cthulhu Stealer仿CleanMyMac 21.7MB DMG实样：伪造清理软件磁盘映像诱导右键绕过Gatekeeper并触发双密码框窃密）]]（`sha256:96f80fef3323` · 本地实样已落盘）
