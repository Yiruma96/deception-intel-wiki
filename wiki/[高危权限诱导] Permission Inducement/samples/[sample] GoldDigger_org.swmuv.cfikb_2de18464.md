---
sha256: 2de18464e34b76e99c2a256410f62d50f80a16a7031215e38c13d0b5a4d6235b
family: "GoldDigger"
package: "org.swmuv.cfikb"
app_name: "Avianca"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者被高仿哥伦比亚 Avianca 航空应用诱导侧载安装后，在无障碍设置页被极简伪装标签「Avianca」与伪声明辅助工具（isAccessibilityTool=true）误导授权，随后遭全屏窗口读取、增强网页无障碍劫持与远程自动点击盗刷。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2de18464e34be525\\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip"
sample_on_disk: true
---

# [深度样本剖析] GoldDigger / Avianca（`org.swmuv.cfikb` · `2de18464e34b` · 路径穿越 XML 混淆与跨区华语黑产痕迹实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2de18464e34be525/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2de18464e34be525\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk`)
> - 加密归档包：[2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者侧载伪装为拉美知名航司 `Avianca` 的 `GoldDigger` APK（`org.swmuv.cfikb`）后，应用借极简无障碍标签 `"Avianca"` 配合伪声明 `isAccessibilityTool="true"` 诱导开启无障碍权限，进而在受害者登录网银与支付应用时通过 `canRetrieveWindowContent` 与 `canRequestEnhancedWebAccessibility` 窃取凭据并自动操作。

## 一、基础身份与反分析路径混淆手法

- **SHA-256**：`2de18464e34b76e99c2a256410f62d50f80a16a7031215e38c13d0b5a4d6235b`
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
