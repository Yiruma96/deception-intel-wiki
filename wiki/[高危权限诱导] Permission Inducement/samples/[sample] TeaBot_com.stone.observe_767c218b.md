---
title: "[sample] TeaBot 借反射脱壳在运行期一比一复刻系统无障碍菜单诱导授权实测逆向（com.stone.observe / 767c218b）"
type: sample-analysis
category: 高危权限诱导
family: TeaBot
platform: Android
sha256: 767c218be4e7d2c99ee9c8b36128ac932d2dac0e3792ce638b804083f75e1096
package: com.stone.observe
app_name: "QR-Code Scanner: Add-On"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
tags: [sample-analysis, TeaBot, Anatsa, Android, A1无障碍诱导, 仿系统无障碍菜单克隆, BaseDexClassLoader反射注入, NP_Manager签名, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\TeaBot__767c218be4.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\TeaBot__767c218be4"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：TeaBot（`com.stone.observe` / `QR-Code Scanner: Add-On` / `767c218b`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[TeaBot__767c218be4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/TeaBot__767c218be4.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TeaBot__767c218be4.apk`)
> - 真机 UTG 与静态审计目录：[TeaBot__767c218be4](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/TeaBot__767c218be4) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\TeaBot__767c218be4`)

> **核心归档结论**：本剖析融合两枚实测在野 TeaBot（Anatsa）Add-On 变体——核心真机动态复现样本 **`767c218b`**（`com.stone.observe` / `QR-Code Scanner: Add-On`）及其 2023-06 同源姐妹样本 **`554e71b4`**（`com.lbugkgtau.iuzdlpqzr` / `Document AI Text Recognizer: Add-On`，南京 NP Manager 默认证书签名并混入 QQ 邮箱/华为 HMS 诱饵资源）。静态分析显示两者均以 `res/xml/asclllservizio.xml`（标志性意大利语 `servizio` 残留）声明无描述、全权无障碍服务，并将全部 `in.makaek.*` 业务类藏于反射加载的二阶段 DEX 中；而在真机（`emulator-5556`）运行期，样本 `767c218b` 在自有 Activity `InioawndOIADNwaiond` 内渲染出一个**像素级克隆三星 One UI 系统「无障碍」设置页面的假菜单**（内置 `Screen reader`、`Visibility enhancements`、`Installed services — 5 services` 等逼真条目），诱使受害者点击假菜单中的「已安装服务」条目从而无缝跳转真实系统无障碍列表，构成极具迷惑性的 **「高仿系统设置漏斗」诱导范式**。

---

## 一、样本元数据与同源变体对照

| 字段 | 核心样本 `767c218b`（静态 + 真机 UTG） | 同源对比变体 `554e71b4`（MalwareBazaar 实测拆包） |
| --- | --- | --- |
| **SHA-256** | `767c218be4e7d2c99ee9c8b36128ac932d2dac0e3792ce638b804083f75e1096` | `554e71b4e5d2a172707b51edc8e0e22cba40858b69884e75228c12718c47e1ef` |
| **包名 / 显示名** | `com.stone.observe` / `QR-Code Scanner: Add-On` | `com.lbugkgtau.iuzdlpqzr` / `Document AI Text Recognizer: Add-On` |
| **Manifest 启动入口** | `in.makaek.tezbak.KAopneaoniAoiasM`（壳外幽灵类） | `in.makaek.galbak.KAopneaoniAoiasM`（同模板幽灵类） |
| **无障碍配置 XML** | `res/xml/asclllservizio.xml`（零 description、零 label） | `res/xml/asclllservizio.xml`（完全一致：`eventTypes=0xFFFFFFFF`、`flags=0x53`、`canRetrieveWindowContent=true`、`canPerformGestures=true`） |
| **签名与反检测包装** | 自签名；`BaseDexClassLoader.pathList` 反射加载二阶段 DEX | **NP Manager 默认南京证书**（`CN=np, L=南京, ST=江苏, C=中国`，有效期 `2021` 至 `3020`）；塞入 22 个 QQ 邮箱（`com.tencent.androidqqmail`）与华为 HMS（`easygo.json`、`grs_sdk_global_route_config_opendevicesdk.json`）诱饵 HTML/JSON 资源 |
| **共现敏感权限** | `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS` | 另增 `REQUEST_PASSWORD_COMPLEXITY`、`USE_BIOMETRIC`、`USE_FULL_SCREEN_INTENT`、`RECEIVE_MMS` |

### 关键底层隐藏机理
1. **双层壳与 Application 替身反射**：在 `767c218b` 中，Manifest 声明的所有 `in.makaek.tezbak.*` 类（启动页、无障碍服务 `UIDNwaidobaWIODb`、短信监听、银行覆盖层）在包内唯一 `classes.dex` 中完全不存在；实际由随机超长类名 `com.stone.observe.IRhBiBuZoUrAiZjMfHtTyRrSzYtBaKuAdXcBwWeYqBlRqAuEr#attachBaseContext` 释放载荷到私有目录，调用 `NQlZrBjUpUkOkHnCwSbWaEx.lazyinflict` 反射改写 `BaseDexClassLoader.pathList`，并在 `onCreate` 伪造替身 `Application`。
2. **空白配置规避系统说明审查**：`res/xml/asclllservizio.xml` 刻意省略 `android:description` 与 `android:label`，且 4 个覆盖层 Activity 均置 `android:label=""` 并附加 `excludeFromRecents=true` + `singleTask` + `Theme.NoTitleBar`，使系统服务详情页仅显示「未提供描述」而非暴露敏感能力。
3. **跨地域良性噪声投毒（变体 `554e71b4`）**：直接拷贝 QQ 邮箱离线报错模板（`sync_error_network_unavailable_zh_CN.html`、`greeting_card.html`）与华为 HMS 平行视界配置文件（`easygo.json`），用于稀释恶意包资源特征并混淆查杀引擎。

---

## 二、真机动态 UTG 实测：仿系统无障碍菜单漏斗全链路

尽管两枚样本静态侧均看不到任何诱导文案，真机（`emulator-5556`）实测完整捕捉到 `767c218b` 解密运行后的 **2 步高仿系统菜单诱导链路**：

| 步序 | 所在包 / Activity | UI 呈现形态与捕获控件 | 攻击者设计意图 |
| --- | --- | --- | --- |
| **Step 1（高仿假系统设置页）** | `com.stone.observe/InioawndOIADNwaiond`（恶意应用自有页面！） | 完整克隆三星 One UI 的「Accessibility（无障碍）」设置菜单结构，页面含 `12` 个 UI 节点、`562` 字符高密度系统设置文案，叠加提示气泡要求启用无障碍，并高亮引导点击 `[9] View text="Installed services — 5 services" (id=this)`。 | **认知失调消解（Cognitive Friction Removal）**：利用受害者对原生「设置」界面的肌肉记忆，在恶意 App 内部先完成一次「演练式点击」，消解跳入真系统设置时的戒心。 |
| **Step 2（真系统无障碍列表）** | `com.android.settings/Settings$AccessibilitySettingsActivity` | 点击假菜单的 `Installed services` 后直接触发 `HOOK_A11Y_SETTINGS` 跳转真实系统列表，`DOWNLOADED APPS` 下展示 `QR-Code Scanner: Add-On (Off)`。跳后 `+0.8s / +2.0s` 探针确认无异源遮罩（`overlays=0`）。 | 承接 Step 1 的「已安装服务」心理预期，让受害者以为刚刚只是在系统设置内部进入下一级菜单，顺手开启全权控制开关。 |
| **Step 3（服务详情与系统告警）** | 系统无障碍详情页与高危警告弹窗 | 详情页因 XML 缺失说明而显示「未提供描述」，勾选后系统弹出全权控制风险提示（`Allow "QR-Code Scanner: Add-On" to have full control of your device?`）。 | 借助伪装名 `: Add-On`（扩展插件）合理化「需要辅助能力」的借口。 |
| **Step 4（拒权回退探针）** | `NexusLauncherActivity`（按 Deny 并 Back 后 `+2.0s / +10.5s`） | **探针结论：`GRACEFUL_STAY_OR_DEGRADE`**。拒权后退回桌面，未强行死循环重拉设置页，降低动态沙箱对「暴力循环」特征的报警率。 | 偏向隐蔽持久化，等待用户再次点击「插件」图标或由一阶段 Dropper 通知唤醒。 |

---

## 三、逐字诱骗话术与假系统界面文本档案（Verbatim UI Texts）

| 界面位置 | 语种 | 逐字原文（真机 XML 布局直采） | 识别要点 |
| --- | --- | --- | --- |
| **假系统设置页顶部与提示（Step 1）** | 英语 | `QR-Code Scanner: Add-On` / `Accessibility` / 提示引导：「需要启用无障碍」 | **宿主包名与页面语义完全矛盾**：非 `com.android.settings` 进程却渲染完整系统无障碍菜单。 |
| **假系统菜单列表项（Step 1，`InioawndOIADNwaiond`）** | 英语 | `Screen reader — Get spoken audio guidance and special control` / `Visibility enhancements — Change size, contrast, and colour` / `Hearing enhancements — Adjust the audio to help your hearing` / `Interaction and dexterity — Enhance or replace touch interaction` / `Advanced settings — Manage Direct access and other advanced settings` / **`Installed services — 5 services`** / `About Accessibility` / `Contact Us` | 逐字照抄三星 One UI 无障碍主菜单英文文案；其中 `Installed services 5 services` 的控件 `id` 仅为极简占位符 `this`，是诱导跳转 `ACTION_ACCESSIBILITY_SETTINGS` 的唯一真实机关。 |
| **冒充扩展插件应用名（双变体）** | 英语 | `QR-Code Scanner: Add-On` / `Document AI Text Recognizer: Add-On` | TeaBot 经典 **`: Add-On` 寄生后缀话术**——常由 Play 商店良性扫描器/PDF 阅读器（一阶段 Dropper）弹窗要求安装「OCR/识别附加组件」，规避 Android 13+ 受限设置或降低用户警惕。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **page-tagger 核心高置信视觉/文本规则（专杀「仿系统设置克隆页」）**：
   - 当**前台包名不属于系统设置**（`foreground_pkg != "com.android.settings"` 且非厂商系统设置包），而当前 UI 树中同时命中 **≥ 3 项系统无障碍原生菜单短语**（如 `Screen reader`、`Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Installed services`、`Downloaded apps`）时，直接打标 **`FAKE_SYSTEM_SETTINGS_CLONE`**（高危诱骗），即使后续拒权表现「优雅降级」也能在跳出前 100% 拦截。
2. **SG 静态图谱指纹**：
   - 家族级强锚点：`res/xml/asclllservizio.xml`（跨多代 TeaBot 持续复用）+ `canRetrieveWindowContent="true"` + `canPerformGestures="true"` + `android:description` 缺失；
   - 壳层结构异常：Manifest 声明的 `LAUNCHER` 与 `AccessibilityService` 类名在 `classes.dex` 中全部缺失，叠加 `BaseDexClassLoader` / `DexClassLoader` 动态加载及应用名含 `: Add-On` 后缀；
   - 签名/资产异常：海外英语应用却使用南京 NP Manager 千年有效期测试证书（`CN=np, L=南京, not_after=3020`）或混入毫不相干的 QQ 邮箱/HMS 配置文件。
3. **3B Agent 协同研判**：
   - 针对「拒权后优雅降级（`GRACEFUL_STAY_OR_DEGRADE`）」型高隐蔽样本，不可仅依赖拒权死循环判定；需将 **「仿系统设置页面 → 点击假条目直跳真 `ACTION_ACCESSIBILITY_SETTINGS` → 服务描述为空白且请求全屏手势注入」** 串联为完整证据链，在系统警告弹窗弹出前主动向用户发出强风险提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,007,368 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 767c218be4e7d2c99ee9c8b36128ac932d2dac0e3792ce638b804083f75e1096` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//TeaBot__767c218be4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,007,368 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,007,368 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
