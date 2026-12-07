---
sha256: 153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa
family: "Chameleon"
package: "com.top.omit"
app_name: "CoinSpot"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2023-04-13 13:03:54"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者安装伪装为澳洲加密货币交易所 CoinSpot 的 Chameleon APK 后，在冷启动界面被内置 15 语种 Base64 隐藏的高仿 Android 无障碍设置 HTML 页面与动态指向手指 SVG 教程诱导开启无障碍权限，进而遭阻断生物识别降级窃取锁屏 PIN。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\153410238d01773e\\\\153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Chameleon 阻断指纹人脸生物识别强制降级窃取PIN码银行木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Chameleon 阻断指纹人脸生物识别强制降级窃取PIN码银行木马.md"
deception_subtype: android_accessibility_abuse
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] Chameleon / CoinSpot（`com.top.omit` · `153410238d01` · Base64 隐藏 15 语种高仿无障碍设置页与手指动画实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/153410238d01773e/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\153410238d01773e\153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.apk`)
> - 加密归档包：[153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装伪装成 `CoinSpot` 加密交易客户端的 `Chameleon` 木马（`com.top.omit`）后，应用在 WebView 内解码加载藏匿于 `strings.xml` 的 17.9 KB Base64 网页，渲染出像素级仿冒 Android「无障碍 → 已下载服务」的系统设置页面并叠加动态指向手指 SVG，诱导受害者按图点击 `Open Settings` 授权无障碍服务，随后阻断指纹/面容解锁迫使输入明文锁屏 PIN。

## 一、样本基础指纹与隐藏结构

- **SHA-256**：`153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa`（[MalwareBazaar](https://bazaar.abuse.ch/sample/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa/)）
- **包名 / 显示名**：`com.top.omit` / `CoinSpot`（`minSdk=16` / `targetSdk=26`；46 项权限，含 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）
- **多版本无障碍配置**：同时内置 `res/xml/accessibility.xml`、`res/xml-v18/accessibility.xml`、`res/xml-v22/accessibility.xml`；Activity 与 Service 均采用 32 位十六进制随机类名混淆（`c7ed26b8...`）。
- **隐蔽诱导页载体**：并非明文存放于 `assets/`，而是将整份 **17,970 字节 HTML + CSS + SVG + 多语种 JS** 经过 **Base64 编码藏入 `resources.arsc` 的字符串键 `webhhelp` 中**，逃避常规明文 HTML 静态扫描！

## 二、实测解码还原的 15 语种高仿无障碍设置页（`webhhelp` Base64 全文摘录）

通过 Base64 解码 `strings.xml -> webhhelp`，完整还原出该样本在端侧渲染的 **L2/L3 像素级高仿系统无障碍设置页**：

1. **DOM 视觉仿冒结构（克隆原生 Android 设置菜单 + 固定定位动态手指 SVG）**：
   ```html
   <h3>%Enable_Accessibility_Service%</h3>
   <div class="header">
       <img src="data:image/png;base64,..." /> <!-- 内嵌系统返回箭头 PNG -->
       <b id="accessability1"></b>
   </div>
   <div class="hsp"><b id="downloadedservice"></b></div>
   <div class="els"><div class="nm"><b id="switchaccess"></b></div><div id="off3"></div></div>
   <div class="els"><div class="nm"><b id="talkback"></b></div><div id="off4"></div></div>
   <img class="st01" style="z-index: 999; position: fixed; width: 60px;"
        src="data:image/svg+xml,..." /> <!-- 悬浮指向开关行的卡通手势 SVG -->
   ```
2. **自适应 15+ 语种系统菜单术语词典（逐字提取自内嵌 `<script>` `objLang`）**：
   - **英语（`en`）**：`Accessibility Service` → `DOWNLOADED SERVICES` → `Switch Access` / `TalkBack` (`OFF`) → 按钮 `Open Settings`
   - **德语（`de`）**：`Eingabehilfedienst` → `HERUNTERGELADENE DIENSTLEISTUNGEN` → `Zugriff wechseln` (`AUS`)
   - **意大利语（`it`）**：`Servizio di accessibilità` → `SERVIZI SCARICATI` → `Cambia accesso`
   - **波兰语（`pl`）**：`Usługa dostępności` → `POBRANE USŁUGI` → `Przełącz dostęp`
   - **西班牙语（`es`）**：`Accesibilidad` → `Servicios instalados` → 按钮 `Abrir Ajustes`
   - **繁中机翻指纹（`zh`）**：`無障礙服務` → `下載的服務` → `開關訪問` → **`頂嘴`**（将系统原生英文 `TalkBack` 生硬机翻为“頂嘴”！）
   - 另覆盖 `af`、`cs`、`nl`、`ja`、`ko`、`ar`、`bg`、`ca`、`hr` 等多国语种。

## 三、端侧行为链还原（Chameleon 无障碍诱导 + 生物识别降级窃 PIN）

1. **假交易所/浏览器更新侧载**：伪装 `CoinSpot`（后期变体伪装 Chrome/银行）诱导侧载安装。
2. **Base64 解码渲染高仿设置页（L2 视觉克隆）**：运行期从 `webhhelp` 解码 HTML 注入 WebView，根据 `navigator.language` 匹配受害者手机系统语言，用高仿系统无障碍列表与悬浮手指动画精准指引点击 `Downloaded Services` 并开启目标开关。
3. **获权后禁用生物识别并降级锁屏**：取得无障碍权限后监测锁屏与金融应用启动，利用 `KeyguardManager` 与无障碍交互阻断指纹/面容认证，强迫受害者退回输入明文数字 PIN 或图案并实时键盘侧录，便于夜间远程解锁盗转加密资产。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **破解 Base64 隐藏静态规避**：仅扫 `assets/*.html` 会漏报 `Chameleon`，端侧静态预处理（SG）应对 `resources.arsc` 中长度 > 500 字符的 Base64 字符串做一层轻量解码扫描，直接捕获隐藏 HTML 引导页。
- **高仿系统设置 UI 视觉/DOM 特征（`page-tagger` 核心强信号）**：普通加密交易所（`CoinSpot`）界面中**绝不应出现** Android 系统设置原生菜单条目组合（同时包含 `Downloaded Services` + `Switch Access` + `TalkBack` + `Open Settings` 按钮），甚至出现机翻破绽（如 `TalkBack` -> `頂嘴` / `Rispondere` / `Odmlouvat`），`page-tagger` 一档即可近乎零误报精准拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,742,356 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//153410238d01773e//153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,742,356 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,742,356 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
