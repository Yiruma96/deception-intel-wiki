# [事件] FakeCall默认拨号器劫持与Snowblind内核seccomp对抗

* **攻击类型**：高危权限诱导 · 语音钓鱼与默认拨号器劫持（FakeCall）、以及滥用 Linux 内核 `seccomp-bpf` 机制绕过反重打包检测的无障碍权限保护对抗（Snowblind）
* **活跃时间与地区**：2024 年初（Promon 获 i-Sprint 提供 Snowblind 样本并于 2024 Q2 发布报告）及 2024 年 10 月（Zimperium 披露新版 FakeCall 变体） · 韩国及东南亚金融市场（Android 平台） · Zimperium 在新波次中捕获 13 个恶意 APK 与 2 个内存动态加载 `.dex` 文件；Snowblind 主要针对东南亚地区银行应用（与前期虚拟化劫持木马 `FjordPhantom` 同一区域高发）
* **涉事软件与样本**：
  * **FakeCall 家族与样本特征**：Zimperium 分析的 13 个恶意 APK 与 2 个动态 `.dex` 文件（历史同源包名 `com.secure.assistant`）；重点监听韩国 SKT 原生拨号器 `com.skt.prod.dialer`，并伪造原生 `com.android.dialer` 通话界面；高危组件含 `OutgoingCallReceiver`、`PhoneListenerService`、`AccessibilityService`、`BluetoothReceiver`、`ScreenReceiver` 及开源 RTMP 推流库 `LibRtmp-Client-for-Android`（`LiveMuxer`）
  * **Snowblind 家族与机制**：通过重打包目标高信任度银行应用植入自定义原生库（Native Library），利用 Linux 内核 `seccomp-bpf`（`CONFIG_SECCOMP` / `CONFIG_SECCOMP_FILTER`，Android 8+ 经 CTS 强制校验支持）拦截 `open()` 系统调用并注入 `SIGSYS` 信号处理器，欺骗银行原生反篡改自检机制，使恶意无障碍服务得以隐蔽驻留
  * **关联系统包与敏感权限**：`com.google.android.permissioncontroller`、`com.android.systemui`（`TYPE_WINDOW_STATE_CHANGED`）、默认电话应用角色（Default Call Handler）、`AccessibilityService`、`MediaProjection` 录屏、相机直播流、SMS 读写及 `OP_READ_SMS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（钓鱼投递与重打包银行应用分发）

* **行为序列与强迫交互**：
  1. **FakeCall 钓鱼诱骗投递 Dropper**：攻击者通过短信钓鱼（Smishing）、二维码钓鱼（Quishing）或移动钓鱼网页诱导受害者下载安装伪装为一阶段释放器（Dropper）的恶意 APK，并由其隐藏二阶段真实载荷的应用图标（Suppress Application Icon）。
  2. **Snowblind 面向东南亚银行应用的重打包投放**：针对部署了「已启用无障碍服务检测」及强原生反篡改防线的东南亚银行业 App，攻击者对正版银行客户端实施重打包（Repackaging），在其中追加一个先于反篡改代码初始化的恶意原生共享库，随后通过侧载渠道诱导受害者安装运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导进入与下载 / 内核 `seccomp` 反检测绕过

* **行为序列与强迫交互**：
  1. **FakeCall 动态加载核心代码躲避静态查杀**：受害者安装并运行 FakeCall 后，二阶段样本在内存中动态解密并加载 `.dex` 文件，同时将 `onAccessibilityEvent()`、`onCreate()` 等核心方法迁移至 Native 层，使静态反编译视图中缺失关键恶意入口逻辑。
  2. **Snowblind 安装 `seccomp-bpf` 过滤器接管反篡改自检**：重打包后的银行 App 启动时，Snowblind 注入的原生库抢先调用 `prctl()` 配置 `PR_SET_NO_NEW_PRIVS` 与 `PR_SET_SECCOMP`（`SECCOMP_MODE_FILTER`），在内核态注册针对目标反篡改库调用地址的 `open()` 系统调用陷阱（返回 `SECCOMP_RET_TRAP` 触发 `SIGSYS` 信号）。当银行 App 的原生反篡改模块读取磁盘 APK 进行完整性校验时，信号处理器将 `open()` 的路径参数篡改指向未修改的原始正版 APK 副本，从而在不触发任何篡改告警的情况下放行后续恶意无障碍窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（切换默认电话应用与无障碍自授权）

* **行为序列与强迫交互**：
  1. **FakeCall 强迫引导设置默认电话应用（Default Call Handler）**：FakeCall 首次启动后弹出提示要求用户将其设为系统默认通话处理程序（并配合 `Request_phoneManager` / `Request_phone_call` C2 指令检查与拉起切换）。一旦获批，木马即联合 `OutgoingCallReceiver` 注册捕获 `android.intent.action.NEW_OUTGOING_CALL` 广播。
  2. **无障碍服务接管系统授权弹窗（FakeCall / Snowblind 共性目标）**：FakeCall 与 Snowblind 均依赖无障碍服务绕过应用安全检测与权限壁垒。FakeCall 的无障碍服务专门监听 `com.google.android.permissioncontroller` 与 `com.android.systemui` 的 `TYPE_WINDOW_STATE_CHANGED` 事件，实现在用户无感或极短瞬间内自动点击确认系统权限弹窗；同时监控原生拨号器 `com.skt.prod.dialer` 防止用户切回其他通话工具。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **默认通话程序授权提示**：FakeCall 启动后向用户弹出设置提示，要求将自身指定为设备的默认电话处理应用（"When launched, the app prompts the user to set it as the default call handler"）。

#### 阶段 4：窃密、通话劫持与收割

* **行为序列与强迫交互**：
  1. **银行外呼去电拦截与伪造通话界面（FakeCall）**：当受害者拨打银行官方电话核实异常时，`OutgoingCallReceiver` 通过 `getResultData()` 读取真实拨号目标并上报 C2，随即调用 `setResultData()` 将外呼号码静默替换为攻击者控制的诈骗号码。与此同时，屏幕弹出仿冒 Android 原生 `com.android.dialer` 的高仿真通话 UI，界面上继续显示**银行真实官方号码**，令受害者在“拨打官方电话”的错觉下主动向假冒客服泄露银行卡号、密码与验证码。
  2. **远程控屏、音视频窃密与无障碍转账（FakeCall & Snowblind）**：FakeCall 的 `PhoneListenerService` 持续通过 HTTPS 与 C2 交互，可执行 30 余项指令（含 `Remote_wakeup` 解锁屏幕并禁用自动锁屏、`Remote_click` 模拟点击指定坐标、`Remote_start` 启动 `MediaProjection` 实时录屏、`Live ON` 通过 RTMP 推流前后摄像头、`Start Record` 录音、`Upload SMS`/`Delete SMS`、`Upload_full_image` 窃取相册原图及 `turnoff_bluetooth` 等）；Snowblind 则在屏蔽了银行 App 无障碍预警弹窗后，借助恶意无障碍服务直接读取登录凭据并静默操控应用执行未授权转账。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **伪造原生拨号器真实号码界面**：受害者拨打金融机构热线时，FakeCall 在去电已被重定向至诈骗号码的同时，于前台呈现仿冒原生 Android 拨号界面的假 UI 并展示真实银行电话号码（"displaying a convincing fake UI that appears to be the legitimate Android’s call interface showing the real bank’s phone number"），配合假客服通话套取敏感财务信息。

![阶段 4 实景（报告原图）：Zimperium 绘制的 FakeCall 完整攻击流图谱，展示安装、授权默认通话程序、C2 待命以及来去电劫持重定向并渲染假 UI 显示银行真实号码的闭环流程](../../../../assets/report_screenshots/p1_perm/zimperium-com-87527027b4_b2784ded.png)

---

### 真实样本静态逆向与代码对抗特征

* **FakeCall 动态 `.dex` 加载与 Native 隐藏**：
  * `AndroidManifest.xml` 中声明的大量 Activity、Service 与 Receiver 在静态反编译 Java/Smali 中缺席，实际由恶意程序在运行时从内存解密加载隐藏 `.dex`；
  * 无障碍服务生命周期与事件回调 `onAccessibilityEvent()`、`onCreate()` 已下沉至原生代码（Native code）实现；
  * 通过 `OutgoingCallReceiver` 监听 `android.intent.action.NEW_OUTGOING_CALL`，配合 `getResultData()` 与 `setResultData()` 完成去电号码的静默读取与在线改写，并监听 `com.skt.prod.dialer` 活动状态。
* **FakeCall C2 通信指令集（`PhoneListenerService` JSON 协议）**：
  * 设备上线（`Connected`）上报包含 `imei`（`Settings.System.getString(..., android_id)`）、`mobileNo`、`signal`、`Battery`、`Network`、`Token`、`defaultPhoneApp`（判断自身是否为默认拨号包）等字段的 JSON；
  * 延续经典指令 19 项（`Load settings`、`Send SMS`、`Delete SMS`、`Upload Contacts`、`Upload CallLogs`、`Upload SMS`、`Delete App`、`Upload Location`、`Start Record`、`End Call`、`Upload AppInfo`、`Live ON`/`Live Switch`/`Live OFF` 调用 `LibRtmp-Client-for-Android`、`Add Contact`、`Delete Contact`、`Delete CallLog`、`Take Pictures`）；
  * 2024 变体新增 13 项指令：`turnoff_bluetooth`、`get_thumbnail_list`（遍历外部存储 `DCIM` 缩略图）、`upload_thumbnail_list`、`Upload_full_image`、`Delete_image`、`Remote_homekey`、`Remote_wakeup`、`Remote_click`、`Request_phoneManager`、`Request_phone_call`、`Remote_start`、`Remote_stop`、`Remote_get_image`。
* **Snowblind 内核 `seccomp-bpf` 反篡改对抗原理（Promon 逆向分析）**：
  * 传统针对 `libc` 的 `open()` GOT Hook 易被自带系统调用实现与内存完整性校验的原生防线识破；Snowblind 改用内核特性 `seccomp-bpf`：先执行 `prctl(PR_SET_NO_NEW_PRIVS, 1)`，再以 `PR_SET_SECCOMP` / `SECCOMP_MODE_FILTER` 挂载检查 `struct seccomp_data` 的 BPF 过滤器；
  * 过滤器**校验系统调用号（如 `open()`）及调用指令来源地址**：仅当 `open()` 发起自目标银行 App 的反篡改原生库地址范围时才返回 `SECCOMP_RET_TRAP`，既避免了拦截全局 `open()` 拖慢性能，又防止 `SIGSYS` 信号处理函数自身执行 `open()` 时触发死循环递归；
  * 触发 `SECCOMP_RET_TRAP` 后，内核向进程发送 `SIGSYS` 信号；恶意 `SIGSYS` 信号处理器（如在 `arm64` 架构下）直接读写线程寄存器上下文，将 `open()` 文件路径参数重定向至磁盘上未受篡改的原始 APK 文件并完成调用，从而无声绕过所有基于代码签名、完整性哈希与混淆的本地自检。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium: Mishing in Motion — Uncovering the Evolving Functionality of FakeCall Malware (2024)](https://zimperium.com/blog/mishing-in-motion-uncovering-the-evolving-functionality-of-fakecall-malware)
  * [Promon: Snowblind — New Android Malware Exploits Built-in Linux Feature (seccomp) (2024)](https://promon.io/app-threat-reports/snowblind)
