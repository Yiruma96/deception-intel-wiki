# [事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏

* **攻击类型**：高危权限诱导 · Android 13+ 受限设置（Restricted Settings）多阶段投递器绕过、仿冒应用/企业 CRM 无障碍诱导、员工凭据窃取与银行设备接管（Device Takeover）
* **活跃时间与地区**：
  * **Octo / Octo2**：家族演进跨 2016 年（`Exobot`）、2019 年（`ExobotCompact`）、2021 年（`ExobotCompact.B` / `Coper`）、2022 年（`Octo`）至 2024 年源码泄露；`Octo2` 于 **2024-09-24** 公开披露，首批在野战役聚焦 **意大利、波兰、摩尔多瓦、匈牙利**（历史 `Octo` MaaS 曾瞄准 **欧洲、美国、加拿大、中东、新加坡、澳大利亚**，2024 年独立样本量居 ThreatFabric 移动威胁监测前列）
  * **Chameleon**：2022-12 首次发现；**2024-07 至 2024-08** 活跃于 **加拿大**（定向攻击拥有国际业务的加拿大连锁餐饮企业员工）与 **欧洲**
* **涉事软件与样本**：
  * **恶意家族与投递器**：`Octo2`（`ExobotCompact` 演进分支，作者代号 `Architect`）、`Octo`、`Chameleon`、`Zombinder`（阶段一捆绑投递器）、受 `BrokewellDropper` 泄露源码影响的阶段一 Dropper
  * **伪装应用与包名**：
    * `Octo2` 战役：`NordVPN`（`com.handedfastee5`、`com.eui_connectivity3`、`com.nfont_systemh`）、`Europe Enterprise` / `"Enterprise Europe Network"`（`com.xsusb_restore3`）、`Google Chrome`（`com.havirtual06numberresources`、`com.eimoverbroadcast64`、`com.adapters_gesturalaf8`、`com.macatwatch89`、`com.pipservice2_supervision`、`com.handed_calculatorj7`）
    * `Chameleon` 战役：伪装企业 CRM 客户端 `Employee CRM`（本地实样包名 `com.stub`），以及伪装银行官方安全证书安装应用
    * 本地 `Octo` 实样：`Chrome`（`com.earlysince27`、`com.freeroad11`）、`Google Chrome`（`com.atlotzowj`）
  * **C2 与外联特征**：`Octo2` 采用基于日期的专有 DGA 域名生成算法及逐请求随机盐（Salt）派生加密密钥；本地 `Chameleon` 实样外联 URL 为 `https://crmlogin.info`
  * **高危权限（本地实样实测）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **报告 IOC 与本地实测样本 SHA-256**：
    * `Octo2` 报告附录 IOC：`83eea636c3f04ff1b46963680eb4bac7177e77bbc40b0d3426f5cf66a0c647ae`（`NordVPN` / `com.handedfastee5`）、`6cd0fbfb088a95b239e42d139e27354abeb08c6788b6083962943522a870cb98`（`Europe Enterprise` / `com.xsusb_restore3`）、`117aa133d19ea84a4de87128f16384ae0477f3ee9dd3e43037e102d7039c79d9`（`Google Chrome` / `com.havirtual06numberresources`）
    * 本地 `Chameleon` 实样：`b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451`（`com.stub` / `Employee CRM`）
    * 本地 `Octo` 实样：`5f3ccbc143370c214b2afcbbb3d54a0f9cdc8e9e09f266800700ea0532353957`（`com.earlysince27` / `Chrome`）、`201247484840a2db692f6f3011312e0b1ff74d31c55ac23f71d149b8c6f0e2b3`（`com.freeroad11` / `Chrome`）、`ca3da13d69ce07ed9b31314f2404f9c6a2235067406b545d7b00517258cee9d6`（`com.atlotzowj` / `Google Chrome`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒消费级应用与企业员工 CRM 定向诱饵）

