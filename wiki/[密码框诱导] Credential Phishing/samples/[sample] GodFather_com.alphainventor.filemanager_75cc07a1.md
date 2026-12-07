---
sha256: 75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d
family: "GodFather"
package: "com.alphainventor.filemanager / com.motivities.grubroot"
app_name: "Şarkı Evreni (LRM不可见字符混淆) / 空标签Settings"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者安装应用名逐字插入不可见 LRM 方向符（U+200E）或直接留空伪装为「Ayarlar（设置）」的 GodFather 木马后，被诱导开启冒充 Viber 的全权无障碍服务并利用会话安装器绕受限设置，随后遭遇高仿银行覆盖层与锁屏/录屏劫持。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\75cc07a1af57d9d2\\\\75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\GodFather__75cc07a1af"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马.md"
deception_subtype: mobile_banking_overlay
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] GodFather 双在野样本（`com.alphainventor.filemanager` `75cc07a1` × `com.motivities.grubroot` `a6ed100a` · `U+200E` 不可见方向符混淆、空桌面标签与 `TYPE_ACCESSIBILITY_OVERLAY` 实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/75cc07a1af57d9d2/75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\75cc07a1af57d9d2\75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.apk`)
> - 加密归档包：[75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GodFather__75cc07a1af](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/GodFather__75cc07a1af) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__75cc07a1af`)

> **§4.4 界面诱骗一句话自检**：两份实测 `GodFather` 银行木马分别采用 **① 逐字插入不可见左到右方向控制符 `U+200E` + 不间断空格 `U+00A0`（`'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`）并借用正版文件管理器包名与 AOSP 测试密钥**、**② 桌面显示名留空（`app_name=""`）而内部弹窗冒充土耳其语 `Ayarlar（设置）` 与 `İzin Ver（允许）`** 两种高隐蔽伪装，诱导受害者开启全事件无障碍服务（`com.viber.voip.InputService`），随后利用 `TYPE_ACCESSIBILITY_OVERLAY` 无须额外悬浮窗权限即可在银行应用上方叠加高仿密码覆盖层并结合 `MediaProjection` 录屏盗刷。

## 一、双样本实测技术取证对照

| 维度 | 样本 1：`75cc07a1af57`（LRM 字符混淆 + 冒充 Viber 服务） | 样本 2：`a6ed100ae42e`（空桌面标签 + 土耳其语假设置） |
| :--- | :--- | :--- |
| **包名 / SDK** | `com.alphainventor.filemanager`（冒用知名文件管理器包名）/ `targetSdk=31` | `com.motivities.grubroot`（随机词组包名）/ `targetSdk=33` |
| **显示名混淆铁证** | **`'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`**（插入 9 个 `U+200E` LRM 控制符 + `U+00A0` 混淆“Şarkı Evreni”） | **`app_name = ''`**（空字符串隐藏桌面标签），但 `strings.xml` 中 `appname` 写为 **`Settings` / `tr: Ayarlar`**，`allow` 写为 **`İzin Ver`** |
| **签名证书** | **AOSP 公开测试密钥 `android@android.com`（`2008-04-15`）** | 随机英语词汇伪造证书 `CN=drolls, O=Bedlingtonshire, ST=trampage`（`2024-07-11`） |
| **无障碍服务名** | **`com.viber.voip.InputService`**（故意冒充正版 Viber 通讯软件类名！） | `com.motivities.grubroot.tatouays` |
| **DEX 实测交互 API** | **10 项全齐**：`dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`PackageInstaller$Session`、**`TYPE_ACCESSIBILITY_OVERLAY`** | 8 项核心 API（含 `dispatchGesture`、`KeyguardManager`、`PackageInstaller$Session`、**`TYPE_ACCESSIBILITY_OVERLAY`**） |

## 二、绕过传统悬浮窗权限的 `TYPE_ACCESSIBILITY_OVERLAY` 密码覆盖机制

两份实测样本的无障碍配置（`res/xml/serviceconfig.xml` & `res/xml/preferences.xml`）高度同源：
```xml
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="50"
    android:accessibilityFlags="0x00000001"
    android:canRetrieveWindowContent="true"
    android:canRequestEnhancedWebAccessibility="true"
    android:canPerformGestures="true" />
```
- **关键对抗点——`TYPE_ACCESSIBILITY_OVERLAY` 绕过 `SYSTEM_ALERT_WINDOW`**：传统银行木马必须单独诱导用户去设置里开启“显示在其他应用上层（悬浮窗）”权限；而 `GodFather` 拿到无障碍后直接调用窗口类型 **`TYPE_ACCESSIBILITY_OVERLAY`**，**无需再申请 `SYSTEM_ALERT_WINDOW` 权限**即可在正版银行、加密钱包（及后续 2025 虚拟化宿主版）上方直接叠放全屏假密码框与黑屏遮罩，大幅缩短了诱导步骤！

## 三、端侧检测智能体落地判据

- **Unicode 清洗升级（不仅清 `U+200B`，必清全部 `Cf` 类方向控制符）**：实测 `GodFather` 使用 **`U+200E`（LRM）**，与 `Mamont` 的 `U+200B`（ZWSP）同属 Unicode `Cf`（Format）类不可见字符；SG 与 `page-tagger` 文本归一化层须统一剥离全部 `unicodedata.category(ch) == 'Cf'` 字符并单独将“`Cf` 字符数 > 0 或 `app_name` 为空串”作为高危对抗特征。
- **监控 `TYPE_ACCESSIBILITY_OVERLAY` 敏感页覆写（HSDR）**：凡在金融/钱包/锁屏界面激活期间，由非系统无障碍服务创建 `TYPE_ACCESSIBILITY_OVERLAY` 窗口（特别是含输入框或全屏遮挡），立即触发一级覆盖层劫持阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 4,538,732 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//75cc07a1af57d9d2//75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 4,538,732 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 4,538,732 字节），packer_hits 为空，AndroidManifest 声明 24 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES, READ_CONTACTS, SYSTEM_ALERT_WINDOW, createVirtualDisplay。
<!-- CLAUDE_AUDIT_END -->
