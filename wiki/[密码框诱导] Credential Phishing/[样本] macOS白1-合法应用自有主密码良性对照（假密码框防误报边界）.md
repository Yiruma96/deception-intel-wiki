---
title: "[样本] macOS白1-合法应用自有主密码良性对照（假密码框防误报边界）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[密码框诱导] Credential Phishing"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "标杆白样本 2/8 (25.0%)｜35 款开源良性对照库密码库品类"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS白1-合法应用自有主密码良性对照（假密码框防误报边界）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：标杆白样本 2/8 (25.0%)｜35 款开源良性对照库密码库品类

在 8 款标杆良性对照中占 **2/8（25.0%）**；是行为 1A/1B（假系统密码框）最关键的防误报对照边界。

## 2. 诱导机制与端侧交互特征
以 KeePassXC、Cryptomator 为代表的合法开源加密/密码管理工具，在启动或解锁保险库时同样会弹出原生或跨平台密码输入框，用于解锁应用**自有数据库主密码**，绝不冒充 macOS 系统身份或调用 `dscl` 校验系统登录密码。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `W1-01` | **keepassxc** | `keepassxreboot/keepassxc` | GitHub Open Source | 开源正版桌面应用 | ohos.permission.CONTROL_DEVICE | `...` |
| `W1-02` | **cryptomator** | `cryptomator/cryptomator` | GitHub Open Source | 开源正版桌面应用 | ohos.permission.ACCESS_USER_FULL_DISK | `...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
明确区分“应用自有主密码解锁（标题显式标注自身品牌、文案围绕数据库/保险库解锁、无系统图标伪装与 `dscl` 校验）”与“冒充系统/第三方索要系统管理员开机密码”，保证 FPR < 1%。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [【事件】 假冒国家税务总局个税退税邮件与人工退税钓鱼页窃取银行卡密码案](../%5B%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%5D%20Financial%20Fraud/%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%81%87%E5%86%92%E5%9B%BD%E5%AE%B6%E7%A8%8E%E5%8A%A1%E6%80%BB%E5%B1%80%E4%B8%AA%E7%A8%8E%E9%80%80%E7%A8%8E%E9%82%AE%E4%BB%B6%E4%B8%8E%E4%BA%BA%E5%B7%A5%E9%80%80%E7%A8%8E%E9%92%93%E9%B1%BC%E9%A1%B5%E7%AA%83%E5%8F%96%E9%93%B6%E8%A1%8C%E5%8D%A1%E5%AF%86%E7%A0%81%E6%A1%88.md)
- [【事件】 欧美与国内假冒房东Airbnb与闲鱼低价急租发偷记门锁密码骗定金租房诈骗](../%5B%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%5D%20Financial%20Fraud/%5B%E4%BA%8B%E4%BB%B6%5D%20%E6%AC%A7%E7%BE%8E%E4%B8%8E%E5%9B%BD%E5%86%85%E5%81%87%E5%86%92%E6%88%BF%E4%B8%9CAirbnb%E4%B8%8E%E9%97%B2%E9%B1%BC%E4%BD%8E%E4%BB%B7%E6%80%A5%E7%A7%9F%E5%8F%91%E5%81%B7%E8%AE%B0%E9%97%A8%E9%94%81%E5%AF%86%E7%A0%81%E9%AA%97%E5%AE%9A%E9%87%91%E7%A7%9F%E6%88%BF%E8%AF%88%E9%AA%97.md)
- [【事件】 社区领鸡蛋引流微信群每日换密码私域养生直播间天价神药坑老诈骗案](../%5B%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%5D%20Financial%20Fraud/%5B%E4%BA%8B%E4%BB%B6%5D%20%E7%A4%BE%E5%8C%BA%E9%A2%86%E9%B8%A1%E8%9B%8B%E5%BC%95%E6%B5%81%E5%BE%AE%E4%BF%A1%E7%BE%A4%E6%AF%8F%E6%97%A5%E6%8D%A2%E5%AF%86%E7%A0%81%E7%A7%81%E5%9F%9F%E5%85%BB%E7%94%9F%E7%9B%B4%E6%92%AD%E9%97%B4%E5%A4%A9%E4%BB%B7%E7%A5%9E%E8%8D%AF%E5%9D%91%E8%80%81%E8%AF%88%E9%AA%97%E6%A1%88.md)
- [【事件】 Apple_ID密码重置弹窗轰炸锁屏与伪造官方客服来电骗取验证码](./%5B%E4%BA%8B%E4%BB%B6%5D%20Apple_ID%E5%AF%86%E7%A0%81%E9%87%8D%E7%BD%AE%E5%BC%B9%E7%AA%97%E8%BD%B0%E7%82%B8%E9%94%81%E5%B1%8F%E4%B8%8E%E4%BC%AA%E9%80%A0%E5%AE%98%E6%96%B9%E5%AE%A2%E6%9C%8D%E6%9D%A5%E7%94%B5%E9%AA%97%E5%8F%96%E9%AA%8C%E8%AF%81%E7%A0%81.md)
- [【事件】 Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密](./%5B%E4%BA%8B%E4%BB%B6%5D%20Atomic_macOS_Stealer_AMOS%E6%90%9C%E7%B4%A2%E5%B9%BF%E5%91%8A%E5%81%87Homebrew%E4%B8%8E%E6%AD%BB%E5%BE%AA%E7%8E%AF%E7%B3%BB%E7%BB%9F%E5%AF%86%E7%A0%81%E6%A1%86%E7%AA%83%E5%AF%86.md)
- [keepassxc (W1-01)](https://github.com/keepassxreboot/keepassxc)
- [keepassxc (W1-01)](https://github.com/keepassxreboot/keepassxc/releases)
- [cryptomator (W1-02)](https://github.com/cryptomator/cryptomator)
- [cryptomator (W1-02)](https://github.com/cryptomator/cryptomator/releases)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`W1-01` · keepassxc**（`keepassxreboot/keepassxc`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
- **`W1-02` · cryptomator**（`cryptomator/cryptomator`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
