---
title: "[事件] ZuRu借搜索推广分发木马化iTerm2与Termius磁盘映像诱导开发者运行植入Khepri后门案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "中国与亚太及全球"
date: "2024-01"
hop: "Hop-86A"
ui_self_check: "开发者从搜索引擎推广站挂载下载的iTerm2、Termius或Navicat磁盘映像拖入Applications运行后，前台正常呈现完整终端界面而后台请求提权驻留伪装服务。"
---

# [事件] ZuRu借搜索推广分发木马化iTerm2与Termius磁盘映像诱导开发者运行植入Khepri后门案

## 0. §四.4 界面诱骗一句话自检
> 开发者从搜索引擎推广站挂载下载的iTerm2、Termius或Navicat磁盘映像拖入Applications运行后，前台正常呈现完整终端界面而后台请求提权驻留伪装服务。

## 1. 事件摘要与核心载体
macOS.ZuRu长期针对研发运维群体实施搜索引擎广告投毒，将恶意动态库注入iTerm2、Termius、Navicat与Microsoft Remote Desktop磁盘映像并用临时签名重打包；开发者按标准安装界面拖入Applications启动时，前台正常打开原版SSH与数据库管理界面掩人耳目，后台加载器静默拉取定制Khepri C2远控后门实现持久化控制。

## 2. 端侧交互行为链（4 阶段）
1. 搜索引擎竞价广告将检索iTerm2与Termius的开发者引流至高仿下载站获取磁盘映像 → 2. 挂载映像按标准向导将重签名篡改的应用捆绑包拖入Applications目录双击启动 → 3. 前台正常渲染原版终端仿真与数据库客户端工作界面消除开发者安全戒心 → 4. 被篡改辅助框架在后台拉取解密Khepri远控载荷并伪装系统通知进程常驻通信

## 3. 权威披露原话与界面诱骗信号
> Users searching for the popular Terminal emulator iTerm2 were redirected to a malicious site hosting a trojanized version of the app, and researchers discovered pirated macOS apps leveraging the open-source Khepri C2 framework for post-infection operations.

## 4. 3B Agent 端侧防御与检测要点
强制核验开发运维工具的Apple公证状态与原始厂商Team ID签名一致性，结合HSDR拦截终端工具启动时从外部域名拉取隐藏Mach-O载荷的行为。

## 5. 权威一手信源
- [macOS.ZuRu Resurfaces: Modified Khepri C2 Hides Inside Doctored Termius App](https://www.sentinelone.com/blog/macos-zuru-resurfaces-modified-khepri-c2-hides-inside-doctored-termius-app/)
- [Jamf Threat Labs Discovers Pirated macOS Apps Similar to ZuRu Malware](https://www.jamf.com/blog/jtl-malware-pirated-applications/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_ZuRu_Trojanized_iTerm2_UltraEdit_LibCrypto2_DylibHijack_2c269ff4|macOS ZuRu 木马化 iTerm2 / UltraEdit 劫持动态库 libcrypto.2.dylib（Objective-See 百度竞价投毒 + TCC 继承实样）]]（`2c269ff4216d`，`macOS`，永久落盘验证）
