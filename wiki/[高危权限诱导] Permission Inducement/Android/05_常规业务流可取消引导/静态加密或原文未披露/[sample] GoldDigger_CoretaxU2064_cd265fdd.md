# [sample] GoldDigger 印尼税务 `CORETAX` 仿冒木马（`com.vwyu.fvdgms` / `cd265fdd`）样本剖析

* **攻击类型**：密码框诱导 · 仿冒印尼新税制门户应用、滥用无障碍覆盖与设备管理器防卸载的 Android 银行木马
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 捕获） · 印度尼西亚（仿冒官方税务门户 `CORETAX`） · 样本全包约 `18.1 MB`，`AndroidManifest.xml` 声明 `47` 项系统权限，含四架构 `libdpt.so` 加壳保护
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger`（关联华语背景 `GoldFactory` 团伙特征）
  * **伪装应用与包名**：应用名 `CORETAX`，包名 `com.vwyu.fvdgms`（`minSdk=26` / `targetSdk=32`），SHA-256 `cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb`
  * **签名证书**：`Common Name: Th, Organizational Unit: 40d48a151b884613b8d45f7cccd5810a, Organization: 40d48a151b884613b8d45f7cccd5810a`
  * **高危权限与登记组件**：Manifest 声明 `47` 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`WRITE_SETTINGS`；原档案另登记组件 `asd.fgh.component.AliasTmpActivity`（`label='\u2064'`）、`AliasGoogleActivity`、`FocusService` 无障碍服务及 `asd.kkalive.com.daemon.receiver.DeviceReceiver`
  * **加壳与原生库特征**：`assets/vwwwwwvwww/` 目录下携带 `x86_64`、`arm64`、`arm`、`x86` 四架构 `libdpt.so` 加壳引擎；原档案另记录原生库 `libgod.so`、`libASDFGHJ.so`、`libwechatbacktrace.so`、`libtrace-canary.so`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GoldDigger_cd265fdd6e67_cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_cd265fdd6e67fc10.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印尼官方税务门户投递与安装

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为印尼官方新税制服务门户 `CORETAX`（包名 `com.vwyu.fvdgms`），利用政务与税务办理场景降低受害者警惕性并诱导下载侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体投放诱导话术。

#### 阶段 2：诱导开启无障碍服务与设备管理器权限

* **行为序列与强迫交互**：
  1. 安装启动后，样本依托 `BIND_ACCESSIBILITY_SERVICE` 与 `BIND_DEVICE_ADMIN` 权限声明（原档案登记其无障碍服务名为 `FocusService`，设备管理广播接收器为 `asd.kkalive.com.daemon.receiver.DeviceReceiver`），诱导受害者在系统无障碍列表与设备管理器界面开启完全控制及防卸载锁屏能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内具体引导文字。

![阶段 2 实景（同序列机制参照）：Android 无障碍服务诱导开启典型真机流转图，依次跳转系统 Accessibility 服务列表、点击目标服务项并弹出「Allow ... to have full control of your device?」全权授权框](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：伪装税务/网银凭据输入页与密码表单收集

* **行为序列与强迫交互**：
  1. 获取 `SYSTEM_ALERT_WINDOW` 与无障碍权限后，样本在仿冒税务或关联移动网银场景中弹出凭据收集表单（本地字符串面命中 `login`，原档案亦记录其 `account_no_number` 提示串直接暴露简体中文密码规则）。
  2. 受害者在看似正规的账号/银行卡核验页面输入登录口令、账户密码或银行卡安全信息后，凭据即被截取外传。
* **真实诱骗原话 / 界面文案**：

> **【样本内部泄露的密码规则提示字符串（`account_no_number`）】**
> * 「请输入6–12位，最少1个字母+数字组合」

![阶段 3 实景（同序列机制参照）：移动网银覆盖层木马渲染的通用 WebView 登录表单参照画面，页面展示「Hey, Login Now」标题、账号输入框与「Next」按钮](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列机制参照）：网银覆写流程串联的银行卡号与 CVV 核验 WebView 覆盖层参照画面，显示「Enter card details」、卡组织标识、「Card number」输入框与蓝色「Continue」按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：不可见别名桌面隐身、短信窃取与持久化驻留

* **行为序列与强迫交互**：
  1. 根据原档案逆向记录，木马在完成初始植入后，可启用休眠活动别名 `asd.fgh.component.AliasTmpActivity`（`label='\u2064'` 零宽不可见数学运算符 Invisible Plus）或 `AliasGoogleActivity`，将桌面图标切换为无文字隐形图标或伪 Google 图标实现桌面隐身与防查杀。
  2. 结合 `READ_SMS`、`READ_CONTACTS`、`WRITE_SETTINGS` 与 `BIND_DEVICE_ADMIN` 权限，持续截获短信验证码与通讯录信息，并维持后台持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地磁盘清单一览与加壳保护边界**：
  * `AndroidManifest.xml` 实测声明 `47` 项权限，直接命中高危权限组合：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`WRITE_SETTINGS`。
  * 样本采用 `libdpt` 商业级/定制加壳保护，包内 `assets/vwwwwwvwww/` 目录下完整配备 `x86_64`、`arm64`、`arm`、`x86` 四架构 `libdpt.so`，导致内层 DEX 核心逻辑在未脱壳状态下无法直接静态反编译展开（字符串面仍可命中 `login`）。
* **原档案登记的深度逆向与团伙指纹**：
  * **Unicode `U+2064` 别名隐身**：主入口之外注册活动别名 `asd.fgh.component.AliasTmpActivity`（`label='\u2064'`）与 `AliasGoogleActivity`，实现无文字桌面别名切换。
  * **原生库与语言特征泄露**：原档案记录内嵌 `libgod.so`、`libASDFGHJ.so`、`libwechatbacktrace.so` 与 `libtrace-canary.so`（腾讯 Matrix 开源性能监控栈）；`allow` 字符串经定制加密并带后缀 `[.WBh]`，而 `account_no_number` 直接保留简体中文密码校验规则 `'请输入6–12位，最少1个字母+数字组合'`，与目标印尼税务场景形成明显的开发语言错位；同时注册 `FocusService` 与 `asd.kkalive.com.daemon.receiver.DeviceReceiver`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告链接（归属事件：`[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md`）。
* **真实下载样本**：
  * **SHA-256**：`cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GoldDigger_cd265fdd6e67_cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_cd265fdd6e67fc10.apk`
