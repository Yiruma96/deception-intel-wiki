# [事件] Copybara假冒银行令牌App弹出Token与Sicuro提示诱授无障碍VNC盗刷

* **攻击类型**：高危权限诱导 · 混合社工钓鱼与端侧欺诈（On-Device Fraud, ODF），集短信/语音钓鱼（Smishing / Vishing）、仿冒银行安全令牌诱导侧载、滥用 Android 无障碍服务（Accessibility Service）实施实时键盘记录、HTML 覆盖层攻击（Overlay Attack）、SMS RAT 拦截及隐藏 VNC（Silent Connect）远程即时转账于一体
* **活跃时间与地区**：2023 年底至 2024 年初持续活跃（Cleafy 于 2024 年 3 月 4 日发布专项披露，2025 年仍捕获同家族动态换标变种） · 重点针对 **英国、西班牙、意大利** 三国零售银行客户 · 原文披露：90% 金融欺诈仍通过账户接管（ATO）实施，超过 80% 的现代 Android 银行木马（如 Vultur、TeaBot、SpyNote、Copybara）已内置端侧远程控制以绕过传统反欺诈风控
* **涉事软件与样本**：
  * **恶意家族**：Copybara（C2 控制面板命名为 `"JOKER RAT"`；配套多语种钓鱼管理面板命名为 `"Mr. Robot"` / `"Mr. Robots"`）
  * **仿冒应用名与包名**：`"Caixa Sign Nueva"`、`"BBVA Codigo"`、`"Sabadell Codigo"`，以及名称/图标仿冒西班牙与意大利银行并包含 `"Token"`、`"Sicuro"`、`"Seguro"` 字样的恶意 APK；本地实测变种为 `Widiba Token`（包名 `com.frmsena.mwhsgxz`）
  * **钓鱼域名与 C2**：`proceder-al-modulo[.]com`、`descargar-e-instalar[.]com`、`haga-clic-inicie-sesion[.]com`、`link-dati[.]com`、`nuova-app[.]com`、`nuova-app-token[.]com`、`enlace-datos[.]com`、`app-nuova[.]com`、`descarga-aqui[.]com`；C2 面板 IP `176.124.32[.]39`
  * **高危权限与组件**：`BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`、`BIND_DEVICE_ADMIN`、默认短信管理权限（SMS RAT）、`READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`
  * **样本哈希**：Cleafy 报告披露 APK MD5 `22483da70e998a316e9ac5b905b0fc9e`；本地实测关联样本 SHA-256 `57c6896ef32e6e1989b69abc7c8cf179173b8b3a061f363b3b7a6421e87778eb`（归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_57c6896ef32e6e19.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼引流、反探测过滤与“Mr. Robot”面板话术采集

* **行为序列与强迫交互**：
  1. 攻击者通过“Mr. Robot”集中式 Web 面板同时管理针对英国、西班牙、意大利多家银行的钓鱼站点（利用 Cloudflare 反向代理隐藏真实服务器位置），并以纯 PHP 的 SleekDB（明文 JSON 存储）记录受害者数据及同步转发至 Telegram 群组。
  2. 攻击者先通过短信钓鱼（Smishing）向受害者发送伪装银行链接；部分域名仅用于直接下发 Copybara APK，另一些域名则部署三步式钓鱼套件（Phishing Kit）。
  3. 受害者点击链接后，后端依次执行地理围栏（Geofencing）、设备指纹、ASN/网段黑名单以及移动端 User-Agent 过滤，仅允许目标地区移动设备进入；随后动态解压至随机命名的子目录并展示高仿银行登录页，依次骗取账号密码、关联手机号、姓名及账户余额估算值，并在数据回传后展示虚假提示页。
  4. 面板内嵌受害者状态管理下拉菜单（`“Da chiamare”` 黄色未拨打、`“Fatto”` 绿色已拨打、`“Elimina”` 红色删除记录），由母语话务员冒充目标银行反欺诈/安全团队（spoofing 银行官方来电号码）开展语音钓鱼（Vishing），确认受害者使用 Android 设备后，引导其下载安装仿冒银行安全令牌 APK。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼面板状态标签与仿冒来电身份（意/西/英三语运营）】**
