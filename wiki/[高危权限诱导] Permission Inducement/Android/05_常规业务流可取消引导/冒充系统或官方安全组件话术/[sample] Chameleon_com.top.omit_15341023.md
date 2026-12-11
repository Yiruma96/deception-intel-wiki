# [sample] Chameleon 家族 `com.top.omit` 伪装 CoinSpot 藏匿 15 语种高仿无障碍设置页样本（`15341023`）

* **攻击类型**：高危权限诱导 / 银行与加密资产木马（Android 伪装加密交易所 App、Base64 隐藏多语种像素级高仿系统无障碍设置页与生物识别降级窃密）
* **活跃时间与地区**：2023 年 4 月 13 日 13:03:54（MalwareBazaar 首次捕获）· 伪装澳大利亚加密货币交易所 `CoinSpot`，内嵌引导页覆盖英语、德语、意大利语、波兰语、西班牙语、繁体中文、日语、韩语、阿拉伯语等 15 种以上语言地区；感染量与涉案金额未披露
* **涉事软件与样本**：
  * **伪装应用**：`CoinSpot`（澳大利亚加密货币交易客户端）
  * **包名**：`com.top.omit`（`minSdk=16` / `targetSdk=26`，Activity 与 Service 采用 32 位十六进制随机类名混淆如 `c7ed26b8...`）
  * **恶意家族**：`Chameleon`
  * **声明高危权限与组件**：共声明 35–46 项权限/组件特征，包含 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **SHA-256 哈希**：`153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Chameleon_153410238d01_153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Chameleon_153410238d01773e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒交易所侧载投递

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为澳大利亚加密货币交易所应用「`CoinSpot`」（后续同类变体亦伪装 Google Chrome 或银行客户端），诱导受害者侧载安装恶意 APK（`com.top.omit`）。
* **真实诱骗原话 / 界面文案**：原文未披露安装前分发页的具体引流文案，应用桌面名称伪装为「`CoinSpot`」。

#### 阶段 2：冷启动加载 Base64 隐藏的 15 语种高仿无障碍设置页

* **行为序列与强迫交互**：
  1. 应用启动后，从 `resources.arsc` / `strings.xml` 的字符串键 `webhhelp` 中读取并 Base64 解码一份 `17,970` 字节的完整 HTML/CSS/SVG/JS 网页，注入端内 WebView 渲染。
  2. 内嵌脚本根据 `navigator.language` 自动匹配受害者手机系统语言（覆盖英语、德语、意大利语、波兰语、西班牙语、繁体中文及 `af`、`cs`、`nl`、`ja`、`ko`、`ar`、`bg`、`ca`、`hr` 等 15 种以上语言），克隆出像素级高仿 Android 原生「无障碍 → 已下载的服务」系统设置界面（包含内嵌系统返回箭头 PNG 与 `Switch Access`、`TalkBack` 等真系统条目）。
  3. 恶意页面在固定定位层（`z-index: 999; position: fixed;`）叠加动态卡通指向手指 SVG 动画，精准指向目标开关位置，并通过底部「`Open Settings`」按钮诱导用户按图进入真实系统无障碍设置并授予 `AccessibilityService` 权限。
* **真实诱骗原话 / 界面文案**：

> **【包内 `webhhelp` Base64 解码还原的多语种高仿系统无障碍设置页文案（`objLang` 原文提取）】**
> * 英语（`en`）：`"Accessibility Service"` → `"DOWNLOADED SERVICES"` → `"Switch Access"` / `"TalkBack"`（状态 `"OFF"`）→ 引导按钮 `"Open Settings"`（开启无障碍服务 → 已下载的服务 → 开关控制 / TalkBack（关闭）→ 打开设置）
> * 德语（`de`）：`"Eingabehilfedienst"` → `"HERUNTERGELADENE DIENSTLEISTUNGEN"` → `"Zugriff wechseln"`（状态 `"AUS"`）（无障碍服务 → 已下载的服务 → 开关控制（关闭））
> * 意大利语（`it`）：`"Servizio di accessibilità"` → `"SERVIZI SCARICATI"` → `"Cambia accesso"`（无障碍服务 → 已下载的服务 → 开关控制）
> * 波兰语（`pl`）：`"Usługa dostępności"` → `"POBRANE USŁUGI"` → `"Przełącz dostęp"`（无障碍服务 → 已下载的服务 → 开关控制）
> * 西班牙语（`es`）：`"Accesibilidad"` → `"Servicios instalados"` → 引导按钮 `"Abrir Ajustes"`（无障碍 → 已安装的服务 → 打开设置）
> * 繁体中文（`zh`，存在直译错漏）：`"無障礙服務"` → `"下載的服務"` → `"開關訪問"` → `"頂嘴"`（将系统原生英文 `"TalkBack"` 生硬直译为 `"頂嘴"`）

![阶段 2 实景（同行为序列参考图）：此为同类安全告警前置诱导至无障碍授权页面的 8 步 UTG 流转参照（样本 `282a4dcdc285` `DR.SECURITY`，展示风险提示、授权失败与 `ENABLE NOW` 跳转无障碍对话框路径，用以对照说明此类恶意应用诱导开启无障碍的典型交互流转）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：阻断生物识别认证与降级窃取锁屏 PIN

* **行为序列与强迫交互**：
  1. 受害者一旦授予无障碍权限，木马即获得全局界面读取与交互能力，同时可借助 `BIND_DEVICE_ADMIN` 维持设备管理员防卸载能力，并利用 `SYSTEM_ALERT_WINDOW` 叠加遮罩。
  2. 木马监测锁屏状态与目标金融/交易所应用启动，调用 `KeyguardManager` 与无障碍交互主动阻断指纹、面容等生物识别认证流程，强迫受害者退回输入明文数字 PIN 码或解锁图案。
  3. 无障碍服务实时侧录受害者输入的明文锁屏凭据及应用密码，同时依托 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 拦截或转发短信验证码，为攻击者在夜间远程解锁设备并盗转加密资产提供条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段阻断生物识别时屏幕弹窗的具体提示文字。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与 32 位随机混淆命名**：本地 ZIP/AXML/DEX 取证确认 APK 仅含 1 个未加壳 `classes.dex`（`1,742,356` 字节），无商用加壳特征；Activity 与 Service 均采用 32 位十六进制随机类名混淆（如 `c7ed26b8...`）。
* **多版本无障碍配置**：同时内置 `res/xml/accessibility.xml`、`res/xml-v18/accessibility.xml`、`res/xml-v22/accessibility.xml` 以适配不同 Android 系统版本。
* **Base64 藏匿 HTML 引导页规避资产扫描**：未将诱导网页明文放于 `assets/` 常规路径（包内另含 4 份 HTML/JS 资产），而是将 `17,970` 字节的完整 HTML + CSS + SVG + 多语种 JS 脚本经 Base64 编码后藏匿于 `resources.arsc`（`strings.xml`）的 `webhhelp` 键中，以此躲避针对 `assets/*.html` 的常规静态特征检索。
* **高仿系统无障碍设置页核心 DOM 结构（`webhhelp` Base64 解码实提）**：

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

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（`15341023`）](https://bazaar.abuse.ch/sample/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa)
* **真实下载样本**：
  * MalwareBazaar：[`153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa`](https://bazaar.abuse.ch/sample/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa)
  * SHA-256：`153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Chameleon_153410238d01_153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Chameleon_153410238d01773e.apk`
