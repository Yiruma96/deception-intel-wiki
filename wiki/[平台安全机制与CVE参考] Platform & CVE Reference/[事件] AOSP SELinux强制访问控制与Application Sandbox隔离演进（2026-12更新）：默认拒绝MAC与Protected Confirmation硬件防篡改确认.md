# [事件] AOSP SELinux强制访问控制与Application Sandbox隔离演进（2026-12更新）：默认拒绝MAC与Protected Confirmation硬件防篡改确认

* **攻击类型**：跨应用沙盒隔离突破对抗与端侧高危权限/界面劫持诱骗（恶意应用绕过 Linux UID/SELinux 底层访问控制，转向无障碍服务 `AccessibilityService`、悬浮窗覆盖 `TYPE_APPLICATION_OVERLAY` 与混淆代理人/公共存储窃密）
* **活跃时间与地区**：2013 年（Android 4.3）至 2026 年 12 月持续演进（AOSP 2026 年按 Q2/Q4 主干稳定发布至 `android-latest-release` 分支；文档分别于 2026 年 9 月 30 日与 2026 年 12 月 1 日更新） · 全球 Android 生态设备 · 覆盖 Android 5.0+ 全系统超 60 个强制访问控制域（`Enforcing` 模式）及 API 24/28/29 沙盒权限边界
* **涉事软件与样本**：Android 开源项目（AOSP）核心安全子系统与系统域（`init`、`installd`、`netd`、`vold`、`zygote`、`mediaserver`、`vendor.img`/`odm.img`/`system.img`、`Context.getExternalFilesDir()`、`MediaStore`、`MediaStore.Downloads`、`ACTION_OPEN_DOCUMENT`、`requestLegacyExternalStorage`、`seccomp-bpf`、Android Protected Confirmation）；本文档为 AOSP 官方安全架构与隔离演进基线，未挂载单一在野恶意样本或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：底层 DAC 与早期沙盒下的跨应用窃密与混淆代理人攻击面

* **行为序列与强迫交互**：
  1. 在 Android 4.3 之前，应用沙盒主要依赖安装时分配的唯一 Linux UID（自主访问控制 DAC），每个应用运行于独立进程并以 UNIX 用户/组 ID 隔离原生代码与运行时环境。
  2. 当部分应用（如邮件客户端等含敏感数据的应用）将私有数据或主目录设置为全局可访问（world-accessible，如 API 24 以前默认主目录权限为 `751`），第三方恶意应用即可直接越界读取敏感文件，并利用**混淆代理人漏洞（Confused Deputy Vulnerabilities）**或共享存储（如 `/sdcard/DCIM` 等公共路径）实施信息泄露与静态数据窃密。
  3. 随着 AOSP 自 Android 4.3 引入 Permissive 模式 SELinux、Android 4.4 对核心域（`installd`、`netd`、`vold`、`zygote`）实施部分强制控制，并在 Android 5.0+ 将全系统超 60 个域全面切换至默认拒绝（Default Denial）的 `Enforcing` 模式强制访问控制（MAC，连拥有 `root`/Linux capabilities 的进程亦受约束，违规尝试记录于 `dmesg` 与 `logcat`），攻击者直接从内核/文件系统层面越权读取他包私有数据的路径被逐步封堵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：每应用 SELinux 沙盒与分区存储收紧迫使攻击重心转向端侧权限诱导

* **行为序列与强迫交互**：
  1. AOSP 持续收紧内核与存储边界：Android 6.0 强化跨物理用户隔离、IOCTL 过滤并极度限制 `/proc` 访问，同时针对 `targetSdkVersion >= 24` 将应用主目录默认 DAC 权限从 `751` 收紧至 `700`；Android 8.0 为全部应用启用 `seccomp-bpf` 系统调用过滤并适配 Project Treble（分离 `vendor.img`/`odm.img` 与 `system.img` 策略以支持独立 OTA 更新）；Android 7.0 拆解单体 `mediaserver` 进程以缩减权限面。
  2. 自 Android 9 起，所有 `targetSdkVersion >= 28` 的非特权应用必须运行在**独立的每应用（per-app）SELinux 沙盒**中，系统显式禁止应用将私有数据设为全局可读或覆盖安全默认值；Android 10 进一步实施存储过滤视图（Scoped Storage），取消对 `/sdcard/DCIM` 等路径的直接原始访问，仅保留 `Context.getExternalFilesDir()` 等包专属路径，要求跨应用共享通过 `ContentProvider`、媒体类通过 `MediaStore`（受 `Storage` 运行时权限控制）、PDF 或 `MediaStore.Downloads` 弱类型文件通过 `ACTION_OPEN_DOCUMENT` Intent 完成（面向 Android 10 的应用需依赖 `requestLegacyExternalStorage` 清单属性或受限权限安装器白名单方可临时豁免）。
  3. 在内核 UID DAC、`seccomp-bpf`、每应用 SELinux 沙盒与分区存储的多重拦截下，传统无权限越界读文件或后台直接篡改他包内存/数据的攻击难以奏效，在野恶意软件被迫全面转向**应用层界面交互诱骗**——通过社工弹窗诱导受害者授予无障碍服务或悬浮窗权限，在系统合法权限框架内“借手”读取屏幕文本并实施自动点击。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * （结合既有档案所述端侧对抗背景）攻击者在底层越界通道被 MAC 与应用沙盒封堵后，常以合规业务、安全控件或金融/政务核验等名义诱导用户主动开启无障碍服务与悬浮窗权限，从而绕过进程隔离在界面层接管交互。

#### 阶段 3：应用层悬浮窗欺骗与无障碍自动点击劫持高敏确认

* **行为序列与强迫交互**：
  1. 恶意应用一旦诱骗用户授予无障碍服务或悬浮窗绘制权限，即便仍处于自身 SELinux 沙盒与独立 UID 进程内，也可监听金融、支付或数字签名应用进入关键确认页的时机。
  2. 攻击者通过在普通 Android 应用框架层叠加伪造确认窗口或篡改交易摘要显示，诱导用户在误判下点击确认；同时后台利用无障碍节点操作在用户无感知的情况下自动触发大额转账或敏感权限授权，企图规避应用沙盒对跨进程数据的直接隔离。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Protected Confirmation 硬件级 TEE 独占交互与未覆盖机型纵深防线

* **行为序列与强迫交互**：
  1. 在支持 **Android Protected Confirmation** 的设备上，高敏交易或关键操作确认文本不再交由易受应用层悬浮窗与无障碍服务影响的主操作系统 UI 渲染，而是转入可信执行环境（TEE）的独占安全显示链路中呈现。
  2. 硬件可信确认要求用户通过物理按键（如电源键/音量键）完成真实按键确认，再由 TEE 使用硬件密钥对确认声明进行签名，使系统层叠加遮挡、屏幕篡改与无障碍合成手势在物理与密码学层面失效。
  3. 对于尚未接入或硬件不支持 Protected Confirmation 的常规 Android 设备，安全审计与端侧检测需重点针对 SELinux/沙盒无法覆盖的应用层 UI 交互面，识别交易确认页期间异常覆盖窗体及无障碍自动化点击链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Security-Enhanced Linux in Android - Android Open Source Project](https://source.android.com/docs/security/features/selinux)
  * [Application Sandbox | Security - Android Open Source Project](https://source.android.com/docs/security/app-sandbox)
