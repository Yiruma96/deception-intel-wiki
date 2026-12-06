---
title: "[事件] PureLand入侵知名元宇宙员工邮箱群发假链游PKG安装器触发钥匙串弹窗窃取钱包与Zoom加密库案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Web3与企业办公终端"
date: "2023-07"
hop: "Hop-94B"
ui_self_check: "受害者点击来自真实元宇宙项目员工邮箱的内测邀请链接访问thepureland.io下载运行PKG安装包后，应用程序目录落地伪装Installer.app并弹出访问Chrome安全存储钥匙串请求框，同步偷走Zoom与Slack会话库。"
---

# [事件] PureLand入侵知名元宇宙员工邮箱群发假链游PKG安装器触发钥匙串弹窗窃取钱包与Zoom加密库案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击来自真实元宇宙项目员工邮箱的内测邀请链接访问thepureland.io下载运行PKG安装包后，应用程序目录落地伪装Installer.app并弹出访问Chrome安全存储钥匙串请求框，同步偷走Zoom与Slack会话库。

## 1. 事件摘要与核心载体
Objective-See与SentinelOne披露借知名Web3沙盒游戏员工被黑邮箱及私信定向传播的新型macOS窃密木马PureLand：诱饵链接指向精美的元宇宙边玩边赚官网thepureland.io/metaverse/，诱导Mac用户下载运行.pkg安装器释放/Applications/Installer.app；运行后尝试读取Chrome登录密钥触发macOS“想要使用存储在Chrome Safe Storage中的机密信息”钥匙串确认框诱导用户点击允许，并大举搜刮多链钱包、Slack会话Cookie及Zoom本地加密数据库zoomus.enc.db。

## 2. 端侧交互行为链（4 阶段）
1. 入侵知名元宇宙游戏员工账号对外发送内测邮件与私信引流至高仿链游站thepureland.io → 2. 诱导macOS用户下载双击恶意PKG安装包向应用程序目录释放伪装游戏安装器Installer.app → 3. 访问浏览器主密钥触发系统钥匙串Chrome Safe Storage授权框诱导用户输入密码放行 → 4. 批量窃取浏览器Cookie、加密货币扩展钱包、Slack登录态及Zoom本地加密数据库zoomus.enc.db

## 3. 权威披露原话与界面诱骗信号
> Objective-See与SentinelOne报告指出，PureLand假链游以PKG包形式将伪Installer.app写入Applications目录，触发Chrome钥匙串访问提示诱导授权，并专门搜刮登录钥匙串、Slack会话及Zoom加密数据库。

## 4. 3B Agent 端侧防御与检测要点
通过端侧SG + HSDR监控PKG释放至`/Applications/Installer.app`的泛化同名二进制请求访问`Chrome Safe Storage`钥匙串条目并遍历读取Zoom/Slack企业应用数据目录。

## 5. 权威一手信源
- [The Mac Malware of 2023: PureLand P2E Game PKG Installer & Keychain Prompt - Objective-See](https://objective-see.org/blog/blog_0x77.html)
- [7 Kinds of Data Malware Steals from macOS Users: PureLand Targeting Zoom & Keychains - SentinelOne](https://www.sentinelone.com/blog/session-cookies-keychains-ssh-keys-and-more-7-kinds-of-data-malware-steals-from-macos-users/)
