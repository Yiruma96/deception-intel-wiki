---
title: "[sample] Svpeng 盗用 2200 字 Google 服务条款全文塞满无障碍标签挤出警告并 200ms 死循环强跳实测逆向（74cd5726）"
type: sample-analysis
category: 密码框诱导
family: Svpeng
platform: Android
sha256: 74cd5726209dee35f7284f27d08aa6265a54e7b338996db26f30140f92156494
package: yzl.nctvmzbwcbmjrzxpfibmjvptielpyasykfpprzz.rhiefdziwmvbmueyvbfcbbmehxbtzcutjjgmb
app_name: "Adobe Flash Player"
target_sdk: 22
date_analyzed: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md"
tags: [sample-analysis, Svpeng, Android, 密码框诱导, A1无障碍诱导, 盗用Google服务条款全文, 超长标签挤出警告, 200ms定时器死循环, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Svpeng__74cd572620.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Svpeng__74cd572620"
sample_on_disk: true
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Svpeng（`Adobe Flash Player` / `74cd5726`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Svpeng__74cd572620.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Svpeng__74cd572620.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Svpeng__74cd572620.apk`)
> - 真机 UTG 与静态审计目录：[Svpeng__74cd572620](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Svpeng__74cd572620) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Svpeng__74cd572620`)

> **核心归档结论**：本样本是卡巴斯基（Securelist）报告「移动银行木马新时代」中首创滥用无障碍自动点击窃取 Google/网银卡片凭据的 **Svpeng 全明文源码 + 真机动态 UTG 双模实测样板**。与常规木马绞尽脑汁撰写诱骗弹窗不同，本样本**全程零自建引导文案**，而是采用了极其狡猾的 **「整篇 Google 服务条款全文劫持服务标签（Label Flooding）+ 200ms 超高频定时器暴力重跳」** 策略：将长达 2,200 余字符的 Google 官方法律条款（`"The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway..."`）同时塞进无障碍服务的 `android:label` 与 `android:description`，在系统「已下载的服务」列表与确认弹窗中直接把真实风险提示与控件边界彻底淹没在看似官方的 Google 法律文本海洋中；配合冷启动自禁用桌面图标、冒充 `android.app.ServiceProvider / DialogWindow` 活动名、`sharedUserId="android.uid.guest"` 以及 **200ms 定时器无休止反拽（真机拒权 `+2.0s` 实证 `RELAUNCHED_A11Y_SETTINGS`）**，获权后自动点击授予全量权限并拉起银行/Google Play 窃卡覆盖层。

---

## 一、样本元数据与极端标签洪水伪装核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `74cd5726209dee35f7284f27d08aa6265a54e7b338996db26f30140f92156494` |
| **家族 / 公开溯源** | Svpeng（Securelist《A new era in mobile banking trojans》；MalRadar `MR_011`） |
| **包名 / 静态可见性** | `yzl.nctvmzbwcbmjrzxpfibmjvptielpyasykfpprzz.rhiefdziwmvbmueyvbfcbbmehxbtzcutjjgmb`（81 字符超长随机包名）/ **`clear`（全明文 DEX）** |
| **桌面显示名** | `Adobe Flash Player`（启动后即调用 `setComponentEnabledSetting` 自禁用图标） |
| **无障碍服务名与描述（同址超长洪水）** | `android:label` 与 `android:description` 均指向 `@string/accessibility_service_description`——即 **2,200+ 字符的整篇 Google 服务条款英文全文**！ |
| **底层组件名伪装** | Activity 标题直接冒充 Android 框架内部类：`android.app.ServiceProvider`、`android.app.DialogWindow`、`android.app.DialogActivityX`；另设 `sharedUserId="android.uid.guest"` 与多个 `excludeFromRecents + noHistory` 隐身组件 |
| **无障碍能力与权限** | `canRetrieveWindowContent=True`、全局通配监听；共现 `SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_SETTINGS` |

---

## 二、零引导页 + 200ms 暴力重跳 + Google 条款洪水全链路（静态 + 真机 UTG）

