# [sample] Android_TrickMo_2025_3PermRecordLowOEM_ac21ddc9（2025 TrickMo 极简权限加载器 TikTok18：OEM 机型动态模板 `%IS_XIAOMI%`/`%IS_SAMSUNG%` 与 `DexClassLoader` 分阶段投递）

* **攻击类型**：移动银行木马 / 极简权限 Dropper 加载器 × 本地 HTML 假 Google 服务更新诱导 × OEM 机型自适应无障碍引导
* **活跃时间与地区**：2025 年捕获（`MalwareBazaar_2022_2026` 样本池） · 面向多语种地区（本地模板内置英语 `en`、西班牙语 `es`、法语 `fr` 等分支，登录页文案提及 `"IT"` 地区账号） · 样本池同源样本 8 个
* **涉事软件与样本**：伪装应用 `TikTok18`（内部另冒充 `Google` / `Google Play 服务` / `Google Chrome`） · 包名 `nvyfee.dcvxvm.zsakxl` · 伪造签名证书 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US` · 恶意家族 `TrickMo` · 静态高危权限 `android.permission.INTERNET`、`android.permission.REQUEST_INSTALL_PACKAGES`（静态清单极简仅 2–3 项权限，无静态无障碍权限声明） · 关联 URL 线索 `https://azarlive[.]com`（另有 Braze/Amazon 广告 SDK 资产） · SHA-256 `ac21ddc972b50c66a9876f1a470f0a29f4df58c1557b8fa0ba649fc0b255dd37` · 本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/TrickMo_ac21ddc972b50c66.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与仿冒 Google 账号登录页伪装

* **行为序列与强迫交互**：
  1. 受害者侧载并冷启动伪装为 `TikTok18`（包名 `nvyfee.dcvxvm.zsakxl`）的应用后，宿主 WebView 容器立即加载本地离线页面 `assets/hint.html`（217,323 字节）。
  2. 首屏 `#step_0` 呈现高仿 Google 账号登录引导界面，诱导受害者点击「使用 Google 继续」或「登录」，未提供跳过或关闭入口。
  3. 页面脚本在 `$(document).ready` 中通过 `setTimeout(..., 1500)` 在 1.5 秒后自动从 `#step_0` 切换至 `#step_1`，推进至下一阶段更新恐吓。
* **真实诱骗原话 / 界面文案**：

> **【冷启动仿冒登录页文案（`assets/hint.html` `#step_0`）】**
> * `"Welcome to TikTok18"`（欢迎使用 TikTok18）
> * `"Continue with Google"`（使用 Google 继续）
> * `"Already have an account? Log in"`（已有账号？登录）
> * `"By continuing with an account located in IT, you agree to our Terms of Service and acknowledge you have read our Privacy Policy and Cookies Policy."`（继续使用位于 IT 的账号即表示您同意我们的服务条款，并确认您已阅读我们的隐私政策和 Cookie 政策。）

#### 阶段 2：假 Google 服务过旧弹窗与不可取消更新胁迫

* **行为序列与强迫交互**：
  1. 1.5 秒定时切换或用户点击 `#step_1 .btnmy` / `.log_in` 后，页面隐藏 `#step_1` 并弹出覆盖层假更新对话框（`dialog_text` + `dialog_btn`），同时顶部红色警示条（`#red_top`）渲染过旧警告。
  2. 对话框谎称设备上的 Google 服务版本过旧，必须更新至 `24.01.03 (183004-871692384)` 才能保证 Google Chrome 或 TikTok18 正常运行，且仅提供「Accept & continue / Update」正向确认按钮，无取消或稍后按钮。
* **真实诱骗原话 / 界面文案**：

> **【假 Google 服务过旧弹窗文案（`assets/hint.html` `dialog_text` / `btn1`）】**
> * `"You are using an outdated version of Google services. - New version 24.01.03 (183004-871692384) Update google services for the correct Google Chrome work."`（您正在使用过时的 Google 服务版本。- 新版本 24.01.03 (183004-871692384)。请更新 Google 服务以保证 Google Chrome 正常运行。）
> * `"Accept & continue"`（接受并继续） / `"Update"`（更新）
> * `"Chrome failed during startup with an unexpected error. To fix it, please tap \"Reinstall\"."`（Chrome 启动时遇到意外错误失败。要修复此问题，请点击“重新安装”。）
>
> **【西班牙语多语言分支警示条（`assets/hint.html` `red_top`）】**
> * `"Estás utilizando una versión desactualizada de los servicios de Google Play. Actualiza los servicios de Google Play para que TikTok18 funcione correctamente."`（您正在使用过时的 Google Play 服务版本。请更新 Google Play 服务以便 TikTok18 正常运行。）

#### 阶段 3：触发应用内安装与 OEM 机型自适应无障碍教学

* **行为序列与强迫交互**：
  1. 一阶段壳依托极简权限 `android.permission.REQUEST_INSTALL_PACKAGES`，配合加密资源与二阶段加载逻辑发起假更新安装请求（预筛资源含 `Update TikTok18 ?`、`Update size: 5.2MB` 等安装引导字样）。
  2. 同时，`assets/hint.html` 切换至 `#p2` 三步图文教学页，依据运行期注入的占位符 `%LANG%`、`%IS_XIAOMI%`、`%IS_SAMSUNG%` 自动识别手机品牌与语言，将第 2 步系统设置菜单名精准替换为对应厂商路径：标准 Android 为 `"Downloaded Services"`，小米 MIUI/HyperOS 为 `"Downloaded apps"`，三星 One UI 为 `"Installed apps"`。
  3. 第 3 步明确指引用 `app_title`（`TikTok18`）在系统无障碍服务列表中找到并开启对应服务开关。
