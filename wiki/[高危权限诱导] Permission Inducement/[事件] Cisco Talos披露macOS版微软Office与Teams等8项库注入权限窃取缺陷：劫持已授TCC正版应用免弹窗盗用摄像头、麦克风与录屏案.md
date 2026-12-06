---
title: "[事件] Cisco Talos披露macOS版微软Office与Teams等8项库注入权限窃取缺陷：劫持已授TCC正版应用免弹窗盗用摄像头、麦克风与录屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-08"
hop: "Hop-113B"
ui_self_check: "受害者早已在日常办公中为Microsoft Teams、Word或Outlook等正版应用授予了摄像头、麦克风、录屏与文件夹TCC权限；攻击者诱装低权限恶意程序后，通过向允许加载未签名插件库的微软应用注入恶意dylib，免任何弹窗直接继承其全部高危TCC特权。"
---

# [事件] Cisco Talos披露macOS版微软Office与Teams等8项库注入权限窃取缺陷：劫持已授TCC正版应用免弹窗盗用摄像头、麦克风与录屏案

## 0. §四.4 界面诱骗一句话自检
> 受害者早已在日常办公中为Microsoft Teams、Word或Outlook等正版应用授予了摄像头、麦克风、录屏与文件夹TCC权限；攻击者诱装低权限恶意程序后，通过向允许加载未签名插件库的微软应用注入恶意dylib，免任何弹窗直接继承其全部高危TCC特权。

## 1. 事件摘要与核心载体
Cisco Talos 披露了针对 macOS 权限隔离模型（TCC）的一组系统性“权限寄生（Permission Stealing）”高危研究——在多款企业高频安装的 **Microsoft for macOS 应用（含 Teams、Outlook、Word、Excel、PowerPoint 等）中发现 `8` 项动态库注入漏洞**。由于部分微软办公客户端为兼容第三方插件而在签名授权（Entitlements）中保留了允许加载未签名外部动态库（如 `com.apple.security.cs.disable-library-validation`）的宽松配置，一旦恶意软件经普通钓鱼落地 Mac，即便自身毫无 TCC 权限，也无需冒险弹窗诱骗用户点击“允许”，而是直接将恶意库注入已被员工日常授予摄像头、麦克风、屏幕录制、文件夹与邮件权限的微软正版进程中，借壳静默录音、拍照录像、读取受保护目录甚至以受害者身份暗中发送邮件。

## 2. 端侧交互行为链（4 阶段）
1. **L0 职场Mac日常已为办公套件授齐高危TCC权限**：企业员工在正常开会与办公中早已批准微软 Teams/Office 拥有麦克风、摄像头、录屏与文件访问权。
2. **L1 社工诱装零TCC权限的低调初始载荷**：攻击者诱导运行无需索要任何敏感隐私弹窗的普通外观工具，降低受害者戒心。
3. **L2 利用宽松签名授权向正版微软应用注入恶意dylib**：利用未开启严格库验证的签名配置，将恶意动态库注入目标微软应用进程空间。
4. **L4 免系统弹窗继承全部TCC权限静默窃密**：在毫无新增 TCC 提示框的前提下，以合法微软应用身份静默拍照、录音、录屏与发送钓鱼邮件。

## 3. 权威披露原话与界面诱骗信号
> Cisco Talos 指出，当受用户高度信任并已获授摄像头、麦克风与录屏 TCC 权限的微软正版应用允许加载未签名库时，攻击者便可通过库注入免任何用户交互直接继承其全部隐私特权。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在 macOS 端侧盘点所有携带 `com.apple.security.cs.disable-library-validation` 或 `allow-dyld-environment-variables` 宽松授权且同时持有摄像头/麦克风/录屏/FDA 权限的高价值应用。
- **HSDR（高敏行为识别）**：利用 Endpoint Security 监控高权限办公应用进程加载位于 `/tmp`、用户下载目录或未签名来源的 `.dylib` 动态库以及环境变量 `DYLD_INSERT_LIBRARIES` 注入行为。
- **3B Agent**：及时更新已加固库验证的办公软件版本，并在检测到正版会议/办公应用在无可见会议窗口状态下异常调用摄像头、麦克风或发信 API 时立即告警。

## 5. 权威一手信源
- [How 8 Vulnerabilities in Microsoft Apps for macOS Pave the Way to Stealing TCC Permissions (Camera, Mic, Screen Recording) - Cisco Talos](https://blog.talosintelligence.com/how-multiple-vulnerabilities-in-microsoft-apps-for-macos-pave-the-way-to-stealing-permissions/)
