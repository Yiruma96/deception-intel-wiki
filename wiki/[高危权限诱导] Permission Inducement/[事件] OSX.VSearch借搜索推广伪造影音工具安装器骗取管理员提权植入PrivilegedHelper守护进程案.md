---
title: "[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-04"
hop: "Hop-86B"
ui_self_check: "受害者点击搜索推广下载影音或文档工具安装包并在向导输入管理员密码后，系统目录被写入Jack等特权助手守护进程且网页文字被批量篡改为广告超链接。"
---

# [事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击搜索推广下载影音或文档工具安装包并在向导输入管理员密码后，系统目录被写入Jack等特权助手守护进程且网页文字被批量篡改为广告超链接。

## 1. 事件摘要与核心载体
OSX.VSearch（又名OperatorMac）通过恶意搜索广告与捆绑软件伪装成常用影音播放器与系统升级包，诱导用户在安装向导中输入管理员密码授予root权限，随即向/Library/LaunchDaemons与/Library/PrivilegedHelperTools植入com.vsearch.daemon及Jack特权驻留服务，全局锁定Search Protect浏览器配置并将正常网页词汇批量替换为弹窗广告链接。

## 2. 端侧交互行为链（4 阶段）
1. 搜索引擎推广与弹窗诱导用户下载伪装成热门播放器或实用工具的安装向导包 → 2. 安装过程弹出管理员身份验证框诱导用户输入系统密码批准特权组件写入 → 3. 向/Library/LaunchDaemons与PrivilegedHelperTools植入VSearch守护进程与框架 → 4. 启动Search Protect锁定浏览器设置并在Safari与Chrome渲染页面时注入超链接与弹窗广告

## 3. 权威披露原话与界面诱骗信号
> OSX/VSearch installs persistence files under /Library/LaunchAgents, /Library/LaunchDaemons/com.vsearch.daemon.plist, and /Library/PrivilegedHelperTools/Jack, turning words into hyperlinks and locking browser search settings.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR审计安装向导写入/Library/PrivilegedHelperTools与系统级LaunchDaemons的签名信誉，拦截本地代理或浏览器框架层面的商业广告注入。

## 5. 权威一手信源
- [Remove VSearch or OSX/VSearch Search Protect Lockdown Threat on Mac](https://support.norton.com/sp/en/us/home/current/solutions/v103225891)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_FakeFileOpener_SignedTechyutils_ae00bcac|[sample] macOS_FakeFileOpener_SignedTechyutils_ae00bcac（FakeFileOpener有效签名Techyutils Software：劫持系统未知文件关联诱导付费与下载推广包）]]（`sha256:ae00bcacc594` · 本地实样已落盘）
- [[samples/[sample] macOS_WSClient_AdhocStarhomeBackdoor_0a89ec0e|[sample] macOS_WSClient_AdhocStarhomeBackdoor_0a89ec0e（WSClient 892KB Universal Fat临时签名后门：自更新JSON热拉载荷与LaunchAgents驻留）]]（`sha256:0a89ec0e4fc1` · 本地实样已落盘）
- [[samples/[sample] macOS_JSCoreRunner_RossetaTyposquat_63098c56|[sample] macOS_JSCoreRunner_RossetaTyposquat_63098c56（JSCoreRunner临时签名Universal Fat劫持器：codesign_id拼写混淆RossetaInfra冒充Apple Rosetta）]]（`sha256:63098c56b112` · 本地实样已落盘）
- [[samples/[sample] macOS_Conduit_SearchProtectHijack_cc2255a9|[sample] macOS_Conduit_SearchProtectHijack_cc2255a9（Conduit/VSearch SearchProtect.app：浏览器插件注入与主页/代理防恢复锁定）]]（`sha256:cc2255a9a046` · 本地实样已落盘）
- [[samples/[sample] macOS_AMCleaner_SignedUnPackDropper_98d64c6b|[sample] macOS_AMCleaner_SignedUnPackDropper_98d64c6b（AMCleaner有效签名隐藏下载器UnPackNw.app：LSUIElement静默拉取捆绑流氓软件）]]（`sha256:98d64c6b9836` · 本地实样已落盘）
- [[[sample] OSX_VSearch_PirritPersist_008cc1f4]] — 真实 Objective-See `VSearch (Pirrit).zip` 实测守护进程（`008cc1f4dcd6`，39 KB），经搜索推广假影音安装器骗取管理员密码落地后以 LaunchDaemons/Agents 持久化，持续回传浏览轨迹至 `t[.]trkitok[.]com` 并拉取二阶段劫持脚本。
