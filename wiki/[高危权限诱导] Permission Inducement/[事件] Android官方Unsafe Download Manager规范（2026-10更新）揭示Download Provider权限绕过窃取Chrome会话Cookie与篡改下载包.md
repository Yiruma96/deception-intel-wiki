---
title: "[事件] Android官方Unsafe Download Manager规范（2026-10更新）揭示Download Provider权限绕过窃取Chrome会话Cookie与篡改下载包"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-137A"
ui_self_check: "Android官方规范披露DownloadManager历史三连缺陷：零权限或仅持INTERNET权限的恶意应用可遍历Download Provider、实时篡改他应用下载文件，甚至窃取Chrome/浏览器下载请求头中的会话Cookie与认证凭据。"
---

# [事件] Android官方Unsafe Download Manager规范（2026-10更新）揭示Download Provider权限绕过窃取Chrome会话Cookie与篡改下载包

## 0. §四.4 界面诱骗一句话自检
> Android官方规范披露DownloadManager历史三连缺陷：零权限或仅持INTERNET权限的恶意应用可遍历Download Provider、实时篡改他应用下载文件，甚至窃取Chrome/浏览器下载请求头中的会话Cookie与认证凭据。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Unsafe Download Manager》（2026年10月更新，归属OWASP MASVS-NETWORK）深度复盘Android系统DownloadManager服务引发的三类高危权限边界失效：其一为Download Provider权限绕过，允许零权限恶意应用读取全量下载条目并对下载文件拥有读写权，进而在后台实时监控并替换合法应用的下载更新包；其二为SQL注入泄漏全量下载路径与URL；其三为请求头信息泄露，允许仅持有基础INTERNET权限的恶意应用读取Chrome等浏览器发起下载时留存的会话Cookie与Authorization认证头，实现跨平台账号接管。

## 2. 端侧交互行为链（4 阶段）
1. 低权限伪装工具仅申请基础INTERNET权限落地Android终端，避免触发任何高危权限弹窗 → 2. 后台持续探测DownloadManager/Download Provider暴露面并监听目标浏览器或应用更新下载 → 3. 窃取下载请求头表中遗留的Chrome/浏览器会话Cookie与认证令牌，或在线篡改刚下载的合法APK更新包 → 4. 借盗取会话免密登录受害者账号，或诱使用户安装遭调包的恶意更新

## 3. 权威披露核心信号与界面诱骗机制
> Android官方Unsafe Download Manager规范警示Download Provider曾允许仅持INTERNET权限的应用窃取Chrome下载请求头中的会话Cookie并在传输后篡改下载文件。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应检查金融与高敏App是否弃用DownloadManager下载敏感文件或热更新包，HSDR需对非浏览器进程读取系统Download Provider请求头与篡改Downloads目录APK的行为触发阻断。

## 5. 权威一手信源
- [Unsafe Download Manager | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-download-manager)
