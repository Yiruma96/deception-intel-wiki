---
title: "[APT] PROMETHIUM关联StrongPity二代安卓间谍木马诱导开启无障碍与通知访问权批量收割17款通讯应用消息并尝试su提权案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲、中东与南亚"
date: "2023-01"
hop: "Hop-110A"
ui_self_check: "伪装安全通讯或实用软件的定制APK引导受害者依次打开无障碍服务与通知访问权（Notification Access），后台将拦截到的17款主流聊天软件消息写入本地数据库并按需下载动态采集模块。"
---

# [APT] PROMETHIUM关联StrongPity二代安卓间谍木马诱导开启无障碍与通知访问权批量收割17款通讯应用消息并尝试su提权案

## 0. §四.4 界面诱骗一句话自检
> 伪装安全通讯或实用软件的定制APK引导受害者依次打开无障碍服务与通知访问权（Notification Access），后台将拦截到的17款主流聊天软件消息写入本地数据库并按需下载动态采集模块。

## 1. 事件摘要与核心载体
ESET Research 披露与 APT 组织 `PROMETHIUM` 关联的 `StrongPity` 行动第二代安卓间谍木马。相较于一代样本，二代木马将端侧界面权限诱导作为核心突破口，同时滥用安卓**无障碍服务（`AccessibilityService`）与通知监听访问权（`Notification Access`）**双通道收集设备上的即时通讯内容（MITRE `C0033` 记录其定向收割多达 `17` 款主流聊天与消息应用的通知正文），并将窃取的数据持久化落盘至本地加密数据库；同时木马在后台尝试执行 `su` 命令试探 Root 提权，并采用模块化架构从 C2 动态拉取专项数据采集插件以缩小主包静态特征面。

## 2. 端侧交互行为链（4 阶段）
1. **L0 定制化伪装应用定向投递**：经水坑站点或定向社工链接向特定目标群推送伪装正常通讯或工具类的二代 `StrongPity` APK。
2. **L1–L2 双通道诱导开启无障碍与通知监听**：引导用户在系统设置中同时启用无障碍服务与通知使用权，覆盖屏幕明文读取与状态栏推送截取两大采集面。
3. **L3 本地数据库暂存与云端模块拉取**：将 17 款通讯应用的收发消息写入本地数据库，动态下载二阶段数据收集插件，并在后台探测执行 `su` 命令谋求更高权限。
4. **L4 持续定向情报外泄**：按计划周期将汇总的聊天记录、通话与文件情报回传 APT 基础设施。

## 3. 权威披露原话与界面诱骗信号
> ESET 逆向揭示，StrongPity 二代安卓木马通过同时滥用无障碍服务与通知访问权实现了对多款加密即时通讯应用的明文级监听，并借动态下发采集模块与本地数据库缓存大幅增强长期潜伏能力。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测同时声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_NOTIFICATION_LISTENER_SERVICE`、内嵌多款 IM 包名过滤表且存在 `Runtime.exec("su")` 试探调用的异常 APK。
- **page-tagger（页面打标）**：拦截工具或第三方聊天克隆包在首启流程中连续诱导开启无障碍与通知访问权的复合索权界面。
- **HSDR + 3B Agent**：监控持有通知监听权限的非系统应用将跨应用通知正文高频写入本地 SQLite 库并向陌生境外 IP 批量外发的间谍行为。

## 5. 权威一手信源
- [StrongPity (PROMETHIUM) Espionage Campaign Targeting Android Users via Accessibility Services & Notification Access - ESET WeLiveSecurity](https://www.welivesecurity.com/2023/01/10/strongpity-espionage-campaign-targeting-android-users/)
