---
title: "[事件] OSX.Siggen克隆WhatsApp桌面版下载站投递Platypus封装应用捆绑包冒用Dropbox标识驻留案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-04"
hop: "Hop-88A"
ui_self_check: "受害者在仿冒WhatsApp电脑版下载网页获取并双击打开WhatsAppService应用包，程序冒用Dropbox捆绑包标识符静默运行脚本植入远控后门。"
---

# [事件] OSX.Siggen克隆WhatsApp桌面版下载站投递Platypus封装应用捆绑包冒用Dropbox标识驻留案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒WhatsApp电脑版下载网页获取并双击打开WhatsAppService应用包，程序冒用Dropbox捆绑包标识符静默运行脚本植入远控后门。

## 1. 事件摘要与核心载体
SentinelOne披露OSX.Siggen钓鱼投毒活动：攻击者注册高仿域名搭建宣称提供手机与Mac电脑版WhatsApp客户端的欺诈网站，诱导macOS访客下载并手动打开由Platypus工具将Shell脚本封装而成的WhatsAppService应用捆绑包，其Info.plist蓄意伪造inc.dropbox.com合法云盘Bundle ID混淆端侧排查并在后台拉取持久化远控载荷。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒WhatsApp官方跨平台下载门户诱导Mac用户点击下载桌面客户端安装包 → 2. 下发由Platypus封装且Info.plist伪造inc.dropbox.com标识的WhatsAppService应用 → 3. 诱导用户在访达中手动打开该伪装即时通讯应用触发内部隐藏脚本执行 → 4. 后台连接远控基础设施拉取驻留模块采集主机信息并执行远程下发指令

## 3. 权威披露原话与界面诱骗信号
> Utilising Platypus, OSX.Siggen is a download from a malicious domain pretending to offer WhatsApp for computers, delivering WhatsAppService.app carrying the spoofed bundle identifier inc.dropbox.com.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger拦截高仿即时通讯软件下载门户，并通过SG检测Platypus封装器应用声明知名厂商Bundle ID（如dropbox）却无对应数字签名的伪装特征。

## 5. 权威一手信源
- [10 macOS Malware Outbreaks: OSX.Siggen Fake WhatsApp Trojan](https://www.sentinelone.com/blog/macos-malware-2019-first-six-months/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940]] — 真实 Objective-See `Siggen.zip` 实测套件（`WhatsAppService.app/Contents/MacOS/DropBox` `6f551940380e` + 守护脚本 `c.sh`），外壳冒充 WhatsApp 桌面版、内部 `Info.plist` 却伪造 `inc.dropbox.com` 且置 `LSUIElement=True`，集提权、清除隔离与 `launchctl` 远程开关控制于一体。
