# [事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马

* **攻击类型**：Android 官方商店释出器与清理工具伪装诱导木马（Google Play 清洁外壳两阶段投递 `GymDrop` → 动态拉取二阶段 `ExobotCompact.D / Octo` 银行木马 + 商业化清理/杀毒马甲权限诱导框架 + 半透明手势遮罩与“忽略隐私警告”诱导开启无障碍服务 + 零亮度黑屏 ODF 远程控制）
* **活跃时间与地区**：2021 年 11 月 ThreatFabric 首次捕获 `GymDrop` 释出器并伴随 `ExobotCompact.D` 迭代发布 → 2022 年 2 月初至 2 月底在 Google Play 持续活跃（`Fast Cleaner 2021` 战役） → 2022 年 4 月 ThreatFabric 公开披露（同源“清理/省电/杀毒”高危权限诱导框架实样最早可追溯至 2018–2020 年在野样本簇） · 主要波及西班牙、比利时、葡萄牙、意大利、英国、波兰及欧美多国；Google Play `Fast Cleaner` 单款释出器即达成 **50,000+** 次安装，并被用于同步投递 `ExobotCompact.D`、`Alien.A` 与 `Xenomorph.A`。
* **涉事软件与样本**：
  * **Google Play 伪装释出器（GymDrop）**：
    * `Fast Cleaner 2021`（包名 `vizeeva.fast.cleaner`，SHA-256：`6044a81e51465bff2133cc9be0f500ecc497cb6206d3a112915cfd9ee80cf4a3`，50,000+ 安装）
    * `Pocket Screencaster`（包名 `com.moh.screen`，SHA-256：`a3488f45b013f9dcb0ce3cd482d0118101714caa43ea414929514d3ee2d9c76a`）
  * **二阶段银行木马载荷（ExobotCompact.D / Octo）**：
    * `Play Store`（包名 `com.restthe71`，SHA-256：`791a3d41c105711b69a181e6a3b4073c4e9c107b67daafab0d2851386f0c154e`）
    * `Postbank Security`（包名 `com.carbuildz`，SHA-256：`d518a26b3d98d4a8e1c0552e38da9bd70b43d626cfec71c831c1ad5314c69685`）
    * `Pocket Screencaster`（包名 `com.cutthousandjs`，SHA-256：`01edc46fab5a847895365fb4a61507e6ca955e97f5285194b5ec60ee80daa17c`）
    * `BAWAG PSK Security`（包名 `com.frontwonder2`，SHA-256：`439f8c57bca9c09aa0364ebb7560eebb130d22a8e6482f3433a5797765a283d5`）
  * **关联本地同范式清理/杀毒伪装实样（4 份落盘样本）**：
    * `Ewind-CleanerCluster`（`Easy Cleaner`，包名 `com.antivirus.easy.cleaner`，SHA-256：`5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf`，伪造 `Google Inc.` 证书，声明 89 项权限 / Manifest 实测 35 项去重权限，`targetSdk=22`，本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ewind-CleanerCluster_5dc1534162d30da9.apk`）
    * `Helper-Cleaner`（`firewey`，包名 `com.mufc.fireymn`，SHA-256：`a860621ca11cd660118a4127c12e91b64f3dca7caea137b2a15b39001184b203`，`Android Debug` 证书，声明 176 项权限，中文资源将无障碍漂白为“开启辅助权限”，`targetSdk=21`，本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Helper-Cleaner_a860621ca11cd660.apk`）
    * `Hiddad-Cleaner`（`Dr. Security`，包名 `com.clean.antivirus.security`，SHA-256：`062ac669023440539db71922982181206a6311e21ad88879cd1ce8e135647ee1`，自签证书 `CN=dr security, O=dr, L=Losangeles, C=US`，声明 92 项权限，`targetSdk=22`，本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-Cleaner_062ac66902344053.apk`）
    * `Hiddad-CleanerCluster`（`Guardian Antivirus`，包名 `com.antivirus.guardian.cleaner.security`，SHA-256：`d57d8523bf53736937a2935635ef6677bcf7c20fca9b1403cc032dfce87ed1c7`，伪造 `Google Inc.` 证书，声明 91 项权限，`targetSdk=22`，本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-CleanerCluster_d57d8523bf537369.apk`）
  * **高危权限**：`REQUEST_INSTALL_PACKAGES`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`
  * **披露 C2 控制端点**：`hxxps://ifn1h8ag1g[.]com/mwnhmji2otkynja3/`、`hxxps://smartcontractlicense[.]info/puap9udshc2zmzjmmuzmghst/`、`hxxps://s22231232fdnsjds[.]top/parhfzp5sg2sn/`、`hxxps://equisdeperson[.]space/mdi0odlhnzaxyzg2/`、`hxxps://xipxesip[.]design/sljs1nzkwnwvmymrsnc/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以清理/杀毒工具伪装上架商店或引流绕过静态初审

