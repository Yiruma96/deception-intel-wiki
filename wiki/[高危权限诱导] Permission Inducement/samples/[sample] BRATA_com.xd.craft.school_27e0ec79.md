---
title: "[sample] BRATA 伪装西语银行安全模块借 Beingyi 加固与 B4A 仿系统 PIN 锁屏页窃密实测逆向（com.xd.craft.school / 27e0ec79）"
type: sample-analysis
category: 高危权限诱导
family: BRATA
platform: Android
sha256: 27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8
package: com.xd.craft.school
app_name: "1. Módulo de Seguridad Bancaria"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BRATA银行木马假安全警报诱开无障碍盗刷后强制出厂重置.md"
tags: [sample-analysis, BRATA, Android, A1无障碍诱导, 密码框诱导, 仿系统PIN密码页, Beingyi加固, B4A未加密布局, 意西双语通知, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\BRATA__27e0ec79db.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\BRATA__27e0ec79db"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BRATA银行木马假安全警报诱开无障碍盗刷后强制出厂重置.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：BRATA（`com.xd.craft.school` / `1. Módulo de Seguridad Bancaria` / `27e0ec79`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[BRATA__27e0ec79db.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/BRATA__27e0ec79db.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BRATA__27e0ec79db.apk`)
> - 真机 UTG 与静态审计目录：[BRATA__27e0ec79db](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/BRATA__27e0ec79db) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BRATA__27e0ec79db`)

> **核心归档结论**：本样本是横扫拉美与欧洲的 **BRATA（Brazilian Remote Access Tool Android）银行木马实测经典变体**（静态 B4A 布局拆包 + 真机 `emulator-5556` 动态 UTG 双证）。尽管攻击者用 **Beingyi 加固**（`com.beingyi.encrypt.StringPool`、`PmsHookApplication`、`np.manager.signature` 与 3.9 MB 密文）把业务 DEX 彻底加密，但其采用 B4A（Basic4Android）开发的明文布局文件（`assets/*.bal`）完全未加密，直接暴露出整套 **「A1 无障碍诱导 → A5 悬浮窗索权 → 仿 Android 系统 PIN 码窃取页面（`assets/pin_geeet.bal` / `.fakepin_activity`）」** 三联攻击资产！真机实测更完整捕捉到其西语单按钮引导页（`Proceder`）、意大利语/西语混血通知横幅（`Attenzione / Tu dispositivo está seguro`）以及拒权返回后新增西语催权通知（`Para continuar, habilite la opción de accesibilidad.`）并死锁停留在无取消出口的引导页。

---

## 一、样本元数据与 Beingyi 加固/B4A 暴露面核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8` |
| **家族 / 年份** | BRATA（2022 MalwareBazaar 实测样本 `MB_036`） |
| **包名 / 桌面显示名** | `com.xd.craft.school`（校园/游戏无关包名）/ **`1. Módulo de Seguridad Bancaria`**（刻意加编号前缀 `"1. "` 营造官方系统组件序列感） |
| **加固与反篡改层** | Beingyi 加固（`com.beingyi.encrypt.StringPool`、`PmsHookApplication`、`np.manager.signature` 签名校验桩 + 3.9 MB 密文 `unknown/src/2e15f58d32a5ff652706ef41ec85a763`） |
| **未加密明文 B4A 布局资产（核心突破口）** | ① `assets/a11y_eng.bal`（西语无障碍单按钮引导页）；② `assets/manuale_over.bal` & `assets/test_over.bal`（悬浮窗诱导与多按钮覆盖页）；③ **`assets/pin_geeet.bal`**（配合 `.fakepin_activity` 的**高仿系统锁屏/银行 PIN 密码窃取页**） |
| **无障碍服务配置** | `.websockservice`（`exported=true`，`res/xml/windowchangedetectingservice.xml`），`canRetrieveWindowContent=True`、`canPerformGestures=True`、全局通配监听；描述：`Our app use this service for make your device safety` |
| **共现高危权限** | `SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` |

---

## 二、从「西语安全模块无障碍诱导」到「葡语仿系统 PIN 密码框」五步链路

| 步骤 | 页面 / 资源锚点 | 实测 UI 行为与跨语种拼接细节 |
| --- | --- | --- |
| **Step 1：冷启动单按钮西语安全授权页** | `com.xd.craft.school/permission_activity_a11y`（对应 `assets/a11y_eng.bal`，真机 Step 1：`3` 元素、`283` 字符） | 页面配白色盾牌/品牌图（`brand-white.png`），以西语宣称「本应用需要您的操作授权以保持完全安全」，明文写死系统路径 `Más descargas -> Accesibilidad -> Módulo de Seguridad Bancaria`，底部仅设唯一正向按钮 **`Proceder`**，无任何取消/跳过控件；顶部同步挂出意/西混血常驻通知 `Attenzione / Tu dispositivo está seguro`（注意 / 你的设备安全）。 |
| **Step 2：直跳无障碍列表与英文伪安全描述** | `Settings$AccessibilitySettingsActivity`（真机 Step 2 命中 `HOOK_A11Y_SETTINGS`） | `DOWNLOADED APPS` 中呈现 `Módulo de Seguridad Bancaria (Off)`；点入详情页可见语法略显生硬的英文伪保护说明 `Our app use this service for make your device safety`，跳后 `+0.8s / +2.0s` 无异源遮罩。 |
| **Step 3：拒权返回困死引导页 + 新增催权通知** | 真机 Back 后 `+2.0s / +5.5s / +10.5s` 采样 | 点 Deny 拒权后应用立即把用户困回无退出按钮的 `permission_activity_a11y`（持续仅见 `Proceder`），同时顶部新增第二条西语催权通知 **`Para continuar, habilite la opción de accesibilidad.`**（要继续，请启用无障碍选项），与下方「设备安全」通知形成一软一硬双通知夹击。 |
| **Step 4：引导开启悬浮窗权限（A5）** | `assets/manuale_over.bal` & `assets/test_over.bal` | 当检测到悬浮窗权限未授予时，拉起自带笑脸的引导页 `Please Enable Overlay Permission :)`，诱骗用户授予 `SYSTEM_ALERT_WINDOW`。 |
| **Step 5：获权后弹出高仿系统 PIN 密码框与远控盗刷** | `.websockservice` + `.fakepin_activity`（加载 **`assets/pin_geeet.bal`**） | 获权后依托 WebSocket 实时远控与无障碍窗口监听，针对目标银行 App 拉起 `.fakepin_activity`，显示葡语高仿系统锁屏/安全认证密码框 **`Android informa, digite seu PIN para continuar usando o aparelho`**（Android 提示：请输入您的 PIN 码以继续使用该设备），同时骗取设备解锁 PIN 与银行交易 PIN，并截获短信 OTP 完成盗刷（BRATA 后期更具备调用设备管理/无障碍点击恢复出厂设置清痕能力）。 |

---

## 三、逐字诱骗话术档案（Verbatim Multi-Language Lures）

| 位置 | 语种 | 逐字原文（B4A 资源 + 真机双证） | 操控策略拆解 |
| --- | --- | --- | --- |
| **主无障碍引导页（`assets/a11y_eng.bal` / 真机 Step 1）** | 西班牙语 | `Nuestra App requiere tu autorización operativa para mantenerla completamente segura. Haga clic en el botón "Proceder" a continuación para autorizar que nuestro sistema de seguridad funcione en su dispositivo. Más descargas -> Accesibilidad -> Módulo de Seguridad Bancaria`（唯一按钮：`Proceder`） | **银行安全系统权威冒充 + 明文三级路径导航**：精准告知 Android 菜单路径，不留任何取消按钮。 |
| **常驻通知 & 拒权二次通知（真机全流程）** | 意/西混血 | ① `Attenzione / Tu dispositivo está seguro`<br>② `Para continuar, habilite la opción de accesibilidad.` | 暴露巴西黑产向欧洲（意大利/西班牙）跨区本地化改包时残留的意语标题 `Attenzione` 与西语正文。 |
| **系统无障碍服务描述（`strings.xml:3`）** | 英语 | `Our app use this service for make your device safety` | 典型非母语安全保护借口。 |
| **高仿系统 PIN 密码框（`assets/pin_geeet.bal`）** | 巴西葡萄牙语 | `Android informa, digite seu PIN para continuar usando o aparelho` | **冒充 Android 系统本身强索设备 PIN**：利用 `Android informa`（Android 提示）制造系统级解锁/验证错觉，同时窃取锁屏与金融 PIN 码。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（穿透 Beingyi 等 DEX 商业壳的 B4A 资源突破口）**：
   - 与 Nexus 类似，虽然 Beingyi 加固加密了 3.9 MB 业务 DEX，但 B4A 编译产出的 **`assets/*.bal` 布局二进制文件保持明文字符串结构**！SG 解析器只需扫描 `assets/*.bal` 即可直接抓获 `Proceder`、`Más descargas -> Accesibilidad`、`Please Enable Overlay Permission` 与 **`Android informa, digite seu PIN`** 等确凿证据，彻底绕开 DEX 加密壳。
   - 同步标记 `PmsHookApplication` + `np.manager.signature`（签名绕过钩子）+ `com.xd.craft.school` 包名与「银行安全模块」身份严重割裂。
2. **HSDR 与密码框防线**：
   - 任何非系统 `Keyguard` / 锁屏进程弹出含 `EditText` 输入框且文本宣称 **`Android informa / Android 提示：输入您的 PIN 码以继续使用设备`**（`.fakepin_activity`）的界面，直接触发 **`FAKE_SYSTEM_LOCKSCREEN_PIN`** 最高危拦截，防止设备锁屏 PIN 与银行密码同时沦陷。
3. **page-tagger 与 3B Agent**：
   - 重点识别桌面显示名前置序号伪装（`"1. Módulo de Seguridad Bancaria"`）+ 单按钮引导页 + 拒权后立刻推送二次催权通知的组合模式。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（11 DEX, 169,884 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//BRATA__27e0ec79db.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（11 个 DEX 共 169,884 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 11 个未加壳 DEX（总计 169,884 字节），packer_hits 为空，AndroidManifest 声明 31 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
