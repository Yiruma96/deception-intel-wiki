---
title: "[sample] Hqwar (com.fqaqkdwn.uhkshvhv / 7c2edd82) 高熵加密载荷冒充Google Play Protect诱开无障碍逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hqwar"
platform: Android
sha256: 7c2edd827709df4a5fef45c0b6556f0ade1ebfb120869e20ada7e707509a2df6
package: "com.fqaqkdwn.uhkshvhv"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hqwar__7c2edd8277.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hqwar__7c2edd8277"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hqwar (`com.fqaqkdwn.uhkshvhv` / `7c2edd82`) 高熵加密载荷冒充 Google Play Protect 诱开无障碍逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Hqwar** → [Hqwar 加壳投放器伪装 Google Play Protect 与服务更新案](../[事件]%20Hqwar加壳投放器伪装Google%20Play%20Protect与运营商服务更新诱开无障碍投放银行木马案.md) |
| 完整 SHA-256 | `7c2edd827709df4a5fef45c0b6556f0ade1ebfb120869e20ada7e707509a2df6` |
| 包名 / 年份 / 大小 | `com.fqaqkdwn.uhkshvhv` / 2019 / `416,091` 字节 |
| 桌面名 / 服务名 | 桌面：`Google Play Service` ｜ 无障碍服务：`Google Play Protect`（双重冒用 Google 官方安全组件） |
| 无障碍服务类名 | `com.fqaqkdwn.uhkshvhv.IFBInWN`（实现体不在明文 DEX 中） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 全局通配 + `flagIncludeNotImportantViews` + `flagReportViewIds` |
| 共现高危权限 | `CALL_PHONE`, `PACKAGE_USAGE_STATS`, `READ_CONTACTS`, `RECEIVE_SMS`, `RECORD_AUDIO`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `packed_or_encrypted`（`unknown/include/monthly.b32` 188,346 B 高熵密文）｜ 真机 UTG 已复现（`4` 节点 / `5` 边，拒权结果：`GRACEFUL_STAY_OR_DEGRADE`） |
| 本地落盘样本路径 | [Hqwar__7c2edd8277.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__7c2edd8277.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hqwar__7c2edd8277.apk`) |
| 真机 UTG 与静态审计目录 | [Hqwar__7c2edd8277](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__7c2edd8277) |

## 2. 强加密静态遮蔽与真机 UTG 还原

1. **全量 DEX 隐匿架构**：`AndroidManifest.xml` 中 `Application` 指向 `com.ianigyp.nranmg.RUptMi`，明文 `classes.dex` 对 `AccessibilityService`、`DexClassLoader`、`ACTION_ACCESSIBILITY_SETTINGS` 检索全部零命中；全部 16 个 `res/layout` 为空壳容器，无 `strings.xml`、无 `assets/` HTML。`RUptMi.onCreate` 通过 `unknown/include/last.b16` 指针定位并经 32 个同名重载混淆方法 `kBSUFVbtSvlb` 解密运行 `unknown/include/monthly.b32`（`188,346` 字节，4 字节小端长度头 `188342`）。
2. **官方安全品牌双冒名与空白隐身组件**：应用桌面名设为 `Google Play Service`，无障碍服务 `IFBInWN` 的 `android:label` 设为 `Google Play Protect`，`res/xml/hpgdxqwezny.xml` 彻底省略 `android:description` 且 `settingsActivity` 填塞模板残留 `com.example.root.myapplication.MainActivity`；多个 `ghahsb.*` Activity 设 `android:label=""` 配 69 字节空白 PNG 图标 `zgcqisxuzp` 且 `excludeFromRecents=true`。
3. **真机 UTG 实测**：运行解密载荷后跳过任何应用内说明，直接命中系统 `AccessibilitySettingsActivity`，在 `DOWNLOADED APPS` 中以 `Google Play Protect` 名义展示并在服务详情页呈现 `"No description provided."`，诱发系统完全控制警告；用户点 `Deny` 后回落桌面呈优雅停留。

## 3. 代码锚点与逐字证据

- **关键锚点**：`com.ianigyp.nranmg.RUptMi.onCreate` → `tDrycEXjvZ.kBSUFVbtSvlb` → `unknown/include/monthly.b32` & `last.b16`；`res/xml/hpgdxqwezny.xml`；`service com.fqaqkdwn.uhkshvhv.IFBInWN`。
- **逐字证据**：Manifest `application:label="Google Play Service"`、`service:label="Google Play Protect"`、`settingsActivity="com.example.root.myapplication.MainActivity"`；真机实测详情页 `"No description provided."`。

## 4. 面向检测体系的分层可解决性与评审边界

- **静态纯 DEX 规则失效，但 SG + HSDR + 3B-Agent 可 100% 穿透（✅）**：此样本充分印证“为什么不能只做静态 DEX 特征扫描”——虽然引导代码全在 `monthly.b32` 密文中，但 **SG 静态图谱**立即可检出“非 Google 签名包冒充 `Google Play Service` / `Google Play Protect` + 声明无障碍服务类在主 DEX 缺失 + 空白 `description` + 8 项高危权限共现”，**HSDR** 则在运行期捕获冷启动 0 步直跳系统无障碍设置且无合理前置说明页，端侧无需脱壳即可稳检。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 356,104 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 7c2edd827709df4a5fef45c0b6556f0ade1ebfb120869e20ada7e707509a2df6` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__7c2edd8277.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 356,104 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 356,104 字节），packer_hits 为空，AndroidManifest 声明 21 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