| 阶段 | 页面 / 组件 | 触发与对抗机理 |
| --- | --- | --- |
| **Step 1：旧版权限全套打包授权** | `ReviewPermissionsActivity`（真机 Step 1） | 以 `Adobe Flash Player` 名义一次性索要通话记录、联系人、文件媒体、电话与短信权限（`23` 节点、`251` 字符），诱导用户点 `Continue`。 |
| **Step 2：自隐身 + 200ms 定时器硬拽系统无障碍** | 无界面 LAUNCHER Activity + 后台 `Timer`（`200ms` 节拍）→ `Settings$AccessibilitySettingsActivity` | 冷启动不展示任何应用主界面或文字说明，禁用桌面图标后直接启动 **200ms 超高频定时器**，反复调用 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 将用户顶入系统无障碍列表。 |
| **Step 3：Google 服务条款全文淹没系统列表与风险弹窗** | `DOWNLOADED APPS` 列表项（真机 Back `+2.0s` 完整抓获 8 段 Google 条款） | 在系统「已下载应用」列表中，受害者看到的不是一个叫 Flash Player 的可疑条目，而是密密麻麻一整屏以 **`The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway, Mountain View, CA 94043`** 开头的官方条款，既借 Google 权威背书消解戒心，又用超长段落撑爆界面布局把安全提醒挤到屏幕之外。 |
| **Step 4：真机拒权死锁实证（`RELAUNCHED_A11Y_SETTINGS`）** | 按 Back 拒权后 `+2.0s` 采样 | 真机按 Back 模拟拒绝离开设置页后，200ms 定时器在 `+2.0s` 内立刻再次强制把系统拉回 `Settings$AccessibilitySettingsActivity`，完全不给用户回到桌面或卸载的喘息窗口。 |
| **Step 5：获权后自动点权、窃卡覆盖与勒索锁屏** | 无障碍事件自动点击分支 + 远端 WebView 覆盖层 | 一旦开关被拨开，无障碍服务自动点击系统弹窗确认按钮授予 `SYSTEM_ALERT_WINDOW` 与设备管理器权限，随后监测网银与 Google Play 界面弹出银行卡/CVC 密码覆盖层或全屏假执法勒索锁屏。 |

---

## 三、逐字文本劫持证据（Verbatim Legal-Text Flooding）

> **系统无障碍服务名及描述原文节选（真机实测 `DOWNLOADED APPS` 完整呈现）**：
> `The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway, Mountain View, CA 94043, United States. By using our Services, you are agreeing to these terms: Our Services are very diverse, so sometimes additional terms or product requirements (including age requirements) may apply... Don’t misuse our Services... Using our Services does not give you ownership of any intellectual property rights in our Services...`（全文横跨 8 个自然段逾 2,200 字符）

对比 **Lucy（35 重 `\n` 换行符视觉挤出）**，Svpeng 展示了另一条殊途同归的 **「合法权威长文洪水挤出（Authoritative Text Flooding）」** 路线：不塞空白字符，而是直接把大厂隐私条款/用户协议全文塞进服务标题栏，同时达到 **「物理挤出系统警告 + 权威心理伪装 + 欺骗朴素文本语义分类器（让分类器误判为正常法务文本）」** 三重效果！

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（两项零误报硬规则）**：
   - **服务标签超长异常**：任何 `AccessibilityService` 的 `android:label` 长度 **`> 64` 字符**（本样本达 `2,200+` 字符）或直接与 `android:description` 引用同一长段文本，100% 属恶意视觉挤出/权威洪水攻击，零误报判黑。
   - **系统框架命名冒用**：非系统签名 APK 的 Activity `android:label` 以 `android.app.` / `com.android.` 开头（如 `android.app.ServiceProvider`、`android.app.DialogWindow`），或包名长度 `> 70` 字符纯随机串，直接标定高危。
2. **HSDR 超高频强跳拦截**：
   - 监测后台 `Timer` / `Handler` 以 `< 1s` 周期（本样本低至 `200ms`）重复拉起 `ACTION_ACCESSIBILITY_SETTINGS` 的行为；连续 2 次触发 `RELAUNCHED_A11Y_SETTINGS` 即直接挂起该应用进程并阻止其再次启动系统设置。
3. **page-tagger 与 3B Agent 对抗语义洪水**：
   - 端侧文本分类模型切勿因为一段文本通篇出现 `Google Inc.`、`intellectual property rights`、`terms` 等高频良性法务词汇而降低风险分；当此类超长法务条款异常出现在 **系统无障碍服务列表项标题槽位** 且宿主为第三方随机包名时，应立即反转判定为 **「权威文本洪水伪装」**。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 272,868 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 74cd5726209dee35f7284f27d08aa6265a54e7b338996db26f30140f92156494` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Svpeng__74cd572620.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 272,868 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 272,868 字节），packer_hits 为空，AndroidManifest 声明 30 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS。
<!-- CLAUDE_AUDIT_END -->
