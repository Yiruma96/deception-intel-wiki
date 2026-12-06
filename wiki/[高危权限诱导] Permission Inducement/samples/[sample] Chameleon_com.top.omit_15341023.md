---
sha256: 153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa
family: "Chameleon"
package: "com.top.omit"
app_name: "CoinSpot"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2023-04-13 13:03:54"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者安装伪装为澳洲加密货币交易所 CoinSpot 的 Chameleon APK 后，在冷启动界面被内置 15 语种 Base64 隐藏的高仿 Android 无障碍设置 HTML 页面与动态指向手指 SVG 教程诱导开启无障碍权限，进而遭阻断生物识别降级窃取锁屏 PIN。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\153410238d01773e\\153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip"
sample_on_disk: true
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
