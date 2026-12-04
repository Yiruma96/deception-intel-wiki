---
title: "[事件] Sova 假Chrome与加密钱包且集成AES文件加密勒索Android木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2021–2024"
region: "欧美、菲律宾及全球（200+ 银行与加密应用）"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] Sova 假Chrome与加密钱包且集成AES文件加密勒索Android木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：欧美、菲律宾及全球（200+ 银行与加密应用） ｜ **目标端侧**：Android ｜ **关联组织/家族**：Sova 地下 MaaS 团伙（v4/v5）

## 一、事件核心摘要

Cleafy 追踪的 Sova 木马伪装为 Chrome、Amazon 或 NFT 应用，将核心 `.dex` 释放至 `Android/obb/`，除覆盖 200+ 金融/加密应用、窃取 Gmail/GPay Cookie 与 Binance/Trust Wallet 助记词外，v5 版本更罕见集成移动端 AES 文件加密勒索模块（追加 `.enc` 后缀）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 知名图标伪装与 OBB 释放：伪装 Chrome/Amazon 诱导安装，将核心 `.dex` 解包至共享目录 `Android/obb/`。
- 2. 无障碍反卸载锁死：检测到用户进入设置卸载时强行退回主屏并弹出伪造提示 `This app is secured`。
- 3. 银行、Cookie 与助记词全收割：结合覆盖页、VNC 控屏窃取 Google Cookie 与 Binance/Trust Wallet 助记词。
- 4. 移动端 AES 文件加密勒索：v5 激活勒索模块对设备内文档与照片执行 AES 加密并重命名为 `.enc`。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- v5 MD5：`74b8956dc35fd8a5eb2f7a5d313e60ca`；v4 MD5：`0533968891354ac78b45c486600a7890`；加密后缀：`.enc`。

## 四、一手权威报告逐字原话

> The aim of TAs is to encrypt the files inside the infected devices through an AES algorithm and renaming them with the extension “.enc”.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非预期应用在共享存储目录高频遍历加密改写文件扩展名及拦截系统卸载界面。

## 六、一手权威信源

- [SOVA malware is back and is evolving rapidly - Cleafy Labs](https://www.cleafy.com/cleafy-labs/sova-malware-is-back-and-is-evolving-rapidly)
