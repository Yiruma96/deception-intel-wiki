# [事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan）· 仿冒合法应用侧载 + 弹出设置授权指引诱开无障碍服务（Accessibility Services）+ 覆盖层窃密与短信/通知 OTP 拦截
* **活跃时间与地区**：2025 年上半年（H1 2025，卡巴斯基报告发布于 2025-09-05；关联本地实样捕获于 2025-01-09 至 2026-02-03）· 土耳其（Turkiye）及全球 · 2025 年上半年全球 Android 智能手机用户遭遇攻击同比 2024 年上半年增长 29%、环比 2024 年下半年增长 48%；其中移动银行木马检出安装量同比 2024 年上半年增长近 4 倍（almost four times），环比 2024 年下半年增长超 2 倍（over two times）
* **涉事软件与样本**：
  * **伪装应用**：合法银行应用（banking apps）、实用工具软件（utility software），以及本地实样中仿冒的 `Google Chrome`、`Chrome`、`Chrome Update`
  * **恶意家族**：`Coper`（及同源无障碍授权诱导测试池中关联的 `Hook-Banker` 实样）
  * **本地归档实样与哈希**：
    1. `Coper_2cb003e84f12842e.apk`（`Coper`）：SHA-256 `2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67`（包名 `com.trybirdpene`，应用名 `Google Chrome`，`Android Debug` 证书签发）｜样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_2cb003e84f12842e.apk`
    2. `Coper-Banker_4256c320578bdf2d.apk`（`Coper-Banker`，原始交付名 `Chrome .apk`）：SHA-256 `4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed`｜样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper-Banker_4256c320578b_4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper-Banker_4256c320578bdf2d.apk`
    3. `Coper_dbcf1e78a34e7428.apk`（`Coper`，原始交付名 `e5b7d3d_foto_9W`）：SHA-256 `dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379`｜样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_dbcf1e78a34e_dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_dbcf1e78a34e7428.apk`
    4. `Hook-Banker_c68ac554dc7b0c8f.apk`（`Hook-Banker`，原始交付名 `44.apk`）：SHA-256 `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df`｜样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_c68ac554dc7b_c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_c68ac554dc7b0c8f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与侧载投递

* **行为序列与强迫交互**：
  1. 攻击者在土耳其（Turkiye）等地向 Android 智能手机用户分发伪装成合法银行应用、实用工具软件或 `Google Chrome` 浏览器更新的恶意 APK 文件（官方应用商店之外的侧载渠道为主要投递向量之一）。
  2. 在本地实样中，投递文件采用诸如 `Chrome .apk`、`e5b7d3d_foto_9W` 等伪装或诱导文件名，并在应用图标与标签上直接冒用 `Google Chrome` 或 `Chrome`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者将 `Coper` 银行木马伪装为合法银行应用（banking software）或实用工具软件（utility software），在当地生态中面向受害者推送侧载安装。

#### 阶段 2：安装启动与运行时敏感权限索取

* **行为序列与强迫交互**：
  1. 受害者侧载并启动伪装应用后，木马首先通过动态加载或原生库解密二阶段载荷，同时在系统层面连续弹出危险权限授权请求（如管理通话权限与收发/查看短信权限），配合应用自绘的“开启短信权限以使用消息功能”前置说明页诱导用户点击 `Allow`（允许）。
  2. 在本地实样 `2cb003e84f12` 的动态运行记录中，应用在连续申请通话与短信权限后，即在通知栏持久置顶一条伪装为 `Google Chrome` 的土耳其语通知横幅，即使切换至其他界面（如假冒或引导的 Google Calendar 欢迎页）仍反复置顶提示用户点击跳转。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍仿冒应用授权说明与通知横幅原话（`dbcf1e78a34e` 与 `2cb003e84f12`）】**
> * `"SMS — Send and receive SMS messages"` / `"SMS access required for messaging features"`（短信——发送和接收短信 / 消息功能需要短信访问权限）
> * `"Servisi etkinleştirin"` / `"Google Chrome"`（请启用服务 / Google Chrome）

![阶段 2 实景（本机实拍）：Coper 实样 4256c320578b 仿冒 Chrome 弹出系统通话管理权限请求框](../../../../assets/samples/android/4256c320578b_emu_step1.png)

![阶段 2 实景（本机实拍）：Coper 实样 dbcf1e78a34e 仿冒 Google Chrome 在应用内短信权限提示页上方触发系统短信权限弹窗](../../../../assets/samples/android/dbcf1e78a34e_emu_step1.png)

#### 阶段 3：应用内分步设置指引诱开无障碍服务

* **行为序列与强迫交互**：
  1. 用户点击顶部 `Servisi etkinleştirin` 通知或进入应用引导流后，木马展示分步无障碍服务授权指引页面，明确指示用户点击 `Open Settings` 跳转系统无障碍列表、在已下载服务列表中找到以 `Google Chrome` 命名的服务项并打开开关。
  2. 若用户未完成授权或返回，应用底部反复弹出土耳其语 Toast 提示催促激活，并持续切回 `Enable Accessibility Service` 引导页施压；一旦开启无障碍权限，木马即可结合所声明的设备管理器（Device Admin）与通知监听权限实现自保防卸载与自动化点击授权。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍端内分步无障碍引导页与底部催促弹窗原话（`2cb003e84f12`）】**
> * `"Enable Accessibility Service"` / `"Find 'Google Chrome'"` / `"Set switch ON"` / `"Open Settings"`（启用无障碍服务 / 找到“Google Chrome” / 将开关设为开启 / 打开设置）
> * `"Lütfen Google Chrome ayarını etkinleştirin"`（请启用 Google Chrome 设置）

![阶段 3 实景（本机实拍）：Coper 实样 2cb003e84f12 动态运行 UTG 流转（通话与短信索权 → 土耳其语置顶通知 → 分步无障碍授权指引页及底部提示）](../../../../assets/samples/android/2cb003e84f12_utg_storyboard.png)

#### 阶段 4：覆盖层窃密与 OTP 截获

* **行为序列与强迫交互**：
  1. 取得无障碍服务、短信读写/接收及通知监听权限后，`Coper` 对目标银行及金融应用实施敏感金融与个人数据窃取（原文指出 Coper 专为窃取敏感财务与个人信息而设计）。
  2. 结合木马静态清单申报的短信收发/广播与通知监听能力，拦截并外传银行一次性验证码（OTP）及登录凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地归档实样 `Coper__2cb003e84f.apk`（SHA-256：`2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67`）静态逆向实证**：
  * **基础信息与签名**：APK 体积 `521,323` 字节，包名 `com.trybirdpene`（与所冒充的 `Google Chrome` 品牌完全无关），`targetSdk=30`，签名证书主体为 `CN=Android Debug, OU=Android, O=Unknown, L=Unknown, ST=Unknown, C=US`。
  * **高敏权限与系统组件声明（共 29 项权限）**：在 `AndroidManifest.xml` 中同时声明 `BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService`）、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS` 与 `READ_PHONE_STATE`。
  * **身份伪装与同源土耳其语拼写特征**：无障碍服务 `android:label` 通过 `@string/a` 直接复用应用显示名 `Google Chrome`，并配置面向土耳其语用户的无障碍服务描述字符串 `Erişebilirlik Servisileri Etkinleştirme`。
  * **原生库解密与类名全量随机化**：APK 仅包含 1 个 `classes.dex` 及 4 套 ABI 原生共享库（`lib/arm64-v8a/libfGzsoGwEb.so`、`armeabi-v7a`、`x86`、`x86_64`），真实二阶段载荷加密存储于 `res/raw` 资源中并在运行期由原生 `.so` 解密加载；一阶段类名与组件名采用全量随机化命名（如 `p067f`、`p084t`、`p084d`、`p098p`、`p054t`、`XDfabYriJQnd`、`qozuqxiyiripeynm`、`jtldryhvhihtez`）。
