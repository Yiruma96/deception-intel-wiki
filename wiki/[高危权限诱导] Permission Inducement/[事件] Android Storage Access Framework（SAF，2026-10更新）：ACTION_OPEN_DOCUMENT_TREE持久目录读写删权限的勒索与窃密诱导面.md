---
title: "[事件] Android Storage Access Framework（SAF，2026-10更新）：ACTION_OPEN_DOCUMENT_TREE持久目录读写删权限的勒索与窃密诱导面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-147A"
ui_self_check: "2026年10月23日更新的Android存储访问框架（SAF）文档详述应用无需申请传统存储权限即可通过ACTION_OPEN_DOCUMENT_TREE拉起系统目录选择器并获持久增删改查权，被移动端勒索与文档窃密软件广泛滥用于绕过分区存储限制。"
---

# [事件] Android Storage Access Framework（SAF，2026-10更新）：ACTION_OPEN_DOCUMENT_TREE持久目录读写删权限的勒索与窃密诱导面

## 0. §四.4 界面诱骗一句话自检
> 2026年10月23日更新的Android存储访问框架（SAF）文档详述应用无需申请传统存储权限即可通过ACTION_OPEN_DOCUMENT_TREE拉起系统目录选择器并获持久增删改查权，被移动端勒索与文档窃密软件广泛滥用于绕过分区存储限制。

## 1. 事件摘要与核心载体
Android Developers官方《Open files using the Storage Access Framework》（2026年10月23日更新）说明了SAF机制允许客户端应用通过ACTION_CREATE_DOCUMENT、ACTION_OPEN_DOCUMENT与ACTION_OPEN_DOCUMENT_TREE调用系统文件选择器，绕过全盘存储审批直接获取用户所选本地或云盘目录的长期持久读写与删除权限（包括外置USB与Documents/Downloads目录）。在Android 11+推行分区存储并收紧MANAGE_EXTERNAL_STORAGE商店审核后，不少窃密与移动勒索木马改以“选择备份文件夹/修复文档乱码”话术诱导用户在SAF选择器中点选“使用此文件夹”，从而合法取得整个下载或文档目录的持久化批量窃取与加密权。

## 2. 端侧交互行为链（4 阶段）
1. 恶意清理、假云盘或移动勒索App无需在清单声明敏感全盘存储权限，即可规避商店静态拦截 → 2. 运行时应用弹出“请点击下方‘使用此文件夹’以开启极速清理/文档同步”引导层，同时调用ACTION_OPEN_DOCUMENT_TREE定位至Downloads或Documents目录 → 3. 受害者在系统SAF选择器中点击“允许访问”后，恶意程序获得该目录及全部子目录的持久读写删权限，立即静默窃取PDF/账单/钱包备份或批量加密勒索 → 4. 端侧HSDR需对非文件管理类应用借ACTION_OPEN_DOCUMENT_TREE请求Documents/Downloads根目录并短时大量读取或改写文件的行为触发拦截

## 3. 权威披露核心信号与界面诱骗机制
> Android SAF机制使应用无需声明敏感存储权限即可经ACTION_OPEN_DOCUMENT_TREE诱获用户所选目录的持久读写删权，成为绕过分区存储的窃密与勒索入口。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应对侧载或工具类应用通过ACTION_OPEN_DOCUMENT_TREE获授Downloads/Documents/DCIM目录后短时高频读取、外传或批量改名加密文件的行为实施即时阻断。

## 5. 权威一手信源
- [Open files using the Storage Access Framework - Android Developers](https://developer.android.com/guide/topics/providers/document-provider)
