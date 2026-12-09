# [sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄 Turla APT macOS 版 Snake/Uroburos 实样：伪装 Install Adobe Flash Player.app 欺骗安装提权）

* **攻击类型**：高危权限诱导与 APT 植入 · 水坑假冒 Adobe Flash Player 更新安装器诱导手动绕过 Gatekeeper 与管理员提权
* **活跃时间与地区**：2017 年 Fox-IT 等安全机构公开披露（Objective-See 归档实样） · 国家级 APT 组织 Turla 针对 macOS 目标的水坑定向攻击（具体受害地区分布未在单包档案披露） · 单个二进制载荷体积 `2,010,428` 字节（约 2.01 MB）
* **涉事软件与样本**：
  * **伪装应用与 Bundle 标识**：`Install Adobe Flash Player.app`（内层可执行文件 `Installdp`） · 档案摘录 `CFBundleIdentifier` 为 `com.addy.InstallAdobeFlash`（与正版 `com.adobe.*` 冲突）
  * **恶意家族**：`Turla-Snake-macOS`（俄罗斯 Turla APT 组织旗舰木马 `Snake` / `Uroburos` 的 macOS 移植版）
  * **签名状态**：完全无代码签名（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）
  * **导入能力与库指纹**：`_dlopen`、`_popen`、`_sysctl`、`_name_get_queue_system_name`、`pthread_mutexattr_*`；静态内嵌 OpenSSL 库字符串
  * **样本 SHA-256**：`b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea`
  * **归档 ZIP SHA-256**：`4d266c828a211d132f377c88c79f315e16e95d1ca87bd65868ee7a517d84769e`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Turla-Snake-macOS_b8ee4556dc09_Snake.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Turla-Snake-macOS_b8ee4556dc09b288.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑劫持与假冒 Flash Player 更新引流

* **行为序列与强迫交互**：
  1. 攻击者通过水坑攻击劫持政务等目标网站，在用户浏览网页时弹出伪造的 Adobe Flash Player 更新提示弹窗或横幅，声称插件缺少最新安全更新、在更新前无法播放内容。
  2. 诱导目标点击下载并解压 `Snake.zip`（内含伪装为 `Install Adobe Flash Player.app` 的木马安装包）。
* **真实诱骗原话 / 界面文案**：

> **【同族报告与实景弹窗界面文案（Fox-IT 同族参考）】**
> * `"Adobe Flash Player is out of date. Click Install to download and install the latest version."`（“Adobe Flash Player 已过期。点击安装以下载并安装最新版本。”）
> * `"This software is required to play Flash content on this Mac."`（“此 Mac 上需要此软件才能播放 Flash 内容。”）

![阶段 1 实景（同序列参考图）：网页弹出伪造「“Adobe Flash Player” is out-of-date」弹窗与右下角 REQUIRED 更新横幅，诱导用户点击 Update / Download Flash 下载恶意安装器](../../../../assets/samples/macos/ref_lab_objsee_flash_dmg_lure.png)

#### 阶段 2：品牌伪装与无签名侧载绕过

* **行为序列与强迫交互**：
  1. 样本通过应用名 `Install Adobe Flash Player.app` 与伪造的 Bundle ID `com.addy.InstallAdobeFlash` 冒充 Adobe 官方组件，但实际完全无任何 Apple 代码签名、公证或 Entitlements。
  2. 用户首次双击会被 macOS Gatekeeper 拦截，需依赖诱导流程促使受害者手动右键打开或在系统设置中放行该未签名安装器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外话术。

#### 阶段 3：安装器交互与系统管理员口令提权

* **行为序列与强迫交互**：
  1. 根据同族公开分析（Fox-IT 报告），伪装安装器展示含经典红色图标与 `Install` / `Cancel` 按钮的安装窗口，引导用户点击 `Install` 继续。
  2. 点击安装后拉起系统原生管理员授权对话框，利用「更新 Flash 插件需要系统权限」的认知惯性诱骗用户输入本地管理员密码完成 `root` 提权（下方附图展示 macOS 系统授权弹窗与辅助功能隐私设置同序列参照）。
* **真实诱骗原话 / 界面文案**：原文未披露安装器/系统弹窗逐字原话（本地单文件二进制未导出 ObjC 弹窗字符串）。

![阶段 3 实景（同序列系统授权弹窗参照）：macOS 系统授权弹窗以伪装系统驱动名「com.apple.audio.driver2」请求更改并提示输入密码允许操作](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列辅助功能权限界面参照）：macOS Security & Privacy → Privacy → Accessibility 面板中伪装系统服务获授予电脑控制权限](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：系统环境探测、动态加载与加密 C2 持久化后门

* **行为序列与强迫交互**：
  1. 提权完成后，植入体调用 `_popen` 执行 shell 安装命令、`_dlopen` 动态加载加密模块、`_sysctl` 与 `_name_get_queue_system_name` 探测系统环境与运行进程，并利用 `pthread_mutexattr_setpshared` 维持多组件共享互斥同步。
  2. 按同族公开剖析，载荷将组件部署至隐藏目录并以 `com.addy.InstallAdobeFlash` 标识注册 `launchd` 后台持久化服务，随后通过端口敲击与加密通道连接 C2 服务器接收远程指令（本样本的 C2 域名与具体路径字符串在编译期加密或剥离，静态不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与签名状态**：
  * 磁盘解包实体 `Installdp` 体积 `2,010,428` 字节，文件头魔数 `cffaedfe07000001`，确认为 64 位 `x86_64` Mach-O 可执行体（`ncmds=17`、`sym_count=6534`）。
  * `code_sig` 字段核验为 `signed=false`、`adhoc=false`、`entitlements=[]`、`certs=[]`，无任何代码签名与权限声明。
* **导入符号表与内嵌库特征**：
  * **关键 API 符号**：`_dlopen`、`_popen`、`_sysctl`、`_name_get_queue_system_name`、`pthread_mutexattr_init`、`pthread_mutexattr_destroy`、`pthread_mutexattr_setpshared`、`pthread_mutexattr_settype`。
  * **内嵌库字符串**：仅明文命中内嵌 OpenSSL 库自带 FAQ 链接（`http://www.openssl.org/support/faq.html`），`objc_classes=[]`、`objc_methods=[]`、`urls=[]`、`high_value_strings=[]`。
* **静态提取边界**：本地落盘文件为单文件 `Installdp`，未同步包含外层 `.app` 的 `Info.plist` 元数据；`Install Adobe Flash Player.app` 与 `com.addy.InstallAdobeFlash` 标识及水坑假更新交互流程来自样本档案记录与 Fox-IT 同族公开报告，C2 与持久化路径需动态沙箱复核。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页链接（本档案基于本地捕获实样静态逆向及既有档案与 Fox-IT 2017 同族研究口径整理）。
* **真实下载样本**：
  * **样本来源池**：`ObjectiveSee_Local`（`Snake.zip`）
  * **样本 SHA-256**：`b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea`（归档 ZIP SHA-256：`4d266c828a211d132f377c88c79f315e16e95d1ca87bd65868ee7a517d84769e`）
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Turla-Snake-macOS_b8ee4556dc09_Snake.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Turla-Snake-macOS_b8ee4556dc09b288.bin`
    * 辅助解包留存：`corpus/samples/unpacked/b8ee4556dc09b288/Installdp`