* **行为序列与强迫交互**：
  1. **Octo2 欧洲战役（2024-09）**：2024 年 `Octo` 源码泄露后，原威胁分子 `"Architect"` 发布升级版 `Octo2` 并向 `Octo1` 订阅者同价提供早期访问，首批在野样本在意大利、波兰、摩尔多瓦和匈牙利落地，批量伪装为 `Google Chrome`、`NordVPN` 及 `"Enterprise Europe Network"`（`Europe Enterprise`）应用图标与名称。
  2. **Chameleon 企业员工定向战役（2024-07 至 2024-08）**：`Chameleon` 在加拿大和欧洲采用罕见的办公应用伪装策略，向餐饮/酒店等 B2C 行业员工分发以国际运营的加拿大连锁餐饮品牌命名的 CRM 客户端（`Employee CRM`），借此入侵可能拥有企业银行账户访问权限的员工移动设备；此外在针对特定金融机构客户的同步战役中，恶意软件伪装成“用于安装银行签发安全证书”的银行安全应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Chameleon` 以国际连锁餐饮品牌的 CRM 员工应用名义引流；针对金融机构客户时，则伪装成用于安装银行安全证书（"masquerading as a security app installing a security certificate released by the bank"）的安全工具。

![阶段 1 实景（报告原图）：ThreatFabric 梳理的 Exobot 至 Octo2 家族演进时间线（2016 Exobot → 2019 ExobotCompact → 2021 Coper → 2022 Octo → 2024 源码泄露与 Octo2 发布）](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-9af514c978_54f4645e.png)

![阶段 1 实景（报告原图）：Octo2 欧洲在野战役伪装样本清单，展示 NordVPN、Europe Enterprise 与 Google Chrome 的仿冒图标、包名及 SHA-256](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-9af514c978_e9a1dc1e.png)

#### 阶段 2：诱导进入与多阶段侧载释放（Zombinder / Dropper 绕过受限设置）

* **行为序列与强迫交互**：
  1. **Octo2 × Zombinder 两阶段释放链**：`Octo2` 战役广泛采用 `Zombinder` 作为第一阶段安装器（Dropper）。用户启动 `Zombinder` 后，应用即刻弹出提示要求安装一个额外的所谓“插件（plugin）”，实际释放并安装 `Octo2` 二阶段载荷，从而绕过 Android 13+ 系统对侧载应用开启无障碍服务的“受限设置（Restricted Settings）”锁定。
  2. **Chameleon 企业 CRM 两阶段释放链**：第一阶段 Dropper（复用泄露的 `BrokewellDropper` 绕过架构）启动后先在 WebView 中呈现仿冒的 CRM 登录界面，索取受害员工的员工编号（Employee ID）；随后弹出要求“重新安装应用（reinstall the application）”的提示框，实际在后台完成绕过 Android 13+ 受限设置的二阶段 `Chameleon` 载荷安装。
  3. **本地 Chameleon 实样（`b8ea7490` / `com.stub`）验证**：该 `3.16 MB` 轻壳样本仅含 `10,396` 字节单 DEX，内置 `assets/iluqsryxvf.html` 与 `com.stub.webview.MainActivity`，声明 `REQUEST_INSTALL_PACKAGES` 权限并外联 `https://crmlogin.info`，真机运行即在 WebView 展示员工登录诱骗页。
* **真实诱骗原话 / 界面文案**：

> **【Zombinder 插件安装诱导】**
> * 原文转述：`Zombinder` 启动后弹窗要求用户安装额外 `"plugin"`（实为 `Octo2` 载荷），借此绕过 Android 13+ 受限设置限制。
>
> **【Chameleon 本地实样 `b8ea7490` 假 CRM 登录界面逐字文案】**
> * `"Hey, Login Now"`（嘿，立即登录）
> * `"Employee ID"`（员工编号输入框占位）
> * `"Next"`（下一步按钮）
> * `"Forgot password?"`（忘记密码？）
> * 原文转述后续步骤：提交后弹出提示要求用户重新安装应用（`"reinstall the application"`），实则触发二阶段恶意包安装。