> * 面板跟进状态：`“Da chiamare”`（待拨打） / `“Fatto”`（已拨打） / `“Elimina”`（删除）
>
> **【原文转述话术】**
> * 母语语音钓鱼话务员伪造目标银行有效来电号码，自称为该银行“反欺诈/安全团队（anti-fraud / security team）”，在已掌握受害者此前钓鱼页提交的凭据与余额信息后，要求 Android 受害者安装所谓的银行新版安全令牌应用。

#### 阶段 2：仿冒“Token / Sicuro”令牌侧载与动态换标引导页

* **行为序列与强迫交互**：
  1. 受害者从诸如 `nuova-app-token[.]com`、`descargar-e-instalar[.]com`、`descarga-aqui[.]com` 等专用下载域名侧载安装 Copybara APK。攻击者通过 JOKER RAT 面板内置的 APK Builder 定制应用名称、包名与知名银行图标（如 `"Caixa Sign Nueva"`、`"BBVA Codigo"`、`"Sabadell Codigo"`，或带有 `"Token"`、`"Sicuro"`、`"Seguro"` 字样）。
  2. 在本地实测 2025 年变种（`Widiba Token`，`com.frmsena.mwhsgxz`）中，应用冷启动后内嵌了 8 国欧洲语言（`pg-en` / `it` / `de` / `es` / `fl` / `gr` / `pt` / `se`）本地 HTML 引导模板；静态文本写为 `"Chrome Update"` / `"Google Chrome"`，但在运行期通过 `_create_ui2` 动态调用 `Application.getLabelName()` 将品牌名称与图标实时替换为当前包对应的银行令牌品牌，使诱导页面随伪装目标动态漂移。
  3. 该变种同时内置模拟器检测逻辑，若检测到处于沙箱/模拟器环境则直接退出以规避自动化分析。
* **真实诱骗原话 / 界面文案**：

> **【仿冒银行令牌命名模板（Cleafy 披露）】**
> * `"Caixa Sign Nueva"`、`"BBVA Codigo"`、`"Sabadell Codigo"`，以及含 `"Token"`、`"Sicuro"`（意大利语：安全）、`"Seguro"`（西班牙语：安全）的银行名称组合。
>
> **【本地实测变种内嵌 HTML 标题与品牌占位文案】**
> * 页面静态标题：`"Chrome Update"` / `"Google Chrome"`（运行期动态替换为 `Widiba Token` 等当前伪装应用标签）
> * 后台延迟回拉通知：`Important` / `Activate Permission`

#### 阶段 3：定制化无障碍弹窗、默认短信权限篡改与假通知回拉

* **行为序列与强迫交互**：
  1. 攻击者在 APK Builder 阶段即可为特定银行目标定制“看起来合法”的无障碍服务（Accessibility Service）诱导弹窗文案；应用启动后引导受害者分步进入系统无障碍设置列表开启服务（在 `Widiba Token` 实样中，无障碍服务描述伪称具有防病毒/安全保护作用，若用户未开启或拒绝授权，后台服务会通过延迟重跳与 `"Important/Activate Permission"` 通知持续拉起授权流程）。
  2. 获得无障碍权限后，Copybara 将受感染设备上报至 `"JOKER RAT"` 控制面板的 `Live MAP` 仪表盘（展示设备型号、OS 版本、IP、国家及在线状态，并触发新设备感染通知）。
  3. 针对依赖短信 OTP 作为双因素认证（2FA）的银行或加密应用，操作员在 C2 面板点击 `"SMS RAT"` 按钮，受感染设备即弹出系统或仿冒弹窗/设置页，诱导用户将默认短信管理器（Default SMS Manager）切换为已伪装成银行名称和图标的 Copybara 应用，从而全量截获并自动隐藏短信验证码。
  4. 若需要诱使受害者主动打开目标网银应用，操作员还可通过 C2 的 `"Push Notification"` 功能，自定义标题、正文、包名与图标，向设备推送高仿银行推送通知。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 无障碍服务引导阶段：APK Builder 生成仿冒合法金融控件的无障碍服务弹窗以诱导用户授予辅助功能权限；实测变种中无障碍服务描述声称具备“防病毒”功能，并在拒权后推送 `"Important"` / `"Activate Permission"` 通知催促继续开启权限。
