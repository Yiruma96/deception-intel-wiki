---
title: "[sample] Ermac (com.gejalevubakupa.sugi / 32e4dee5) 伪造isAccessibilityTool=true绕过Android 13受限设置与36语种高仿Chrome更新悬浮窗逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Ermac"
platform: Android
sha256: 32e4dee58ea17addc5df4ffb862ab3a8df1697598cb6437f92de4075665812c2
package: "com.gejalevubakupa.sugi"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Ermac__32e4dee58e.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__32e4dee58e"
sample_on_disk: true
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Ermac (`com.gejalevubakupa.sugi` / `32e4dee5`) 伪造 `isAccessibilityTool="true"` 绕过 Android 13 受限设置与 36 语种高仿 Chrome 更新悬浮窗逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Ermac** → [ERMAC v3.0 源码泄露与 700+ 银行覆盖木马案](../[事件]%20ERMAC%20v3.0%20源码泄露与700+银行加密应用覆盖木马.md) |
| 完整 SHA-256 | `32e4dee58ea17addc5df4ffb862ab3a8df1697598cb6437f92de4075665812c2` |
| 包名 / 年份 / 大小 | `com.gejalevubakupa.sugi` / 2024 / `1,499,475` 字节 |
| 桌面名 / 宣称身份 / 服务名 | 桌面：`HookAPP`（另藏 10 大厂别名）｜ 悬浮页与通知宣称：`Chrome Update Service` ｜ 系统列表服务名：`HookAPPService`（**三方身份明显错配**） |
| 无障碍服务类名 | `com.nadebumazoyi.dowaxuca.muduyicigumaga.risudunururi` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · **`isAccessibilityTool=True`**（伪造系统辅助工具标志！）+ `accessibilityDataSensitive="no"` |
| 共现高危权限 | `CALL_PHONE`, `CAMERA`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW`；含 `HookAPPAdmin` 设备管理器 |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote`（36 语种词表静态可见）｜ 真机 UTG 已复现（`4` 节点 / `5` 边） |
| 本地落盘样本路径 | [Ermac__32e4dee58e.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__32e4dee58e.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ermac__32e4dee58e.apk`) |
| 真机 UTG 与静态审计目录 | [Ermac__32e4dee58e](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__32e4dee58e) |

## 2. 伪造 `isAccessibilityTool="true"` 绕过机制与双层 WebView 夹击链

1. **直接篡改无障碍属性绕过 Android 13+ 受限设置**：与需要分步教用户进“应用详情→允许受限设置”的普通样本不同，本样本在 `res/xml/pehibova.xml` 中直接伪造声明 `android:isAccessibilityTool="true"` 与 `accessibilityDataSensitive="no"`，企图伪装成合规无障碍辅具直接跳过系统受限拦截。
2. **36 语种高仿系统开关全屏悬浮 WebView + 跳后二次压栈教学**：`dirate#s` 在冷启动即以 `WindowManager.addView(-1,-1,type=2,flags=262144,-2)` 铺设全屏悬浮 WebView（注册 `JavascriptInterface "Android"`），将 `%Enable_Accessibility_Service%` 替换为 `"Chrome Update Service"`，并按 `k3.g.w` 36 语种映射（`en:Enable` / `zh:启用` / `ru:Включить` / `fr:Activer` / `ar:يُمكّن`）渲染伪造系统“启用”按钮；点击后 `k3.d#b` 跳入 `ACTION_ACCESSIBILITY_SETTINGS` 并**紧接着压栈第二层教学页 `vutapokutaso`**（小米或 SDK≥29 附 `0x20000/0x800000` 标志）。
3. **三方身份错配 + `WATCH_SETTINGS` 防撤权**：真机 UTG 实测中，通知横幅始终显示 `"String (HookAPP) / String (Enable Chrome Update Service)"`，而系统列表项名为 `HookAPPService`、说明为 `"If accessibility permission has been on, please turn off then turn on."`；用户按返回键或回退即由 `onBackPressed`/`onResume` 死循环重弹，获权后由 `risudunururi#h/#i` 按文本定位节点并执行 `GLOBAL_ACTION_BACK` 及 `WATCH_SETTINGS` / `WATCH_PKG_INSTALLER` 阻断撤权。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`dirate#s / #onResume / #onBackPressed`；`k3.g.w`（36 语种表）；`k3.d#b`；`vutapokutaso#onCreate`；`risudunururi#h/#i`；`res/xml/pehibova.xml`（`isAccessibilityTool="true"`）。
- **逐字原文**：`"Chrome Update Service"` ｜ `"Enable / 启用 / Включить"` ｜ `"If accessibility permission has been on, please turn off then turn on."` ｜ 真机通知横幅：`"String (HookAPP) / String (Enable Chrome Update Service)"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **四层联动直击“伪造合规标志”高阶绕过（✅）**：该样本为评审委员会提供了强实证——**绝不能将 `isAccessibilityTool="true"` 当作端侧白名单豁免依据**！结合 **SG**（非官方签名 + 10 品牌别名 + 9 项全量隐私权限却声明 `isAccessibilityTool=true`）、**HSDR**（全屏悬浮 WebView + 跳设置压栈 + 拒权死循环）与 **page-tagger / 3B-Agent**（桌面名 `HookAPP` vs 引导页 `Chrome Update Service` vs 服务名 `HookAPPService` 三方身份错配），可 100% 精准识别。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,993,132 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 32e4dee58ea17addc5df4ffb862ab3a8df1697598cb6437f92de4075665812c2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__32e4dee58e.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,993,132 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,993,132 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS。
<!-- CLAUDE_AUDIT_END -->