* **行为序列与强迫交互**：
  1. 2022 年 2 月初，攻击者在 Google Play 官方应用商店上架伪装为垃圾清理工具的 `Fast Cleaner 2021`（实为 `GymDrop` 家族释出器），初始包体保持干净、不含恶意银行木马代码，借此通过官方商店审核并获取超过 50,000 次下载安装（同期同类手法还见于限定英国、波兰、西班牙、葡萄牙下载的 `Pocket Screencaster`）。
  2. 在更广泛的清理/杀毒类权限诱导样本簇中（如本地实样 `Easy Cleaner`、`Dr. Security`、`Guardian Antivirus`、`firewey`），攻击者同样以垃圾清理（`Junk Clean`）、手机提速（`Phone Boost`）、电池省电（`Battery Saver`）、CPU 降温或杀毒扫描作为外壳主题，部分样本甚至伪造 `Google Inc.` 签名证书主题（`O=Google Inc., L=Mountain View, ST=California, C=US`）提升可信度。
  3. 实测安装上述清理/杀毒类实样后，应用在系统权限审核页（`ReviewPermissionsAct`）率先打包索取电话、存储媒体、联系人、相机、定位、通话记录与短信等数十项高危基础权限，再以预勾选隐私条款及赞助清理功能开关进入主扫描界面。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `Easy Cleaner`（`5dc15341`）/ `Dr. Security`（`062ac669`）/ `Guardian Antivirus`（`d57d8523`）启动页与扫描恐吓原话】**
> * 启动同意页预勾选项：`"I agree to Privacy Policy by starting the app"` / `"I agree to open Auto Clean,Smart Lock,Smart Swipe,Call End,Wifi Optimizer(May contain sponsored contents)"`（“启动应用即表示我同意隐私政策” / “我同意开启自动清理、智能锁、智能滑动、通话结束、WiFi 优化（可能包含赞助内容）”）
> * 扫描与风险恐吓界面（`Dr. Security` / `Guardian Antivirus`）：`"RISKY / NEVER SCANNED BEFORE"`（“存在风险 / 从未扫描”）、`"Catch your privacy invaders / Lock apps to prevent snooping"`（“捕获您的隐私入侵者 / 锁定应用以防止窥探”）、`"Possible security risks / Scan now to avoid privacy leaking"`（“存在潜在安全风险 / 立即扫描以避免隐私泄露”）
>
> **【同序列参照 `Dr. Security`（`282a4dcdc285`）扫描结果页胁迫原话】**
> * `"IN DANGER / 4 problem(s)"` / `"Security Grant Failed / Grant for full & advanced protection / No private data will be collected"` / `"Device will be out of protection if Dr. Security is uninstalled"`（“处于危险中 / 4 个问题”、“安全授权失败 / 授予权限以获得全面高级保护 / 不会收集任何私人数据”、“如果卸载 Dr. Security，设备将失去保护”）

![阶段 1 实景（本机实拍）：Ewind 清理木马 Easy Cleaner（5dc15341）权限总览、启动同意页及省电/防隐私窥探诱导流转](../../../../assets/samples/android/5dc1534162d3_utg_storyboard.png)

![阶段 1 实景（本机实拍）：Hiddad 假杀毒 Dr. Security（062ac669）权限打包请求、预勾选条款与 RISKY 扫描恐吓界面](../../../../assets/samples/android/062ac6690234_utg_storyboard.png)

