---
sha256: 1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70
family: "BingoMod"
package: "p50f9cd20.pe806e63b.pe1a3069b"
app_name: "Sicurezza Dispositivo"
track: 高危权限诱导
source: MalwareBazaar / 本机真机动态UTG实测
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者安装伪装为意大利安全工具「Sicurezza Dispositivo（设备安全）」的 BingoMod APK 后，冷启动 0 步即被本地 HTML 单按钮强阻断页（要求点击 Prosegui 允许全部权限）逼迫进入无障碍设置，且真机拒权回退探针证实按返回键后 10 秒内仍锁死在诱导页。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\BingoMod__1faeeec490.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\BingoMod__1faeeec490"
sample_on_disk: true
platform: Android
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BingoMod假杀毒软件VNC盗转1.5万欧元后自动恢复出厂设置毁证木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BingoMod假杀毒软件VNC盗转1.5万欧元后自动恢复出厂设置毁证木马.md"
deception_subtype: android_accessibility_abuse
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] BingoMod / Sicurezza Dispositivo（`p50f9cd20.pe806e63b.pe1a3069b` · `1faeeec49012` · 动静合一真机 UTG 实测 × 单按钮阻断与拒权死锁实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[BingoMod__1faeeec490.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/BingoMod__1faeeec490.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BingoMod__1faeeec490.apk`)
> - 真机 UTG 与静态审计目录：[BingoMod__1faeeec490](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/BingoMod__1faeeec490) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BingoMod__1faeeec490`)

> **§4.4 界面诱骗一句话自检**：本样本经本机离线真机动态 UTG 跑测（`emulator-5556`，3 步即触发 `HOOK_A11Y_SETTINGS`）与静态代码审计双重实证：伪装意大利语杀毒工具 `Sicurezza Dispositivo` 冷启动 0 步即弹出本地 HTML 单按钮强迫页（原话 `"Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante \"Prosegui\" in basso per continuare."`），剥夺取消与跳过按钮，且在模拟用户按 Back 拒绝无障碍后仍持续死锁回退到同一强迫页；获权后借 `dispatchGesture` 自动勾选开关，盗转完成后远程恢复出厂设置毁证。

## 一、真机动态 UTG 与静态审计核心实测数据

| 实测维度 | 真机动态 + 静态审计结果（本地资产 `BingoMod__1faeeec490`） |
| :--- | :--- |
| **SHA-256（前 10 位索引）** | `1faeeec49012ef73...`（本地实测档案 `MB_023__1faeeec490`） |
| **包名 / 显示名** | `p50f9cd20.pe806e63b.pe1a3069b` / `Sicurezza Dispositivo`（意语“设备安全”） |
| **动态 UTG 触发步数** | **仅 3 步即捕获 `HOOK_A11Y_SETTINGS`**（`com.android.settings.Settings$AccessibilitySettingsActivity`），全图仅 5 个唯一节点 / 7 条有向边（极简零业务壳！） |
| **静态可见性与混淆** | 本地 `assets/index1.html`、`assets/indexloading.html`、`assets/loadingscreen.html` 明文可读；但 DEX 实施**控制流平坦化 + 字符串表运行时解密**（`pabd43f57$pcfbb0ac7$p7c2dd2fd.a(long)`），隐匿 `WebView.loadUrl` 与 `Intent action` |
| **无障碍与防卸载能力** | `retrieveWindow=True`、`performGestures=True`、`restricted_settings` 线索=`True`、`anti_removal` 线索=`True` |

## 二、真机实拍捕获的逐字诱骗原话与开发者泄密指纹

在真机运行及 **Back 拒权回退探针（+2.0s / +5.5s）** 中，真实采集到前台 Activity `p50f9cd20.pe806e63b.pe1a3069b.peb3e8c60` 渲染的逐字原话：

> **`AnroidRAA`**（页面顶部泄露的恶意木马内部代号拼写错误——本应为 `AndroidRAT`！）
> **`Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante "Prosegui" in basso per continuare.`**
> （直译：“为了正确启用本应用，必须允许全部权限。请点击下方的‘继续（Prosegui）’按钮以继续。”）
> **唯一交互控件**：底部单按钮 **`Prosegui`**（无“拒绝 / 暂不开启 / 跳过”按钮，呈现典型 `TRIG_COLD_START_BLOCK` 零退路阻断形态）。

## 三、端侧四阶段行为链（从无障碍自勾选到擦机毁证）

1. **假安全防护短信侧载**：以 `Sicurezza Dispositivo` 伪装成移动安全/防病毒软件经短信钓鱼投递。
2. **冷启动 0 步单按钮本地 HTML 阻断**：应用无任何扫描业务，直接渲染 `assets/index1.html`，要求用户必须点击 `Prosegui` 允许全部权限，即跳转至系统应用详情/无障碍设置页；用户若按返回键拒绝，仍被锁死在同一诱导页无法使用。
3. **无障碍手势自授权 + 假加载遮罩**：一旦获权，立刻用 `dispatchGesture` 自动勾选剩余权限并以 `performGlobalAction` 关闭设置界面，在前台叠加 `assets/loadingscreen.html` / `indexloading.html` 掩护后台实时 VNC 控屏盗转（单笔高达 1.5 万欧元）。
4. **盗刷后自动恢复出厂设置毁证**：得手后利用无障碍与设备管理权限进入系统设置自动触发恢复出厂设置，抹除全部日志与证据。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **动静互补的经典证明**：该样本对 DEX 做了控制流平坦化与字符串解密，纯静态难以直接抓出 `Intent action`；但一进入运行期，**仅 3 步 UTG 即完全暴露“冷启动 0 业务 + 本地 HTML 单按钮逼迫允许全部权限（`consentire tutti i permessi`）+ 直跳无障碍设置 + 拒权回退死锁”**，且页面居然直接泄露内部调试字样 `AnroidRAA`，`page-tagger` + 3B Agent 一档即可高置信拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 10,925,120 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//BingoMod__1faeeec490.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 10,925,120 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 10,925,120 字节），packer_hits 为空，AndroidManifest 声明 25 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 3 份。
<!-- CLAUDE_AUDIT_END -->