* **同批其余本地实样容器与动态库特征**：
  * `4256c320578bdf2d`（`297,299` 字节）：含 `16` 个条目、单个 `classes.dex` 及 4 套 ABI 原生库 `libvixt.so`（动态运行实拍确认弹出 `Allow Chrome to make and manage phone calls?`）。
  * `dbcf1e78a34e7428`（`1,172,695` 字节）：含 `19` 个条目、单个 `classes.dex`、4 套 ABI 原生库 `libuoIN.so` 与 `META-INF/ANDROIDD.RSA` 签名文件（动态运行实拍确认弹出 `Allow Google Chrome to send and view SMS messages?`）。
  * `c68ac554dc7b0c8f`（`5,582,002` 字节）：`Hook-Banker` 归档 APK 容器（与本案同处 Android 权限诱导研究样本池）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky: Attacks on Smartphones Increased in H1 2025](https://www.kaspersky.com/about/press-releases/kaspersky-report-attacks-on-smartphones-increased-in-the-first-half-of-2025)
* **真实下载样本**：
  * `Coper_2cb003e84f12842e.apk`（`Coper`）：SHA-256 `2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_2cb003e84f12842e.apk`
  * `Coper-Banker_4256c320578bdf2d.apk`（`Coper-Banker`）：SHA-256 `4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper-Banker_4256c320578b_4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper-Banker_4256c320578bdf2d.apk`
  * `Coper_dbcf1e78a34e7428.apk`（`Coper`）：SHA-256 `dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_dbcf1e78a34e_dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_dbcf1e78a34e7428.apk`
  * `Hook-Banker_c68ac554dc7b0c8f.apk`（`Hook-Banker`）：SHA-256 `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hook-Banker_c68ac554dc7b_c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook-Banker_c68ac554dc7b0c8f.apk`