* **真实诱骗原话 / 界面文案**：

> **【更新安装弹窗预筛文案】**
> * `"To continue using TikTok18 you will need to update Google services"`（要继续使用 TikTok18，您需要更新 Google 服务）
> * `"Update TikTok18 ?"` / `"Update size: 5.2MB"` / `"Update app"` / `"Install activity"`（是否更新 TikTok18？ / 更新大小：5.2MB / 更新应用 / 安装界面）
>
> **【OEM 机型自适应无障碍开启三步教学（`assets/hint.html` `step_1`–`step_3`）】**
> * `"Step 1. - Go to Settings"`（第 1 步：进入设置）
> * `"Step 2. - Open \"Downloaded Services\" menu"`（第 2 步：打开“已下载的服务”菜单）
> * `"Step 2. - Open \"Downloaded apps\" menu"`（第 2 步：打开“已下载应用”菜单——小米机型分支 `%IS_XIAOMI%`）
> * `"Step 2. - Open \"Installed apps\" menu"`（第 2 步：打开“已安装应用”菜单——三星机型分支 `%IS_SAMSUNG%`）
> * `"Step 3. - Activate services for the TikTok18"`（第 3 步：为 TikTok18 启用服务）

#### 阶段 4：动态解密二阶段载荷与无障碍/窃密能力接管

* **行为序列与强迫交互**：
  1. 样本明文 `classes.dex` 中不包含 `BIND_ACCESSIBILITY_SERVICE` 声明与 `ACTION_ACCESSIBILITY_SETTINGS` 跳转逻辑。
  2. 运行期由混淆类 `com.hospital.two.Nalreadyprivate` 读取密文资产 `assets/oinymxI.json`（约 587 KB），并由 `com.hospital.two.Emosquitosample#textweird` 通过反射构造 `DexClassLoader` 动态解密并加载隐藏 DEX 载荷（包内另含加密配置的 `v1-configuration.jsa`、`v1-strings.jsa` 及口令加密的嵌套包 `assets/deper.apk`）。
  3. 真实无障碍服务注册、系统设置页强跳循环、遮罩引导以及后续 TrickMo 银行窃密逻辑均封装在上述二阶段加密载荷中运行（静态阶段仅可确认加载器与引导模板，二阶段动态解包后的具体窃密动作在纯静态边界外）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简清单权限与路径混淆对抗**：
  * 样本 APK 体积 `13,170,354` 字节，含 905 个 ZIP 条目，无原生 `.so` 库，仅含单一 `classes.dex`，`targetSdk=29`。
  * `AndroidManifest.xml` 静态清单仅可解析出 `android.permission.INTERNET` 与 `android.permission.REQUEST_INSTALL_PACKAGES` 等极简权限（静态可见权限仅 2–3 项），刻意回避直接申报 `BIND_ACCESSIBILITY_SERVICE` 与 `SYSTEM_ALERT_WINDOW` 以规避基于权限数量与高危权限组合的静态筛查。
  * ZIP 内部大量资源条目采用异常目录前缀（如 `classes.dex/drawable/...`、`resources.arsc/drawable/...`、`AndroidManifest.xml/drawable/...`）干扰常规资源解析器，且内嵌 Braze / Amazon 广告 SDK HTML/JS 文件（如 `assets/braze-html-in-app-message-bridge.js`、`assets/dtb-m.js`）进行良性资产混杂。
* **伪造大厂签名证书**：
  * APK 签名证书主题伪造为 Google 官方信息：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`。
* **本地 HTML 机型适配模板（`assets/hint.html` 核心 JS 片段）**：
```javascript
var app_title = 'TikTok18' // bot template title ('Android Update')
var app_title2 = 'Google' // bot template title ('Android Update')
var is_xiaomi = ('%IS_XIAOMI%' == 'true') // Acsb Settings - Downloaded Services - 'Bot Name' service
var is_samsung = ('%IS_SAMSUNG%' == 'true') // Acsb Settings - Installed Services - 'Bot Name' service

step_1 = "Step 1. - Go to Settings"
step_2 = "Step 2. - Open \"Downloaded Services\" menu"
step_2_xiaomi = "Step 2. - Open \"Downloaded apps\" menu"
step_2_samsung = "Step 2. - Open \"Installed apps\" menu"
step_3 = "Step 3. - Activate services for the <a>" + app_title + "</a>"
```
* **加密载荷与动态反射锚点**：
  * `com.hospital.two.Emosquitosample#textweird`：反射构造 `DexClassLoader` 装载外部/解密 DEX。
  * `com.hospital.two.Nalreadyprivate#Ywhenodor`：引用常量 `"oinymxI.json"` 定位 587 KB 高熵密文载荷。
  * 关键密文资产：`assets/oinymxI.json`、`assets/v1-configuration.jsa`、`assets/v1-strings.jsa`、`assets/deper.apk`（`8,476,308` 字节，内部 `classes.dex` 与 `AndroidManifest.xml` 条目设口令加密）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本案为本地入库恶意样本静态与行为逆向归档）
* **真实下载样本**：
  * SHA-256：`ac21ddc972b50c66a9876f1a470f0a29f4df58c1557b8fa0ba649fc0b255dd37`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/TrickMo_ac21ddc972b50c66.apk`
  * 关联本地分析文件：[TrickMo__ac21ddc972.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__ac21ddc972.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__ac21ddc972/静态审计报告.md)
