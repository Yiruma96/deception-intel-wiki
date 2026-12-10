# [sample] GoldDigger（org.swmuv.cfikb / 2de18464）仿冒哥伦比亚 Avianca 航空与路径穿越 XML 混淆木马样本剖析

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（仿冒知名航司侧载 + 畸形路径 XML 反逆向 + 伪声明辅助工具诱开全权无障碍 + 银行覆盖层窃密）
* **活跃时间与地区**：2024 年在野捕获（MalwareBazaar 收录；本机分析日期 2026-12-06）· 仿冒目标为哥伦比亚 `Avianca` 航空并面向拉美地区扩散，资源文件同时残留简体中文表单校验提示，具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `Avianca`（包名 `org.swmuv.cfikb`，`targetSdk=34`，适配 Android 14）；家族 `GoldDigger`（`GoldFactory` 衍生生成器体系）；无障碍服务类 `app.ijygr.edfwx.service.FocusService`（配置文件 `res/xml/..xml`，服务描述显示名 `Avianca`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`CAMERA` 及定位权限；保护壳 `libdpt` 原生加壳与多 `.so` 混淆；SHA-256 `2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_2de18464e34b_2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_2de18464e34be525.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿航司应用侧载入场与前景紧迫引导

* **行为序列与强迫交互**：
  1. 攻击者将恶意安装包伪装为拉美知名航空公司 `Avianca` 官方客户端（包名随机化为 `org.swmuv.cfikb`，与航司官方包名完全无关），诱导受害者通过非官方渠道侧载安装。
  2. 样本面向 Android 14（`targetSdk=34`）构建，通过前景引导页与分步提示制造必须启用权限或系统辅助功能的紧迫感，并指引用户前往系统设置页面完成授权（具体前端页面布局与文本在 `libdpt` 壳外不可见，文本通过 `[.w2V]` 后缀密文在运行期解密呈现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段密文解密后的明文引导话术（资源 `strings.xml` 中 `action_12` ~ `action_19` 等引导串均经过 Base64 加 `[.w2V]` 密文封装）。

![阶段 1 实景（同序列本机实拍参照）：DR.SECURITY 同行为序列 8 步真机 UTG 参照流转，展示系统权限勾选、旧版兼容弹窗、扫描告警页 RISKY / IN DANGER 风险提示及诱导点击 ENABLE NOW / GRANT 前往高危权限设置的典型前置交互形态](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：伪声明无障碍工具与极简品牌标签诱权

* **行为序列与强迫交互**：
  1. 应用引导受害者跳转至系统「无障碍」设置及服务详情页，对应无障碍服务类为 `app.ijygr.edfwx.service.FocusService`（服务包名与宿主包名 `org.swmuv.cfikb` 完全分离随机化）。
  2. 在无障碍配置文件 `res/xml/..xml` 中，样本刻意伪造 `android:isAccessibilityTool="true"` 声明自己是面向残障人士的正规辅助工具，企图降低系统与用户对高危权限的警觉。
  3. 与常规辅助功能应用提供详尽功能说明不同，该服务的 `android:description` 仅填入 7 个字符的 `"Avianca"`，既不解释屏幕读取用途，也借与桌面品牌一致的极简标签掩护用户直接开启开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页描述文案（`res/xml/..xml` -> `@7F11001B`）】**
> * `"Avianca"`（仅重复航司品牌名称，无任何权限用途说明）

#### 阶段 3：高危权限协同与全屏读屏/网页注入能力就绪

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `FocusService`，无障碍服务即获得 `canRetrieveWindowContent="true"`（全屏窗口节点树读取）、`canRequestEnhancedWebAccessibility="true"`（增强网页无障碍注入，可读取 WebView 内网页密码框内容）以及 `canPerformGestures="true"`（模拟手势自动点击）三大核心控制能力。
  2. 同时 `notificationTimeout="10"` 被设为 10 毫秒级高密度事件采集频率，配合清单中声明的 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`CAMERA` 与定位权限，为后续监听前台应用并实施自动化交互与覆盖层窃密奠定基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：金融覆盖层窃密与凭据收割（静态边界特征）

* **行为序列与强迫交互**：
  1. 样本 DEX 资源中命中 `login`、`cvv` 等银行卡密与登录表单关键字符串，并在 `resources.arsc` 中残留未加密的简体中文账号校验提示（`account_no_number`）。
  2. 当受害者登录目标网银或支付应用时，样本具备结合无障碍全屏读屏、悬浮窗覆盖层与短信读取能力窃取登录凭据、银行卡 CVV 安全码与短信验证码，并进一步通过手势注入发起自动操作的技术条件（注：因单 DEX 受 `libdpt` 原生加壳保护，运行时具体覆盖层下发与自动点击执行体在静态未脱壳状态下不可直接观测）。
* **真实诱骗原话 / 界面文案**：

> **【资源表未加密残留表单校验提示（`resources.arsc` -> `account_no_number`）】**
> * 「请输入6–12位，最少1个字母+数字组合」

---

### 真实样本静态逆向与代码对抗特征

* **路径穿越与连续斜杠畸形资源命名**：将无障碍配置及布局/样式资源故意命名为 `res/xml/..xml`、`res/xml///////.xml`、`res/raw/////.css`，导致依赖标准路径落盘提取的常规反编译脚本抛出路径异常或覆写失败。
* **自定义字符串加密与运行期解密**：`strings.xml` 中全部操作引导与指令文本（`action_12` ~ `action_19` 等）均采用 Base64+密文并附带固定尾部标记 `[.w2V]` 封装（示例：`zZyrE1gBO9KqHNvYJgaoHl5h378IN20i7Qh9l+ibVFw=[.w2V]`），运行期内存解密以规避静态明文关键词检索。
* **跨区华语黑产生成器残留指纹**：尽管应用对外高度本地化并冒充哥伦比亚 `Avianca` 航空，但 `resources.arsc` 仍未加密残留简体中文校验提示 `account_no_number`（「请输入6–12位，最少1个字母+数字组合」），印证 `GoldFactory` 体系跨东南亚向拉美地区批量生成变体的同源链路。
* **无障碍配置原文实测（`res/xml/..xml`）**：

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

* **静态可见性边界与权限清单**：单 DEX 受 `libdpt` 原生保护壳及多 `.so` 混淆保护，运行时远程指令与银行覆盖层代码不可静态明文直读；`AndroidManifest.xml` 与静态字节实测命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`CAMERA` 与定位权限，字符串实测命中 `login`、`cvv`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [http://schemas.android.com/apk/res/android](http://schemas.android.com/apk/res/android)
* **真实下载样本**：
  * `GoldDigger` APK / 加密归档包（MalwareBazaar 来源 · SHA-256：`2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406`）：
    * 样本总库归档（APK）：[GoldDigger_2de18464e34be525.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_2de18464e34be525.apk)
    * 样本总库归档（ZIP，密码 `infected`）：[GoldDigger_2de18464e34b_2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_2de18464e34b_2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip)
    * 本地解包样本：[2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2de18464e34be525/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk)
    * 本地加密归档包：[2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.zip)