![阶段 2 实景（本机实拍）：Chameleon 实样 `b8ea7490`（`com.stub` / `Employee CRM`）真机运行多步截图，WebView 展示“Hey, Login Now”、Employee ID 输入框、“Next”与“Forgot password?”假 CRM 登录页](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 3：端内强迫交互、电池优化豁免与无障碍连环催权

* **行为序列与强迫交互**：
  1. **动态权限与后台保活前置索权（本地 `Octo` 实样实测）**：恶意载荷启动后先请求电话拨打/管理与短信收发运行时权限（`ca3da13d`），并借假冒 `Chrome` 身份弹出系统电池优化豁免框要求始终在后台运行（`5f3ccbc1`、`20124748`）。
  2. **应用内分步引导页与跨窗常驻通知催促**：样本通过解密后的二阶段 DEX 或原生页面展示 `"Enable Accessibility Service"` 分步指导界面，明确指示受害者在系统无障碍列表中查找仿冒条目 `'Chrome'` 或 `'Google Chrome'` 并开启开关；同时在系统状态栏驻留高仿警告通知（如 `"Enable service / Chrome"`、土耳其语 `"Servisi etkinleştirin / Google Chrome"`）及悬浮 Toast 提示（`"Enable Chrome service"` / `"Lütfen Google Chrome ayarını etkinleştirin"`）。
  3. **泛化安全话术与拒权循环重弹**：在系统无障碍服务详情页，样本以 `"Enable this service to protect your device"` 等泛化保护设备描述掩盖全屏幕内容读取能力；实测样本 `5f3ccbc1` 在用户点击拒绝返回后，于 2 秒至 10.5 秒内自动重新拉起同一无障碍引导页，形成强迫循环。
* **真实诱骗原话 / 界面文案**：

> **【本地 Octo 实样 `5f3ccbc1` / `20124748` 端内诱导与通知文案】**
> * 电池优化弹窗：`"Let app always run in background?"` / `"Allowing Chrome to always run in the background may reduce battery life."`（允许应用始终在后台运行？允许 Chrome 始终后台运行可能会缩短电池续航。）
> * 应用内引导页：`"Enable Accessibility Service"` · `"Find 'Chrome'"` · `"Set switch ON"` · `"Open Settings"`（启用无障碍服务 · 找到“Chrome” · 打开开关 · 打开设置）
> * 顶部常驻通知与悬浮提示：`"Enable service"` / `"Chrome"`、`"Enable Chrome service"`（启用服务 / Chrome）
> * 无障碍服务说明：`"Enable this service to protect your device"`（启用此服务以保护您的设备）
>
> **【本地 Octo 实样 `ca3da13d`（土耳其语变体）运行时弹窗与通知文案】**
> * 电话与短信权限框：`"Allow Google Chrome to make and manage phone calls?"`（允许 Google Chrome 拨打和管理电话？）、`"Allow Google Chrome to send and view SMS messages?"`（允许 Google Chrome 发送和查看短信？）
> * 顶部通知与底部 Toast：`"Servisi etkinleştirin"` / `"Google Chrome"`（请启用服务 / Google Chrome）、`"Lütfen Google Chrome ayarını etkinleştirin"`（请启用 Google Chrome 设置）
> * 应用内引导页：`"Enable Accessibility Service"` · `"Find 'Google Chrome'"` · `"Set switch ON"` · `"Open Settings"`

![阶段 3 实景（本机实拍）：Octo 实样 `5f3ccbc1`（`com.earlysince27` / `Chrome`）真机运行 UTG 多帧流转，包含电池豁免框、Enable Accessibility Service 引导页、无障碍设置页、常驻通知及拒权后 2s/10.5s 重弹循环](../../../../assets/samples/android/5f3ccbc14337_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Octo 实样 `5f3ccbc1` 单帧高清实景，顶部常驻“Enable service / Chrome”警告通知，前景叠加电池优化弹窗与“Enable Chrome service”悬浮提示](../../../../assets/samples/android/5f3ccbc14337_raw_frame.png)

![阶段 3 实景（本机实拍）：Octo 实样 `20124748`（`com.freeroad11` / `Chrome`）真机运行 UTG 多帧流转，展示电池豁免引导、空白 WebView 跳板、系统无障碍列表与“Enable this service to protect your device”详情页](../../../../assets/samples/android/201247484840_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Octo 实样 `20124748` 单帧高清实景，顶部显示白色“Enable service / Chrome”通知横幅及电池豁免与悬浮提示叠加态](../../../../assets/samples/android/201247484840_raw_frame.png)

![阶段 3 实景（本机实拍）：Octo 实样 `ca3da13d`（`com.atlotzowj` / `Google Chrome`）真机运行 UTG 多帧流转，展示电话/短信索权、“Servisi etkinleştirin”土耳其语通知及英文 Enable Accessibility Service 引导页](../../../../assets/samples/android/ca3da13d69ce_utg_storyboard.png)

![阶段 3 实景（本机实拍，同族跨窗催权机制参照）：`Install-app` 样本在系统无障碍列表页顶部叠加“Update / Attention required”通知卡并弹出后台运行确认框的跨窗并发态](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：凭据窃密、通知屏蔽与设备端远控接管（Device Takeover）

* **行为序列与强迫交互**：
  1. **Chameleon 二次钓鱼与后台键盘记录**：`Chameleon` 完成安装并驻留后台后，向受害员工再次加载一个伪造网站索取员工登录凭据；受害者提交后页面会显示报错信息，与此同时后台运行的 `Chameleon` 利用无障碍权限实施键盘记录（keylogging），持续采集员工账号密码及后续企业网银等敏感输入，供攻击者直接入侵企业银行账户或在地下论坛变现。
  2. **Octo2 推送通知屏蔽与远控盗刷**：
     - **拦截银行通知（`block_push_apps`）**：`Octo2` 初始配置从 C2 接收目标包名清单 `block_push_apps`，一旦检测到列表中目标金融/银行应用发出推送通知，立即截获并隐藏，防止受害者察觉异常交易提醒。
     - **弱网稳定化远控（`SHIT_QUALITY`）**：`Octo2` 在远控屏幕流中新增操作符配置项 `SHIT_QUALITY`；当处于弱网环境时，将传输至 C2 的屏幕截图每像素字节编码减半、转为灰度图像并降低 JPEG 压缩质量，保障设备端接管（Device Takeover / 隐蔽欺诈操作）会话的稳定性与低延迟。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（ThreatFabric 指出 `Chameleon` 在员工提交假网站凭据后会显示一条错误提示消息 `"an error message was displayed"`）。

---

### 真实样本静态逆向与代码对抗特征

* **Octo2 多层原生解密与 C2 抗分析架构（ThreatFabric 披露）**：
  * **多阶段原生库解密链**：`Octo2` 延续并强化了原生代码（native code）保护机制，执行链路包含解密并动态加载一个额外的原生库（native library），由该原生库负责解密恶意主载荷、生成加密密钥并计算 C2 域名。
  * **基于日期的 DGA 与逐请求加盐密钥派生**：放弃静态硬编码 C2 域名与固定密钥，改用基于日期的专有域名生成算法（DGA）动态生成 C2 服务器名称（支持无须重新打包样本即可实时切换/容灾域名），并在每次向 C2 发送请求时携带随机密码学盐值（`"Salt"`），供 C2 端实时派生一致的会话解密密钥。
  * **C2 配置指令特征**：包含 `block_push_apps`（屏蔽指定银行 App 推送通知）与 `SHIT_QUALITY`（弱网灰度低码率远程屏幕流开关）。
* **本地实测样本核心 Manifest 与字节对抗特征**：
  * **Chameleon 存根样本 `b8ea7490`（`com.stub` / `Employee CRM`）**：`minSdk=24`、`targetSdk=31`，体积 `3,162,578` 字节，仅含 `1` 个 `10,396` 字节极简 DEX 与 `17` 个压缩条目，内置 WebView 钓鱼资产 `assets/iluqsryxvf.html`，主活动为 `com.stub.webview.MainActivity`，外联 `https://crmlogin.info`，静态命中 `AccessibilityService` 与 `REQUEST_INSTALL_PACKAGES`。
  * **Octo 样本 `5f3ccbc1`（`com.earlysince27` / `Chrome`）**：`1` 个 DEX（`4,834,232` 字节），声明 `34` 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`；应用标签与无障碍服务标签均复用 `@string/a = Chrome`，空白标签活动 `com.earlysince27.p040j` 隐藏标题，类名混淆为 `siAq`、`QBMyedEjW`、`com.earlysince27.p085d`，加密资产采用 MD5 十六进制命名（`src/AF5EE28C7D99D788F1E2B8A0F...`）。
  * **Octo 样本 `20124748`（`com.freeroad11` / `Chrome`）**：体积 `557,526` 字节，外层仅 `7,188` 字节极简 DEX（声明 `30` 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`），运行期由原生库 `libRmzh.so` 解密约 `450 KB` 高熵二阶段载荷；Activity 名全量短混淆为 `p024y`、`p091e`、`p041x` 等。
  * **Octo 样本 `ca3da13d`（`com.atlotzowj` / `Google Chrome`）**：体积 `521,311` 字节，包含 `17` 个条目、`1` 个极简 DEX 与四架构原生解密库 `libTCqnfQ.so`，声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 及 `READ/RECEIVE/SEND_SMS`；全部组件类名为单/双字符混淆（`p039n`、`p054s`、`p013g` 空标签活动），土耳其语无障碍说明含拼写特征 `"Servisileri"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Octo2 — European Banks Already Under Attack by New Malware Variant (2024)](https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant)
  * [ThreatFabric: Chameleon Is Now Targeting Employees Masquerading as CRM App (2024)](https://www.threatfabric.com/blogs/chameleon-is-now-targeting-employees-masquerading-as-crm-app)
* **真实下载样本**：
  * `Chameleon`（`com.stub` / `Employee CRM`）：[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451/) | SHA-256 `b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451` | 本地路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Chameleon_b8ea74902684_b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Chameleon_b8ea74902684dcce.apk`
  * `Octo`（`com.earlysince27` / `Chrome`）：SHA-256 `5f3ccbc143370c214b2afcbbb3d54a0f9cdc8e9e09f266800700ea0532353957` | 本地路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_5f3ccbc143370c21.apk`
  * `Octo`（`com.freeroad11` / `Chrome`）：SHA-256 `201247484840a2db692f6f3011312e0b1ff74d31c55ac23f71d149b8c6f0e2b3` | 本地路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_201247484840a2db.apk`
  * `Octo`（`com.atlotzowj` / `Google Chrome`）：SHA-256 `ca3da13d69ce07ed9b31314f2404f9c6a2235067406b545d7b00517258cee9d6` | 本地路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_ca3da13d69ce07ed.apk`
