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
- [[[事件] 假冒国家税务总局个税退税邮件与人工退税钓鱼页窃取银行卡密码案]]
- [[[事件] 欧美与国内假冒房东Airbnb与闲鱼低价急租发偷记门锁密码骗定金租房诈骗]]
- [[[事件] 社区领鸡蛋引流微信群每日换密码私域养生直播间天价神药坑老诈骗案]]
- [[[事件] Apple_ID密码重置弹窗轰炸锁屏与伪造官方客服来电骗取验证码]]
- [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]]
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
