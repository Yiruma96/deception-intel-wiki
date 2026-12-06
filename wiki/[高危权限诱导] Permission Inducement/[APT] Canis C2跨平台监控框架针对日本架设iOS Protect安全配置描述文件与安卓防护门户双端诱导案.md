---
title: "[APT] Canis C2跨平台监控框架针对日本架设iOS Protect安全配置描述文件与安卓防护门户双端诱导案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "日本"
date: "2026-04"
hop: "Hop-101B"
ui_self_check: "日本政企与个人目标访问名为“iOS Protect - セキュリティ構成プロファイル（安全配置描述文件）”或“android-protect”的日语系统安全更新门户，按提示安装系统安全配置描述文件或防护客户端后即接入跨平台Canis C2监控后端。"
---

# [APT] Canis C2跨平台监控框架针对日本架设iOS Protect安全配置描述文件与安卓防护门户双端诱导案

## 0. §四.4 界面诱骗一句话自检
> 日本政企与个人目标访问名为“iOS Protect - セキュリティ構成プロファイル（安全配置描述文件）”或“android-protect”的日语系统安全更新门户，按提示安装系统安全配置描述文件或防护客户端后即接入跨平台Canis C2监控后端。

## 1. 事件摘要与核心载体
Hunt.io威胁猎手披露此前未公开的跨平台监控指控框架`Canis C2`针对日本本土发起的移动端与桌面端配置诱导行动：攻击者在2026年初集中注册`ios-inc[.]app`、`applesecurity[.]pro`、`iosdevicepolicy[.]app`、`ios-deviceprotect[.]com`及`android-protect[.]com`、`devicesecurity[.]pro`等高迷惑性日语安全域名，向苹果设备返回标题为『iOS Protect - セキュリティ構成プロファイル（iOS Protect - 安全配置描述文件）』的伪造系统安全加固与固件更新页面诱导下载安装恶意配置描述文件，同时利用同源React管理面板统筹跨平台终端的持久化监控回连。

## 2. 端侧交互行为链（4 阶段）
1. 批量注册`applesecurity[.]pro`、`iosdevicepolicy[.]app`与`android-protect[.]com`等日语官方安全风格域名搭建水坑与钓鱼门户 → 2. 识别访问终端系统类型，向苹果设备渲染『iOS Protect - セキュリティ構成プロファイル』伪造系统安全策略与更新引导页 → 3. 以修复设备安全漏洞或合规加固话术诱导用户在系统设置中下载并批准安装恶意配置描述文件（或引导Android端安装防护包） → 4. 将受控终端纳管至基于React前端构建的跨平台`Canis C2`监控后台实施长期敏感数据采集

## 3. 权威披露原话与界面诱骗信号
> Hunt.io网络测绘报告指出，针对日本的跨平台监控框架Canis C2通过applesecurity[.]pro与ios-inc[.]app等域名托管标题为“iOS Protect - セキュリティ構成プロファイル（安全配置描述文件）”的伪装苹果安全页面，配合android-protect[.]com同步覆盖双端目标。

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger实时识别非apple.com域名使用日语/本地化『セキュリティ構成プロファイル / Security Configuration Profile』话术诱导下载描述文件的伪装安全站，并在端侧拦截未纳入企业ABM白名单的外部策略描述文件安装。

## 5. 权威一手信源
- [Canis C2 Exposed: Cross-Platform Surveillance Framework Targeting Japan with Security Configuration Profile Lures - Hunt.io](https://hunt.io/blog/canis-c2-exposed-cross-platform-surveillance-framework-japan)
