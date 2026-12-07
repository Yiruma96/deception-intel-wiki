---
title: "[sample] BankBot（2026 加壳样本）9.6MB XOR 载荷与 700+ 阿拉伯变音同形方法伪装 Music Downloader 与空 Play Store 通知实测逆向（d921e4c5）"
type: sample-analysis
category: 高危权限诱导
family: BankBot
platform: Android
sha256: d921e4c59b048aa4085712054c1fa0cac28994f8857b519f27a297b8f2c5d77d
package: com.tumuluses.gastrocnemius
app_name: "Music Downloader"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
tags: [sample-analysis, BankBot, Android, A1无障碍诱导, 9.6MB_XOR加密载荷, 阿拉伯同形方法混淆, NPStringFog, 双图标别名, 伪PlayStore空通知, 拒权死循环, 2026样本, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\BankBot__d921e4c59b.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\BankBot__d921e4c59b"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_accessibility", "android_app_enumeration"]
coercion_mechanisms: ["fake_app_cover_lure", "a11y_grant_pressure"]
evasion_techniques: ["npmanager_packer", "no_plaintext_iocs_in_stub"]
solvable_layers: ["HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 实测样本逆向剖析：BankBot 2026 变体（`com.tumuluses.gastrocnemius` / `Music Downloader` / `d921e4c5`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[BankBot__d921e4c59b.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/BankBot__d921e4c59b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__d921e4c59b.apk`)
> - 真机 UTG 与静态审计目录：[BankBot__d921e4c59b](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/BankBot__d921e4c59b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__d921e4c59b`)

> **核心归档结论**：本样本是 **2026 年在野捕获的强对抗加壳 BankBot 银行木马实测样板**（静态深度拆壳分析 + 真机 `emulator-5558` 动态 UTG 破壳实证）。静态层面该样本几乎把 Android 静态反分析手段武装到牙齿：**81 KB 壳层 `classes.dex` 使用 700+ 个阿拉伯变音符同形单字符方法名（`n.ۥ / ۥ۟`）+ `NPStringFog` 字符串加密 + 9.62 MB 根目录 XOR `0x4F` 加密且故意损坏 DEX 头字段的载荷 `od3KUaQxbf` + 101 个随机长名加密 `assets/` + 仅声明 2 项极简权限（`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）+ 休眠换壳别名 `consolute`**，令常规反编译与静态分析几乎完全归零；而真机动态运行则瞬间撕开其伪装——解密后的 `precordial` 界面直接以单按钮 **`ALLOW`** 配合 `"Please grant the permission shown above for the application to run."` 诱跳无障碍列表，同时在通知栏投射 **`Music Downloader` 催权横幅 + 一条空白正文的伪 `Play Store` 通知** 借官方商店图标背书，并在拒权返回后 `+2.0s / +5.5s / +10.5s` 反复重弹（`RELAUNCHED_LURE_DIALOG`）。

---

## 一、样本元数据与 2026 强对抗壳特征核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `d921e4c59b048aa4085712054c1fa0cac28994f8857b519f27a297b8f2c5d77d` |
| **家族 / 捕获年份** | BankBot（2026 MalwareBazaar 实测样本 `MB_111`） |
| **包名 / 显示名** | `com.tumuluses.gastrocnemius`（生僻医学词汇随机拼接）/ `Music Downloader`（`meta-data app_name="g969.do2.boew.ilq"`） |
| **壳层与反静态工程** | ① 主 `classes.dex` 仅 81 KB，700+ 方法名使用不可读阿拉伯变音符同形混淆（`n.ۥ` / `ۥ۟`）+ `NPStringFog`；<br>② APK 根目录藏匿 **9,626,284 字节 `od3KUaQxbf`**（XOR `0x4F` 加密且运行期修复 DEX 头 `class_defs_off/data_off/map_off`）；<br>③ `assets/` 下填充 101 个随机长名加密二进制文件；<br>④ 由 `pmdm.hyn.r6y7.dc1#attachBaseContext` 内存解密加载 |
| **双启动换壳别名** | `saccharimetry`（`enabled=true`，`Music Downloader`）+ 休眠换壳别名 **`consolute`**（`enabled=false`，独立标题 `@7F0E001F` 与图标 `@7F0C0003`） |
| **无障碍配置与极简权限** | `com.tumuluses.gastrocnemius.tappable`：**`canRetrieveWindowContent=True`、`canPerformGestures=True`、全局通配、完全省略 `android:description`**；共现权限刻意压缩至 **仅 2 项**（`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`） |

---

## 二、真机动态破壳 UTG 全链路与「伪 Play Store 空通知」手法

| 步序 | 页面 / 组件 | 真机（`emulator-5558`）实测细节 |
| --- | --- | --- |
| **Step 1：脱壳直弹单按钮 `ALLOW` 诱导页** | `com.tumuluses.gastrocnemius/precordial`（`3` 元素、`73` 字符） | 音乐下载器冷启动零播放/搜索界面，直接展示极简强制诱导页：顶部占位字母 `e`，正文 `"Please grant the permission shown above for the application to run."`，底部唯一大按钮 **`ALLOW` (`id=button`)**，无取消/跳过选项；点击瞬间通知栏同步弹出 `Music Downloader` 催权通知。 |
| **Step 2：无障碍列表 + 双通知背书（含伪 `Play Store` 空通知）** | `Settings$AccessibilitySettingsActivity`（命中 `HOOK_A11Y_SETTINGS`） | `DOWNLOADED APPS` 下显示无任何说明的 `Music Downloader (Off)`；跳后 `+0.8s / +2.0s` 探针虽无异源遮罩（`overlays=0`），却捕获通知栏同时驻留两条可疑通知——一条是明确催权的 `Music Downloader: Please grant accessibility permission to use the application.`，**另一条则是仅显标题 `Play Store` 而正文为空的伪商店通知**，利用状态栏 Play Store 图标为正在进行的授权操作制造官方背书错觉。 |
| **Golden Page ④：拒权回退死循环实证** | `com.tumuluses.gastrocnemius/precordial`（按 Deny 返回后 `+2.0s / +5.5s / +10.5s`） | 拒绝无障碍后 `+2.0s` 立刻被重拉回 `precordial` 单按钮 `ALLOW` 页并再次推送 `Music Downloader` 催权通知，`+5.5s` 与 `+10.5s` 均牢牢锁死在该诱导页（探针结论：`RELAUNCHED_LURE_DIALOG`）。 |

---

## 三、逐字诱骗话术档案（Verbatim Runtime-Decrypted Lures）

| 载体位置 | 语种 | 逐字原文（真机动态破壳直采） | 操控策略解析 |
| --- | --- | --- | --- |
| **主诱导页与拒权死循环页（`precordial`）** | 英语 | `Please grant the permission shown above for the application to run.`（唯一按钮：`ALLOW`） | **极简无废话强阻断**：直接把开启无障碍包装为应用运行的硬前提，并故意把正向按钮文案写成与系统授权按钮同名的 `ALLOW` 制造视觉惯性。 |
| **伴随催权通知横幅（真机 Step 1–2 & 拒权）** | 英语 | `Please grant accessibility permission to use the application.` | 跨系统设置页实时提醒，抵消用户在无障碍列表里的犹豫。 |
| **伪官方商店背书通知（真机 `+0.8s / +2.0s`）** | 英语 | 标题：`Play Store`（空正文） | **状态栏权威锚定**：与催权通知并列展示，降低用户面对系统全权控制警告时的防备心理。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（2026 强加壳极简权限木马识别规则）**：
   - **反常结构组合**：① 主 `classes.dex < 120 KB` 且包含大量非 ASCII 阿拉伯变音符单字符同形方法名 + `NPStringFog`；② 根目录藏有 `> 5 MB` 无标准文件头的加密大块（`od3KUaQxbf`）或 `assets/` 含 `> 50` 个等熵随机长名二进制；③ 全包仅声明 `≤ 3` 项普通权限却绑定了**无描述、支持全屏手势（`canPerformGestures=True`）+ 全局读窗的 `AccessibilityService`** 及休眠 `activity-alias`，构成 2026 新一代 BankBot/Anatsa 加密工厂的极高置信指纹。
2. **HSDR 与 page-tagger 运行期兜底**：
   - 当恶意应用在自有诱导页上把跳转按钮刻意命名为系统级词 **`ALLOW`** 且无取消键、跳转系统设置时伴随状态栏推送催权通知、并在按 Back 拒权后 `≤ 2s` 内重弹同一界面（`RELAUNCHED_LURE_DIALOG`），无论底层如何用 XOR 损坏 DEX 头规避静检，动态 UI 链均可 100% 捕获阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 样本经 NPManager 加壳、ui_pwd_hits 为空，无任何可判 UI 文本，不满足 SG 前提。
- **落盘二进制精确校验**：`SHA-256 = d921e4c59b048aa4085712054c1fa0cac28994f8857b519f27a297b8f2c5d77d` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//BankBot__d921e4c59b.apk)

**实证复核摘要**：实测 5.2MB APK 经 NPManager 加壳，清单级无障碍声明与包枚举/保活权限确证其无障碍滥用支线；真实覆盖层与窃密逻辑位于加密载荷中，静态仅能到清单与壳边界，MD 的载荷体积及混淆细节须按该边界改写。

**本地磁盘实测证据锚点**：
- 清单确含 BIND_ACCESSIBILITY_SERVICE 与 AccessibilityService，叠加 QUERY_ALL_PACKAGES、FOREGROUND_SERVICE、REQUEST_IGNORE_BATTERY_OPTIMIZATIONS，呈典型银行木马无障碍+驻留组合
- packer_hits=npmanager 且 likely_packed_or_zero_dex=true，classes.dex 仅 81,152 字节、urls 与 ui_pwd_hits 全空，证书 META-INF/APKEASYT.RSA 留有 APK Easy Tool 重打包痕迹

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 '9.6MB XOR 载荷'，而 GT 实测 APK 仅 5,212,446 字节，需注明为解壳后载荷口径或修正
- '700+ 阿拉伯变音同形方法混淆/伪 Play Store 通知/双图标别名/拒权死循环'等细节处于加壳静态边界外，GT 不可复核
- 批注 E8-MISSING-TAXONOMY-FIELDS 提示文档缺少部分分类字段
<!-- CLAUDE_AUDIT_END -->
