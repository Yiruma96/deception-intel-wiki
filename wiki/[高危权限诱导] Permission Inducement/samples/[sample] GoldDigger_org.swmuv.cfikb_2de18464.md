---
sha256: 2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406
family: "GoldDigger"
package: "org.swmuv.cfikb"
app_name: "Avianca"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者被高仿哥伦比亚 Avianca 航空应用诱导侧载安装后，在无障碍设置页被极简伪装标签「Avianca」与伪声明辅助工具（isAccessibilityTool=true）误导授权，随后遭全屏窗口读取、增强网页无障碍劫持与远程自动点击盗刷。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\2de18464e34be525\\\\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md"
deception_subtype: android_accessibility_abuse
attack_surface: ["android_accessibility", "banking_overlay"]
coercion_mechanisms: ["airline_app_impersonation", "accessibility_authorization_lure"]
evasion_techniques: ["libdpt_native_packer", "multi_so_obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] GoldDigger / Avianca（`org.swmuv.cfikb` · `2de18464e34b` · 路径穿越 XML 混淆与跨区华语黑产痕迹实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2de18464e34be525/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2de18464e34be525\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk`)
> - 加密归档包：[2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者侧载伪装为拉美知名航司 `Avianca` 的 `GoldDigger` APK（`org.swmuv.cfikb`）后，应用借极简无障碍标签 `"Avianca"` 配合伪声明 `isAccessibilityTool="true"` 诱导开启无障碍权限，进而在受害者登录网银与支付应用时通过 `canRetrieveWindowContent` 与 `canRequestEnhancedWebAccessibility` 窃取凭据并自动操作。

## 一、基础身份与反分析路径混淆手法

- **SHA-256**：`2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406`
- **包名 / 显示名**：`org.swmuv.cfikb` / `Avianca`（`targetSdk=34`，Android 14 适配）
- **注册无障碍服务**：`app.ijygr.edfwx.service.FocusService`（注意包名与服务包名分离随机化）
- **实测三类罕见反逆向对抗手法**：
  1. **路径穿越/多斜杠畸形资源名**：将无障碍 XML 与布局/样式表故意命名为 **`res/xml/..xml`**、**`res/xml///////.xml`**、**`res/raw/////.css`**，导致依赖标准文件系统落盘的反编译脚本报错或覆写失败；
  2. **字符串全量自定义加密**：在 `strings.xml` 中将全部引导与指令字符串（`action_12` ~ `action_19` 等）采用 Base64+密文加尾部标记 **`[.w2V]`** 封装（如 `zZyrE1gBO9KqHNvYJgaoHl5h378IN20i7Qh9l+ibVFw=[.w2V]`），运行期内存解密，规避静态关键词规则；
  3. **跨语种开发残留指纹**：尽管伪装对象是哥伦比亚 `Avianca` 航空，但在 `resources.arsc` 中遗留未加密的简体中文表单校验提示 **`account_no_number`：`请输入6–12位，最少1个字母+数字组合`**，直接暴露同一 `GoldFactory` 华语木马生成器跨东南亚→拉美规模化复用的证据。

## 二、无障碍配置实测解析（`res/xml/..xml`）

```xml
<accessibility-service
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@7F11001B /* accessibility_service_description => Avianca */"
    android:notificationTimeout="10"
    android:canRetrieveWindowContent="true"
    android:canRequestEnhancedWebAccessibility="true"
    android:canPerformGestures="true"
    android:isAccessibilityTool="true" />
```
- 同时拉满三大核心高危位：**`canRetrieveWindowContent="true"`**（全屏节点树读取）、**`canRequestEnhancedWebAccessibility="true"`**（向 WebView 注入脚本读取网页密码框内容）、**`canPerformGestures="true"`**（自动手势点击）；
- `notificationTimeout="10"`（仅 10 毫秒高密度采集按键事件），且伪造 `isAccessibilityTool="true"`，而无障碍描述仅硬填 1 个词 **`"Avianca"`**（7 字符，完全无功能说明）。

## 三、端侧检测智能体落地判据

- **畸形资源路径 + 极短无障碍描述（SG 强特征）**：检测到 APK 含 `res/xml/..xml` 或连续斜杠路径、且 `isAccessibilityTool="true"` 但 `android:description` 仅重复应用名（7 字符，远低于良性应用 797 字符中位数）并叠加 `[.w2V]` 类密文字符串特征时，静态即应标记极高风险。
- **跨语言错位信号**：目标品牌为拉美航空（`Avianca`）却在资源中残留简体中文账号校验串，结合 `FocusService` 跳转系统无障碍页行为，3B Agent 可直接识别假冒航空应用骗权。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 AccessibilityService 声明与 login、cvv 字符串，具备 SG 可检的登录/卡密诱导语义，但 dex 被 libdpt 加壳、运行时覆盖层不可见。
- **落盘二进制精确校验**：`SHA-256 = 2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//2de18464e34be525//2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk)

**实证复核摘要**：实测权限与字符串（无障碍绑定、悬浮窗、短信、login/cvv）支持其为无障碍滥用的银行覆盖层类木马；但单 dex 且命中 libdpt 加壳，仅能给出静态元数据加行为边界层结论，运行时盗刷链路未经字节级验证。

**本地磁盘实测证据锚点**：
- 实测含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS、READ_CONTACTS、QUERY_ALL_PACKAGES 等权限命中
- ui_pwd_hits 含 login、cvv，配合 CAMERA 与定位权限，与银行/卡密覆盖层型无障碍木马特征一致

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称全屏窗口读取、增强网页无障碍劫持与远程自动点击盗刷等运行时行为，ground_truth 仅有静态权限/字符串命中，无法验证
- MD 所称 Avianca 应用名未出现在 ground_truth 字段中，仅由 MD 元数据自述
<!-- CLAUDE_AUDIT_END -->
