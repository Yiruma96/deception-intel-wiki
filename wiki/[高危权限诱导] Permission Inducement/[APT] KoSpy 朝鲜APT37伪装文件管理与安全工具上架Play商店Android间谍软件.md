---
title: "[APT] KoSpy 朝鲜APT37伪装文件管理与安全工具上架Play商店Android间谍软件"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2022-03 – 2025-03"
region: "韩国（韩语与英语用户）"
target_os: "Android"
schema_version: v2.1
actor_type: "APT"
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [APT] KoSpy 朝鲜APT37伪装文件管理与安全工具上架Play商店Android间谍软件

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2022-03 – 2025-03 ｜ **主要波及地区**：韩国（韩语与英语用户） ｜ **目标端侧**：Android ｜ **关联组织/家族**：朝鲜 APT37（ScarCruft）

## 一、事件核心摘要

Lookout 于 2025 年 3 月披露朝鲜 APT37 开发的 Android 间谍软件 KoSpy，曾伪装成 `File Manager`（`com.file.exploer`）、`Phone Manager`、`Smart Manager`、`Kakao Security` 等 5 款实用工具上架 Google Play 与 Apkpure，经 Firebase Firestore 延时激活并动态加载窃密插件。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 上架商店伪装实用工具：以文件管理、手机清理或 Kakao 安全工具名义上架 Play 与第三方商店，提供基础功能掩护。
- 2. Firebase 延时激活与反沙箱：从 Firebase Firestore 拉取初始配置与激活日期，并检测规避模拟器环境。
- 3. 动态加载插件与无障碍滥用：向二阶段 C2 请求加密 JSON 插件，按需下发并滥用无障碍服务。
- 4. 全维度隐私窃密：采集短信、通话、定位、录音拍照、录屏、键盘记录与 Wi-Fi 信息经 AES 加密外传。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型包名：`com.file.exploer`（`File Manager`）；开发者账号：`Android Utility Developer`；初始配置：Firebase Firestore。

## 四、一手权威报告逐字原话

> KoSpy samples in Lookout's corpus masquerade as five different apps: 휴대폰 관리자 (Phone Manager), File Manager, 스마트 관리자 (Smart Manager), 카카오 보안 (Kakao Security) and Software Update Utility.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控工具类应用从云配置服务拉取未知二阶段 C2 并动态加载可执行插件。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `KoSpy (APT37)` / `com.tool.updater` | `75d9353c8fd8f0f8...` | 韩/英双语 `Software Update Utility` 商店白壳掩护 + Firebase Firestore 云控（`552019718209`）+ `InMemoryDexClassLoader` 内存动态插件 | [查看完整逆向](./samples/%5Bsample%5D%20KoSpy_com.tool.updater_75d9353c.md) |

| `KoSpy (APT37)` / `com.kakao.update` | `3ca78cecb854ac65...` | 仿韩国 `카카오 보안`（Kakao Security）冷启动假权限阻塞窗 + `MANAGE_EXTERNAL_STORAGE` / 全量 SMS / `MediaProjection` 录屏 + 独立 Firebase（`279310321202`） | [查看完整逆向](./samples/%5Bsample%5D%20KoSpy_com.kakao.update_3ca78cec.md) |
## 六、一手权威信源

- [Lookout Discovers North Korean APT37 Mobile Spyware (KoSpy) - Lookout](https://www.lookout.com/threat-intelligence/article/lookout-discovers-new-spyware-by-north-korean-apt37)