> * 默认短信接管阶段：当操作员下发 `"SMS RAT"` 指令时，设备端弹出提示或设置页要求用户将默认短信应用更换为伪装银行名称与图标的恶意应用；同时操作员可下发伪造银行推送通知诱使受害者打开目标银行 App。

#### 阶段 4：实时键盘记录、HTML 覆盖层窃密与 Silent Connect 端内盗刷

* **行为序列与强迫交互**：
  1. **实时活动与键盘记录**：借助无障碍权限，Copybara 实时向 C2 回传设备已安装应用列表、当前正在使用的应用、用户执行的每一项界面操作以及输入的所有明文文本（`Keylogger` 标签页实时展示凭据捕获流）。
  2. **定向覆盖层窃密（Overlay Attack）**：操作员在获知已安装银行/加密应用列表后，在 C2 的 `"injections settings"` 中上传对应包名的 HTML/CSS/JavaScript 覆盖层页面并点击 `"Inject"`，在目标应用启动时弹出高仿界面拦截银行或加密货币凭据。
  3. **隐藏远程控屏即时转账（Silent Connect / VNC）**：操作员点击 `"Silent Connect"` 开启实时 VNC 远程控制会话，直接在受害者本机上查看与操作屏幕，结合已截获的账号密码与隐藏的短信 OTP，直接通过本地信任设备向组织严密的钱骡（Money Mule）账户网络发起即时转账（Instant Payments）。由于操作完全源自受害者真实常用设备与网络环境，传统风控极难触发异地或新设备告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的特定覆盖层文本内容（仅披露支持针对任意目标包名动态注入定制 HTML/CSS/JS 覆盖层）。

---

### 真实样本静态逆向与代码对抗特征

* **本地实测 Copybara 变种（`Widiba Token`，SHA-256：`57c6896ef32e6e1989b69abc7c8cf179173b8b3a061f363b3b7a6421e87778eb`）**：
  * **包名与体积**：包名 `com.frmsena.mwhsgxz`，桌面及系统无障碍服务列表均显示为 `Widiba Token`（`12,126,088` 字节）；APK 内含 2 个未加壳 DEX（共 `15,270,168` 字节），`AndroidManifest.xml` 明文声明 35 项权限。
  * **关键权限与组件**：同时声明 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`。
  * **动态换标与多语 HTML 资产**：包内嵌有 12 份 HTML/JS 资产，涵盖 `pg-en`、`it`、`de`、`es`、`fl`、`gr`、`pt`、`se` 等 8 种欧洲语言引导模板；`_create_ui2` 方法在运行期调用 `Application.getLabelName()` 将 HTML 内的 `"Chrome Update"` / `"Google Chrome"` 字面量动态替换为当前 `Widiba Token` 标签与图标，实现静态载体与运行期品牌展示分离。
  * **反分析与持久化机制**：内置模拟器环境检测，识别到模拟器即自动退出；拒权后通过后台延迟调度与 `"Important/Activate Permission"` 通知循环拉起权限申请页。
* **Cleafy 披露平台级对抗特征**：
  * **JOKER RAT APK Builder**：支持直接在构建期注入定制无障碍诱导弹窗、对 APK 进行加密免杀，并打包 `web injects` 覆盖层文件。
  * **Mr. Robot 钓鱼套件反爬虫机制**：在 HTTP 请求入口执行 Geofencing、移动端指纹校验与 ASN 黑名单拦截，并在验证通过后将钓鱼载荷实时解压到随机子目录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: Exposing a Copybara On-Device Fraud Campaign](https://www.cleafy.com/cleafy-labs/on-device-fraud-on-the-rise-exposing-a-recent-copybara-fraud-campaign)
* **真实下载样本**：
  * Copybara（`Widiba Token` / `com.frmsena.mwhsgxz`）本地实样：SHA-256 `57c6896ef32e6e1989b69abc7c8cf179173b8b3a061f363b3b7a6421e87778eb`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_57c6896ef32e6e19.apk`