![阶段 1 实景（本机实拍）：Hiddad 假杀毒 Guardian Antivirus（d57d8523）扫描风险恐吓、释放 214MB 内存伪造反馈与授权引导序列](../../../../assets/samples/android/d57d8523bf53_utg_storyboard.png)

![阶段 1 实景（同序列真实系统/机制参照）：Dr. Security 同家族样本（282a4dcdc285）“IN DANGER / 4 problem(s)”与“ENABLE NOW”授权限流转参照](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：假更新拆盾与两阶段载荷释放

* **行为序列与强迫交互**：
  1. `Fast Cleaner 2021`（`GymDrop`）在受害设备上运行后，向用户提示需要下载“应用更新”或缺失组件，实质上请求 `REQUEST_INSTALL_PACKAGES`（允许安装未知应用）并从远程服务器拉取二阶段恶意 APK（主要投递 `ExobotCompact.D / Octo`，亦在同一周期投递 `Alien.A` 与 `Xenomorph.A`）。
  2. 而在一体式清理木马实样中，主入口亦常采用透明无界面 Activity（如 `firewey` `a860621c`）加载加密模块并直接下发原生引导弹窗，避免在商店或静态检测阶段暴露全部恶意逻辑。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * ThreatFabric 报告指出，`GymDrop` 释出器（如 `Fast Cleaner 2021`）通过伪造应用更新或组件安装提示，在应用运行后从外部服务器下载并诱导用户安装二阶段 `ExobotCompact.D` 恶意包。

#### 阶段 3：手势动画遮罩、委婉改名与“忽略隐私警告”诱开无障碍

* **行为序列与强迫交互**：
  1. 诱导用户进入授权阶段后，清理/杀毒类木马以“省电优化”、“阻止后台自启”、“清理卡慢应用”或“性能提升 50%”为借口，弹出授权框并直跳系统无障碍设置页。
  2. 为提升授权成功率并规避系统安全告警，本地 4 份实样展现出三类高隐蔽界面对抗手法：
     * **公然教唆忽略隐私警告 + 1 秒压栈手势遮罩**：`Easy Cleaner`（`5dc15341`）、`Dr. Security`（`062ac669`）与 `Guardian Antivirus`（`d57d8523`）在跳入系统设置页 1 秒后压栈全屏半透明手势动画遮罩指引用户开启开关，并以 `500ms` 高频轮询无障碍服务状态，一旦开启即自动拉回宿主；同时在系统无障碍服务说明（`android:description`）中明文写上 `"You can have the privacy warning ignored"` 消解系统的隐私风险提示。
     * **刻意拼写变异绕过关键词审计**：`Dr. Security`（`062ac669`）将描述中的 `enable` 故意错拼为 `"enalbe"`，并将服务类名取为良性语义 `BatteryOptimizeService` 掩盖自动操作设置页的真实目的；`Guardian Antivirus`（`d57d8523`）亦采用 `BatteryOptimizeService` 与拼写变体 `acessibility` 对抗静态关键词扫描。
     * **中文语境委婉替代词漂白**：`firewey`（`a860621c`）在中文资源中刻意将敏感的“无障碍权限”改写为 **`开启辅助权限`**（`sa__permission_open_accessibility`），服务类名伪装为 `cleanmaster.AccessibilityDetectService`，在引导文中承诺“不收集任何个人数据”并直接指引用户点击系统设置右上角开关。
  3. 与此同时，ExobotCompact.D 主体木马在获得无障碍权限后，依据 C2 下发延迟自动关闭 **Google Play Protect**、请求激活设备管理器（`get_device_admin_delay`），并在安全软件或应用详情页自动点击“强行停止 / 确定”或通过 `minimize_apps` 最小化目标应用以阻挠卸载（`Easy Cleaner`、`Dr. Security`、`Guardian Antivirus` 均实测具备跨包操作 `com.android.settings` 点击强停的能力）。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `Easy Cleaner` / `Dr. Security` / `Guardian Antivirus` 无障碍说明文案】**
> * `You can have the privacy warning ignored`（“您可以忽略该隐私警告”）
> * 引导对话框标题（`Easy Cleaner`）：`"Enable Easy Cleaner"`（“启用 Easy Cleaner”）
>
> **【本地实样 `firewey`（`a860621c`）中文资源漂白文案】**
> * 服务名（`sa__permission_open_accessibility`）：「开启辅助权限」
> * 引导话术转述：声称用于清理后台卡慢应用、绝不收集任何个人数据，并引导用户点击右上角开关。

![阶段 3 实景（同序列真实系统/机制参照）：系统无障碍列表页顶部并发压栈“Update / Attention required”悬浮提示卡并联动后台常驻弹窗（d079d95e295d）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：黑屏静音 ODF 远程控制与跨应用资金盗转

* **行为序列与强迫交互**：
  1. 在 `ExobotCompact.D / Octo` 链路中，一旦无障碍服务（`AccessibilityService`）与屏幕捕获权限（`MediaProjection`）就绪，木马不再局限于传统假登录覆盖层（`injects_list`），而是支持接收 `vnc_start` 指令启动设备上欺诈（ODF）。
  2. 木马根据 `STREAM_SCREEN`、`BLACK`、`SILENT` 标志开启每秒 1 帧的屏幕流上传与界面控件树解析（获取控件 ID、类型与坐标），同时在本地开启全黑遮罩、将亮度降为 `0` 并启用免打扰静音，掩盖后台操控痕迹。
  3. 攻击者在远端接收重构后的页面布局，通过 `vnc_tasks`（`click_at`、`gesture`、`set_text`、`paste`、`send_pattern`、`scroll` 等）直接点击并操作受害者设备上的合法网银、加密钱包或 2FA 验证应用，配合 `block_push_apps` 屏蔽银行通知与 `intercept_on` 拦截短信验证码完成静默转账。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体前台文字话术（攻击者在零亮度黑屏与全黑遮罩掩护下直接操控目标金融应用界面）。

![阶段 4 实景（报告原图）：ExobotCompact.A（2018）与 ExobotCompact.B/Coper（2021）C2 解析与控制模块对比](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-6ef4a0a52a_65d0fbd3.png)

![阶段 4 实景（报告原图）：ThreatFabric 披露的设备上欺诈（ODF）机制示意，恶意清理/更新应用可操控银行、密码库、2FA 与加密钱包应用](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-6ef4a0a52a_a115a234.png)

---


![阶段 2 实景（本机实拍）：SHA-256 21a682236b42 伪装 BAWAG PSK Security 首屏拉起后台电池白名单诱导弹窗](../../../../assets/samples/android/21a682236b42_raw_frame.png)

![阶段 2 实景（本机实拍）：SHA-256 21a682236b42 从电池白名单到无障碍设置、顶部通知横幅及拒权后 2.0s/10.5s 重弹死循环完整 UTG 序列](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

### 真实样本静态逆向与代码对抗特征

* **ExobotCompact.D / Octo 原生解密与 ODF 核心特征**：
  * 使用自研原生库在运行时解密加载主载荷，并在新版原生代码中采用逐字符动态拼接字符串混淆消除静态签名；通过 `AcsbHelper.gitPinPattern` 与 `com.android.chrome` `url_bar` 读取锁屏图案/PIN 及浏览器 URL，借助 `MediaProjection` + `AccessibilityService` 实施黑屏静音 ODF。
* **4 份关联清理/杀毒实样静态字节取证特征**：
  * **同源伪造证书与越权 Manifest 模板**：`Easy Cleaner`（`5dc15341`，2 DEX `11,478,740` 字节）与 `Guardian Antivirus`（`d57d8523`，2 DEX `13,551,724` 字节）使用完全相同的伪造 `Google Inc.` 证书主题（`CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`），`Dr. Security`（`062ac669`，19 DEX `24,414,996` 字节）虽更换为自签证书 `CN=dr security`，但与前两者共享 `targetSdk=22`、89–92 项声明权限、`BatteryOptimizeService` 命名、1 秒延迟压栈教学、500ms 轮询与 `You can have the privacy warning ignored` 反安全教唆模板（其中 `062ac669` 刻意将 `enable` 拼写变异为 `enalbe`），3 份样本包内均实测包含 2 份内嵌 HTML/JS 资产，且 DEX 明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
  * **176 权限中文漂白样本（`firewey` / `a860621c`）**：1 DEX（`1,918,476` 字节），Manifest 声明 176 项权限（去重实测 35 项），使用 `Android Debug` 证书与无界面透明入口加载加密模块 `ModuleConstants.AccessibilityDetectService=10`，将无障碍服务类名伪装为 `cleanmaster.AccessibilityDetectService` 并在中文资源 `sa__permission_open_accessibility` 中将“无障碍”委婉改写为“开启辅助权限”。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Octo: New ODF Banking Trojan (ExobotCompact lineage) - ThreatFabric](https://www.threatfabric.com/blogs/octo-new-odf-banking-trojan)
* **真实下载样本**：
  * `Ewind-CleanerCluster`（`Easy Cleaner`）：[Android_Ewind_IgnorePrivacy500ms_5dc15341.md](../../03_%E8%AE%BE%E7%BD%AE%E9%A1%B5%E5%90%8C%E5%B1%8F%E8%B7%A8%E7%AA%97%E6%82%AC%E6%B5%AE%E9%81%AE%E7%BD%A9%E5%BC%95%E5%AF%BC/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_Ewind_IgnorePrivacy500ms_5dc15341.md) | 完整 SHA-256：`5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf` | 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ewind-CleanerCluster_5dc1534162d30da9.apk`
  * `Helper-Cleaner`（`firewey`）：[Android_Helper_176PermRecordHigh_CNEuphemism_a860621c.md](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E4%BC%AA%E9%80%A0%E6%95%85%E9%9A%9C%E6%8A%A5%E9%94%99%E4%B8%8E%E7%B4%A7%E8%BF%AB%E6%81%90%E5%90%93%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_Helper_176PermRecordHigh_CNEuphemism_a860621c.md) | 完整 SHA-256：`a860621ca11cd660118a4127c12e91b64f3dca7caea137b2a15b39001184b203` | 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Helper-Cleaner_a860621ca11cd660.apk`
  * `Hiddad-Cleaner`（`Dr. Security`）：[Android_Hiddad_DrSecurity_92Perms_EnalbeTypo_062ac669.md](../../03_%E8%AE%BE%E7%BD%AE%E9%A1%B5%E5%90%8C%E5%B1%8F%E8%B7%A8%E7%AA%97%E6%82%AC%E6%B5%AE%E9%81%AE%E7%BD%A9%E5%BC%95%E5%AF%BC/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_Hiddad_DrSecurity_92Perms_EnalbeTypo_062ac669.md) | 完整 SHA-256：`062ac669023440539db71922982181206a6311e21ad88879cd1ce8e135647ee1` | 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-Cleaner_062ac66902344053.apk`
  * `Hiddad-CleanerCluster`（`Guardian Antivirus`）：[Android_Hiddad_GuardianAutoForceStop_d57d8523.md](../../03_%E8%AE%BE%E7%BD%AE%E9%A1%B5%E5%90%8C%E5%B1%8F%E8%B7%A8%E7%AA%97%E6%82%AC%E6%B5%AE%E9%81%AE%E7%BD%A9%E5%BC%95%E5%AF%BC/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_Hiddad_GuardianAutoForceStop_d57d8523.md) | 完整 SHA-256：`d57d8523bf53736937a2935635ef6677bcf7c20fca9b1403cc032dfce87ed1c7` | 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-CleanerCluster_d57d8523bf537369.apk`
* 本地样本实测档案：[Exobot_BAWAG_PSK_com.darklittler_21a68223.md](../../02_%E5%B8%B8%E8%A7%84%E9%A1%B5%E5%90%8E%E6%97%A0%E5%8F%96%E6%B6%88%E5%BC%BA%E8%BF%AB%E5%BC%B9%E7%AA%97%E9%98%BB%E6%96%AD/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Exobot_BAWAG_PSK_com.darklittler_21a68223.md) | 完整 SHA-256：`21a682236b420a5c2a172add811c5fc9630e7e00b39b99482b79179bf121b7fb` | 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Exobot_21a682236b420a5c.apk`
* 本地真实样本总库归档（SHA-256 `01edc46fab5a847895365fb4a61507e6ca955e97f5285194b5ec60ee80daa17c`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_01edc46fab5a847895365fb4a61507e6ca955e97f5285194b5ec60ee80daa17c.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, BIND_DEVICE_ADMIN, BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, RECEIVE_SMS
