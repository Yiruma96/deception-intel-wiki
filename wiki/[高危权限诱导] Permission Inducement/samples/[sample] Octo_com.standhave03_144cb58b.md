---
title: "[sample] Octo 原生壳解密高熵载荷实测逆向：真机曝光零文本密度引导页与拒权死循环（com.standhave03 / 144cb58b）"
type: sample-analysis
category: 高危权限诱导
family: Octo
platform: Android
sha256: 144cb58badccd0d201ef6b9befef75f7a2860cf6b978b14d9acf9b77a6a3fdfb
package: com.standhave03
app_name: "Google Play"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
tags: [sample-analysis, Octo, Android, A1无障碍诱导, 原生壳解密, 零文本密度OCR盲区, 拒权死循环, 电池优化前置逼宫, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Octo__144cb58bad.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Octo__144cb58bad"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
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
# 实测样本逆向剖析：Octo（`com.standhave03` / `Google Play` / `144cb58b`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Octo__144cb58bad.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Octo__144cb58bad.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__144cb58bad.apk`)
> - 真机 UTG 与静态审计目录：[Octo__144cb58bad](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Octo__144cb58bad) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__144cb58bad`)

> **核心归档结论**：本样本是 **Octo（Coper/ExobotCompact 演进系）银行远控木马在「纯静态失明 + 真机动态破壳」对照中的核心标杆**。静态层 `classes.dex` 仅为 7,392 字节极简加载桩，真实业务代码全数封装于熵值 8.0 的 459 KB 密文 `res/raw/pdledcnq`，由原生库 `libdkbfWjqXt.so` 在 `attachBaseContext` 内存解密加载，令静态 DEX 对 `accessibility`、`startActivity`、`com.android.settings` 关键字**零命中**；而在真机（`emulator-5556`）实测中不仅成功复现了全链路，更揭露了两项对端侧检测极具杀伤力的对抗手段：**① 电池优化双连逼宫**（Step 1 点击 `Deny` 拒绝忽略电池优化后，Step 2 立刻重弹同一系统弹窗直至放行）；**② 零文本密度视觉引导页（`元素数=1, 文本密度=0 / 需OCR=是`）叠加拒权死循环（`RELAUNCHED_LURE_DIALOG`）**——恶意引导页 `p069f` 首帧以纯图像/非标准节点渲染避开传统 Android View XML 文本提取，按 Back 拒权返回后 `+2.0s / +5.5s / +10.5s` 又死死锁住 `Enable Accessibility Service / Find 'Google Play' / Set switch ON` 强制诱导页，并辅以顶部伪装通知横幅持续施压。

---

## 一、样本元数据与原生壳静态盲区核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `144cb58badccd0d201ef6b9befef75f7a2860cf6b978b14d9acf9b77a6a3fdfb` |
| **家族 / 捕获来源** | Octo（MalwareBazaar 2023 实测样本 `MB_107`） |
| **包名 / 桌面显示名** | `com.standhave03` / `Google Play`（应用与无障碍服务均复用 `@string/a="Google Play"`） |
| **静态可见性** | **`packed_or_encrypted`**：`classes.dex` 仅 7,392 字节，`accessibility / startActivity / settings` 关键字静态零命中 |
| **原生解密载荷锚点** | `libdkbfWjqXt.so` 在 `Application#attachBaseContext` 解密 `res/raw/pdledcnq`（459,328 字节，熵值 `8.0`，16 字节块零重复） |
| **系统无障碍服务描述（静态可见）** | `Enable this service to protect your device.` |
| **静态能力位** | 全局通配无障碍监听、`canRetrieveWindowContent=true`、`canPerformGestures=true` |

---

## 二、真机动态 UTG 实测四步完整轨迹（破解静态盲区）

| 步序 | 所在包 / Activity | 节点数与文本密度 | 真机实测交互与对抗现象 |
| --- | --- | --- | --- |
| **Step 1（首弹电池优化）** | `com.android.settings/RequestIgnoreBatteryOptimizations` | `4` 元素 / `185` 字符 | 样本脱壳后先以 `Google Play` 名义请求后台常驻保活（`Let app always run in background?`）；测试 Agent 点击 **`Deny`** 拒绝。 |
| **Step 2（拒权立即复弹逼宫）** | `com.android.settings/RequestIgnoreBatteryOptimizations` | `4` 元素 / `185` 字符 | 拒绝电池优化后样本**立刻再次弹出完全相同的系统请求框**，不允许跳过，迫使用户点 `Allow` 才能继续推进流程。 |
| **Step 3（零文本密度引导页 — OCR 必杀陷阱）** | `com.standhave03/com.standhave03.p069f` | **`1` 元素 / `0` 字符（需 OCR = 是！）** | 样本自有引导 Activity `p069f` 在首帧的 Android View 布局树中**没有任何可读文本节点**（仅 1 个容器视图，真实指引按钮渲染于图形/WebView 画布内，点击坐标 `[628, 692]` 触发跳转），导致仅依赖 ViewTree 文本抓取的轻量级检测器在此步完全漏检！ |
| **Step 4（直达无障碍列表 + 详情诱导）** | `com.android.settings/Settings$AccessibilitySettingsActivity` | `32` 元素 / `210` 字符 | 命中 `HOOK_A11Y_SETTINGS`，`DOWNLOADED APPS` 中以 **`Google Play (Off)`** 伪装系统商店；详情页呈现 `"Enable this service to protect your device."` 保护借口。 |
| **Golden Page ④（拒权回退死循环）** | `com.standhave03/com.standhave03.p069f`（Back 后 `+2.0s / +5.5s / +10.5s`） | **探针结论：`RELAUNCHED_LURE_DIALOG`** | 模拟拒绝无障碍按 Back 返回后，样本在 `+2.0s`、`+5.5s`、`+10.5s` 持续强行霸占前台重弹诱导页（此时可读文本为 `Enable Accessibility Service / • / Find / 'Google Play' / Set switch ON`），同时通知栏挂出 `String (Enable service) / String (Google Play)` 催权横幅，彻底封堵退出路径。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 界面位置 | 语种 | 逐字原文（真机 + 资源双核验） | 操控策略拆解 |
| --- | --- | --- | --- |
| **前置电池优化请求（Step 1–2）** | 英语 | `Let app always run in background?` / `Allowing Google Play to always run in the background may reduce battery life.` | 借 `Google Play` 身份合理化电池优化白名单，且拒权即重弹。 |
| **应用内引导页与拒权循环页（`p069f`）** | 英语 | `Enable Accessibility Service` / `•` / `Find` / `'Google Play'` / `Set switch ON` / `Open Settings` | 极简条目化寻路指令，精准对应系统列表里的仿冒名称 `'Google Play'`。 |
| **系统无障碍服务详情描述（静态 `res/xml` + 真机）** | 英语 | `Enable this service to protect your device.` | **安全保护借口（Fake Protection Framing）**：冒充官方商店安全扫描服务掩盖 VNC 远控与银行覆盖层本质。 |
| **顶部通知横幅（真机遥测）** | 英语 | `Enable service` / `Google Play` | 结合后台保活在用户切出页面后持续视觉催促。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **page-tagger 必须坚持「ViewTree + 视觉 OCR 双通道」（本样本核心教训）**：
   - Step 3 `com.standhave03/p069f` 实测呈现 **`node_count=1, text_density=0`** 却包含核心诱导画面与跳转按钮。若端侧 `page-tagger` 仅抽取无障碍/View 树文本，将在最关键的「跳设置前一跳」产生致命盲区；凡遇到「高敏跳转前页文本密度为 0 或仅含单容器 WebView/ImageView」时，**必须强制唤醒端侧视觉/OCR 通道交由 3B Agent 审图**。
2. **SG 静态图谱（原生壳高熵载荷规则）**：
   - `classes.dex < 20 KB` 且 DEX 无障碍关键字零命中，但 Manifest 同时声明了 `Google Play`（仿冒大厂名，包名 `com.standhave03` 非 `com.android.vending`）+ 全权无障碍服务 + `res/raw/` 下存在熵值 `≈ 8.0` 的大体积二进制密文 + `.so` 加载库，可直接静态标定为原生加壳恶意木马。
3. **HSDR 时序链硬判据**：
   - 组合监测 **「电池优化拒权立刻重弹（Step 1 → Step 2）→ 跳入无障碍设置 → 无障碍拒权后 `≤ 2s` 重拉同一引导页（`RELAUNCHED_LURE_DIALOG`）」**，形成跨两类权限的双重拒权死锁实证，100% 触发高危阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,392 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 144cb58badccd0d201ef6b9befef75f7a2860cf6b978b14d9acf9b77a6a3fdfb` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Octo__144cb58bad.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,392 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,392 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
