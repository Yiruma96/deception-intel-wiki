---
title: "[事件] Android 16官方行为变更规范引入本地网络访问保护（Local Network Protection）纳入附近设备权限组封堵免授权局域网探测"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-131A"
ui_self_check: "Android 16起将应用访问本地局域网纳入Nearby devices权限组显式管控（Local Network Protection），并要求申请后台健康传感器权限的应用必须声明独立隐私政策说明界面。"
---

# [事件] Android 16官方行为变更规范引入本地网络访问保护（Local Network Protection）纳入附近设备权限组封堵免授权局域网探测

## 0. §四.4 界面诱骗一句话自检
> Android 16起将应用访问本地局域网纳入Nearby devices权限组显式管控（Local Network Protection），并要求申请后台健康传感器权限的应用必须声明独立隐私政策说明界面。

## 1. 事件摘要与核心载体
Android Developers官方《Android 16行为变更规范》（2026年12月更新）进一步收窄应用静默探测本地网络与后台传感器的权限边界：首次引入Local Network Protection（本地网络保护）机制，未来将通过Nearby devices权限组下的新权限显式管控应用对局域网设备与本地端口的访问，直接制约恶意应用免弹窗扫描同网段路由器、IoT设备或探测本机无线ADB/代理服务端口；同时要求迁移至细粒度后台传感器权限（如READ_HEALTH_DATA_IN_BACKGROUND）的应用必须显式声明隐私政策展示Activity，压低伪装工具静默采数空间。

## 2. 端侧交互行为链（4 阶段）
1. 恶意或灰色Android应用借普通联网权限试图在后台静默扫描局域网设备、路由器管理后台或本机回环/调试端口 → 2. Android 16本地网络保护机制将局域网访问收归Nearby devices权限组并触发用户显式授权提示 → 3. 攻击者被迫构造“局域网加速/智能投屏/设备互联”话术诱导用户前往设置手动放行附近设备权限 → 4. 放行后继续执行局域网横向探测、代理劫持或无线ADB配对诱导

## 3. 权威披露核心信号与界面诱骗机制
> Android 16引入Local Network Protection将局域网访问纳入Nearby devices权限组显式管控，压缩恶意应用免授权局域网与本地端口探测面。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR需重点监测非投屏/非IoT类普通应用诱导开启Nearby devices权限并在获批后密集扫描内网段或本机ADB端口的异常行为。

## 5. 权威一手信源
- [Behavior changes: Apps targeting Android 16 or higher - Android Developers](https://developer.android.com/about/versions/16/behavior-changes-16?hl=ko&_gl=1*6f1i4n*_up*MQ..*_ga*MTMzNzI2ODgwMC4xNzY0MjA1NTg5*_ga_6HH9YJMN9M*czE3NjQyMDU1ODgkbzEkZzAkdDE3NjQyMDU1ODgkajYwJGwwJGg5Mzk2NzI2MA..)
