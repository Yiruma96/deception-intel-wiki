---
title: "[sample] AbereBot 冷启动反代理与零铺垫裸跳系统无障碍叠加双 Toast 催权实测逆向（com.example.autoclicker / b27e363d）"
type: sample-analysis
category: 高危权限诱导
family: AbereBot
platform: Android
sha256: b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9
package: com.example.autoclicker
app_name: "Flash Player"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] AbereBot演进变种Escobar伪装知名防毒软件诱导开启无障碍与设备管理器窃取双因素验证码.md"
tags: [sample-analysis, AbereBot, Escobar, Android, A1无障碍诱导, L0冷启动裸跳, 双Toast催权, 反代理检测, 自动点击ALLOW, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\AbereBot__b27e363d23.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\AbereBot__b27e363d23"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] AbereBot演进变种Escobar伪装知名防毒软件诱导开启无障碍与设备管理器窃取双因素验证码.md"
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
# 实测样本逆向剖析：AbereBot（`com.example.autoclicker` / `Flash Player` / `b27e363d`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[AbereBot__b27e363d23.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/AbereBot__b27e363d23.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\AbereBot__b27e363d23.apk`)
> - 真机 UTG 与静态审计目录：[AbereBot__b27e363d23](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/AbereBot__b27e363d23) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\AbereBot__b27e363d23`)

> **核心归档结论**：本样本是 AbereBot（Escobar 前身）家族全明文可逆向（`clear`）的 **L0 零铺垫冷启动裸跳** 经典教科书样本（静态源码全审计 + 真机 `emulator-5556` UTG 双核验）。应用借无关占位包名 `com.example.autoclicker` 伪装成 `Flash Player`，冷启动 `MainActivity#onCreate` 首先检测 `http.proxyHost / http.proxyPort` 执行反分析自杀（命中代理立即 `finishAndRemoveTask()`），随即**跳过一切应用内说明页与弹窗**，在检测到无障碍未开启的瞬间直接 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 将受害者裸甩至系统无障碍总列表，并连续弹出两条系统级 Toast（`"Please enable Flash Player!"`）覆盖催权；获权后立即自动点击系统权限框的 `ALLOW` 按钮，从远端下载地区化银行 HTML 注入包（`.injections/`）实施登录凭据覆盖层盗窃，并借无障碍拦截卸载界面。

---

## 一、样本元数据与静态身份核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9` |
| **家族 / 年份** | AbereBot（Escobar 演进前体，MalwareBazaar 2022 实测样本） |
| **包名 / 桌面显示名** | `com.example.autoclicker` / `Flash Player` |
| **静态可见性** | **`clear`（无加壳、无加密二阶段 DEX，完整申请路径与自动点击逻辑明文可读）** |
| **无障碍服务类名** | `com.example.autoclicker.AccessibilityService` |
| **系统无障碍服务名 / 描述** | `Flash Player` / `Please allow the app to make it working right.`（`res/xml/accessibility_service_config.xml` + `strings.xml#L30-L31`） |
| **伪造配置锚点** | `android:settingsActivity="com.example.android.accessibility.ServiceSettingsActivity"`（指向根本不存在的官方示例类名） |
| **无障碍能力位** | `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`、监听范围：全局通配 |
| **共现高危权限** | `READ_CONTACTS`、`RECEIVE_SMS`（核心窃密权限全部由无障碍获权后自动点击 `ALLOW` 获取） |

---

## 二、L0 零铺垫冷启动裸跳全链路（静态源码 + 真机动态 UTG）

| 步骤 | 页面 / 组件 | 触发机制与源码锚点 | 实测界面与行为细节 |
| --- | --- | --- | --- |
| **Step 1：反代理沙箱逃逸** | `com.example.autoclicker.MainActivity#onCreate`（无布局内容） | 进程启动即读取 `System.getProperty("http.proxyHost")` 与 `"http.proxyPort"` | 若检测到分析代理环境，立即调用 `finishAndRemoveTask()` 静默销毁任务，彻底不触发后续无障碍诱导链路。 |
| **Step 2：0 步强阻断裸跳系统设置** | `MainActivity#onCreate` → `com.android.settings/Settings$AccessibilitySettingsActivity`（真机 Step 1 直接命中 `HOOK_A11Y_SETTINGS`） | 读取 `Settings.Secure.enabled_accessibility_services` 校验自身组件；未命中则**零铺垫、零取消按钮**直接 `startActivity(Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。 | 真机实测仅用 **1 步（Entry → Settings）** 即直达无障碍列表，`DOWNLOADED APPS` 下显示 `Flash Player (Off)`，跳后 `+0.8s / +2.0s` 无异源遮罩窗。 |
| **Step 3：双连发系统 Toast 跨页催权** | 系统级 Toast（紧随跳转语句连续触发两次） | `"Please enable " + getString(0x7f0e001c) + "!"` | 受害者已被强制切换至系统设置页时，屏幕下方连续浮现两次 `"Please enable Flash Player!"` 提示条，无关闭按钮，直接引导其寻找并点击 `Flash Player`。 |
| **Step 4：模糊功能描述掩盖真实权限** | 系统无障碍服务详情页与全权警告弹窗 | `res/xml/accessibility_service_config.xml` 引用模糊描述 `Please allow the app to make it working right.` | 刻意不提任何读屏、自动化或短信读取用途，将高危系统控制权轻描淡写为「让应用正常运行」。 |
| **Step 5：拒权回退与每小时定时复活** | `MainActivity#onCreate` + `AlarmReceiver`（每小时触发） | 真机单次按 Back 拒权后 `+2.0s / +10.5s` 返回空布局 `MainActivity`（`GRACEFUL_STAY_OR_DEGRADE`）；但只要用户重新点开应用或触发 `AlarmReceiver` 周期唤醒，立即再次裸跳设置并双发 Toast，不存在降级/跳过模式。 | 获权瞬间 `AccessibilityService#onServiceConnected` 反向拉起 `MainActivity`，随后遍历系统权限框自动点击混淆资源 ID 对应的 `ALLOW` 按钮，下载远端 `<locale>.zip` 银行钓鱼 HTML 至 `.injections/` 目录并拦截卸载路径。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 载体位置 | 语种 | 逐字原文 | 操控机制拆解 |
| --- | --- | --- | --- |
| **跳转后双连发系统 Toast（源码明文拼接）** | 英语 | `Please enable Flash Player!` | **跨界面指令伴随**：利用 Toast 不受前后台切换影响的特性，把恶意应用内的催权指令直接投射到系统 `Settings` 画面之上。 |
| **系统无障碍服务描述（`strings.xml#L30-L31`）** | 英语 | `Please allow the app to make it working right.` | **极度模糊的功能必要性借口（Vague Necessity Framing）**：用「让软件正常工作」掩盖完全控制屏幕与自动点击的高危本质。 |
| **桌面与系统列表伪装品牌** | 英语 | `Flash Player`（实为已淘汰的 Adobe 品牌，包名却为 `com.example.autoclicker`） | 典型「旧工具/播放器组件」伪装，配合空白主界面让人误以为必须先开启组件权限才能播放内容。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（L0 零铺垫裸跳指纹）**：
   - `MainActivity#onCreate` 未调用 `setContentView`（无任何合法业务主界面），却直接串联 **`Settings.Secure.enabled_accessibility_services` 检测 → `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` → `Toast.makeText` 连发**，且存在 `http.proxyHost` 反代理自杀分支与伪造的 `com.example.android.accessibility.ServiceSettingsActivity`，构成极高置信度的静态恶意模式。
2. **HSDR 高敏行为识别**：
   - **1 步冷启动直跳阈值**：普通无障碍辅助工具在首次启动时均有清晰的功能引导、隐私协议与同意入口；凡冷启动后 **0 次用户点击、`< 1.5s` 内即裸跳 `ACTION_ACCESSIBILITY_SETTINGS`** 并伴随宿主进程向系统设置页投射 Toast 催权的，直接触发 **`TRIG_COLD_START_BLOCK`** 拦截。
3. **page-tagger 与 3B Agent 研判规则**：
   - 针对模糊话术 **`"Please allow the app to make it working right."`** 这类「无具体无障碍辅助场景、仅泛称『为了让应用正常工作』」的 `android:description`，结合其品牌（`Flash Player`）与包名（`com.example.autoclicker`）严重错配，3B Agent 在系统全权控制确认框阶段即给出明确高危阻断建议。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,616,384 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//AbereBot__b27e363d23.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,616,384 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,616,384 字节），packer_hits 为空，AndroidManifest 声明 9 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
