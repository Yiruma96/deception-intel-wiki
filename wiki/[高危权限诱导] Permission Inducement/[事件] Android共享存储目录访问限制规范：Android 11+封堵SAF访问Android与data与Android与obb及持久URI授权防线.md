---
title: "[事件] Android共享存储目录访问限制规范：Android 11+封堵SAF访问Android与data与Android与obb及持久URI授权防线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-147A"
ui_self_check: "Android共享存储文档明确Android 11+禁止经ACTION_OPEN_DOCUMENT与ACTION_OPEN_DOCUMENT_TREE选择Android/data与Android/obb敏感私有目录，同时阐明takePersistableUriPermission持久授权的边界与滥用风险。"
---

# [事件] Android共享存储目录访问限制规范：Android 11+封堵SAF访问Android与data与Android与obb及持久URI授权防线

## 0. §四.4 界面诱骗一句话自检
> Android共享存储文档明确Android 11+禁止经ACTION_OPEN_DOCUMENT与ACTION_OPEN_DOCUMENT_TREE选择Android/data与Android/obb敏感私有目录，同时阐明takePersistableUriPermission持久授权的边界与滥用风险。

## 1. 事件摘要与核心载体
Android Developers官方《Access documents and other files from shared storage》明确了Android 11（API 30）起对SAF目录树授权的关键收紧边界：禁止任何应用通过ACTION_OPEN_DOCUMENT或ACTION_OPEN_DOCUMENT_TREE诱导用户选择Android/data/及Android/obb/目录及其子目录，彻底阻断恶意软件借SAF窃取其他应用（如即时通讯软件缓存、金融App外置私有文件）的跨应用数据路径；但同时，一旦用户授权其他共享目录并被恶意应用调用takePersistableUriPermission()固化权限，只要目录未被删除移动，恶意应用即可在重启后长期静默访问，成为隐蔽持久化数据窃取通道。

## 2. 端侧交互行为链（4 阶段）
1. 早期Android间谍与文件窃密软件借ACTION_OPEN_DOCUMENT_TREE诱导用户授权Android/data目录以直接盗取微信/Telegram/网银缓存文件 → 2. Android 11+在系统选择器层彻底封锁Android/data与Android/obb目录选择，阻断跨应用私有目录窃取 → 3. 攻击者随即转向诱导用户选择自建共享目录、Downloads或外部SD卡根目录并立刻调用takePersistableUriPermission()固化重启不失效的访问权 → 4. 端侧防线应定期审计并向用户展示非文件管理类应用持有的持久化SAF目录授权清单，支持一键回收

## 3. 权威披露核心信号与界面诱骗机制
> Android 11+虽封堵SAF访问Android/data与Android/obb私有目录，但恶意应用仍可诱导授权共享目录并借takePersistableUriPermission实现跨重启持久窃密。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应记录并监控侧载应用调用takePersistableUriPermission()固化共享目录权限的行为，并在检测到后台异常遍历外传时自动吊销其URI授权。

## 5. 权威一手信源
- [Access documents and other files from shared storage - Android Developers](https://developer.android.com/training/data-storage/shared/documents-files)
