# [事件] Android.MagicAd潜伏小米与三星商店50余款游戏突破系统后台弹窗限制及伪扫码器QR-Code Scanner诱导无障碍盗刷案

* **攻击类型**：高危权限诱导与系统限制绕过 · 官方应用商店“短命上架”木马绕过 OEM 后台弹窗限制（`Android.MagicAd`）及短信钓鱼仿冒实用工具诱导开启无障碍服务劫持设备与网银盗刷（`QR-Code Scanner`）
* **活跃时间与地区**：`Android.MagicAd.1` 最早于 2025 年出现，2026 年 6 月 4 日由 Doctor Web 披露，累计混入小米 `GetApps` 与三星 `Galaxy Store` **逾 50 款**游戏与工具（单款上架约 1 个月即下架换壳）；`QR-Code Scanner` 由 Pradeo 于 2022 年 10 月前后捕获披露 · 波及全球 Android 用户
* **涉事软件与样本**：
  * **案例一（`Android.MagicAd.1` / `Android.MagicAd.1.origin`）**：潜伏于小米 `GetApps` 与三星 `Galaxy Store` 逾 50 款游戏及工具应用；无须申请 `SYSTEM_ALERT_WINDOW` 权限即可通过 `Translucent Activity` 强弹广告；涉及靶向系统组件：小米 `Mi Browser`、`Miui SystemUI`、亚马逊 `Amazon Fire TV Home Screen`、vivo `iManager`、`Phonebook`、`Vivo Browser`、`Baidu IME Customized` 及通用系统媒体播放器。
  * **案例二（`QR-Code Scanner`）**：包名 `com.square.boss` · 通过短信钓鱼分发 · 核心诱导权限 `android.permission.BIND_ACCESSIBILITY_SERVICE`；声明权限与广播组件：`QUERY_ALL_PACKAGES`、`QUICKBOOT_POWERON`、`RECEIVE_LAUNCH_BROADCASTS`、`GET_TASKS`、`SYSTEM_ALERT_WINDOW`、`RECEIVE_SMS`、`READ_SMS`、`WRITE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED`、`android.intent.action.BOOT_COMPLETED`、`com.htc.intent.action.QUICKBOOT_POWERON`、`android.intent.action.QUICKBOOT_POWERON`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店短命游戏伪装与短信钓鱼伪工具触达

* **行为序列与强迫交互**：
  1. **案例一（`Android.MagicAd.1`）**：攻击者采取“打一枪换一地”的短命上架策略，将木马藏入逾 50 款游戏与工具应用上架小米官方应用商店 `GetApps`（此前亦曾在三星 `Galaxy Store` 出现）。每款应用通常仅存续约 1 个月便主动下架并由新应用替代，借此躲避过早查杀，同时已安装用户端上的恶意代码仍可长期驻留运行。
  2. **案例二（`QR-Code Scanner`）**：攻击者通过包含钓鱼链接的短信诱导受害者从非官方渠道下载安装名为 `QR-Code Scanner`（包名 `com.square.boss`）的应用。该应用图标与名称看似正常扫码工具，但安装启动后**根本不提供任何二维码扫描功能**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：隐蔽图标驻留或持续通知死循环强索无障碍权限

* **行为序列与强迫交互**：
  1. **案例一（`Android.MagicAd.1`）**：木马运行前先检查运行环境是否安全（检测虚拟机环境、是否属于自然安装 organic installation、感染设备 IP 是否处于恶意软件黑名单等）。确认安全后立即在桌面应用列表中隐藏自身图标，随即创建通知渠道并启动多个持久化后台服务，同时借助任务调度器定期检查并重启服务；在较旧 Android 版本上还会启动虚拟屏幕以防系统中断组件运行。
  2. **案例二（`QR-Code Scanner`）**：应用启动后立即弹出通知催促受害者开启无障碍服务（`android.permission.BIND_ACCESSIBILITY_SERVICE`）。只要用户未点击允许，应用便会**持续不断重复发送相同的权限请求**，形成强迫交互循环直至用户妥协授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（QR-Code Scanner）】**
> * 应用在启动后立即发送通知，催促用户授予无障碍（Accessibility）权限，并在用户拒绝时持续重复推送同一权限请求直至获批。

#### 阶段 3：绕过系统后台弹窗封锁或凭无障碍自授全套权限并锁死退路

* **行为序列与强迫交互**：
  1. **案例一（`Android.MagicAd.1`）**：即便不申请 `SYSTEM_ALERT_WINDOW` 悬浮窗权限且自身窗口已关闭，木马仍根据不同手机厂商选择特定通道从后台唤醒并渲染全屏 `Translucent Activity` 广告横幅：
     * **Intent 唤醒机制（小米 / 亚马逊电视）**：对小米 `Mi Browser` 发送 `PendingIntent` 至 `Android.MagicAd.1.origin` DEX 组件，由浏览器提取并拉起广告（即使非系统版 Mi Browser 在窗口开启期间同样有效）；对 `Miui SystemUI` 与 `Amazon Fire TV Home Screen` 发送唤醒 Intent，分别由系统 UI 回传 Intent 或由桌面直接按包名启动恶意模块。若两次尝试均失败，则退回直接弹窗尝试。
     * **Android Binder 跨进程通道（vivo 设备）**：通过 Android Binder 与 `Parcel` 数据容器向 `iManager`、`Phonebook`、`Vivo Browser`、`Baidu IME Customized` 发送常规 Intent，借系统应用在后台拉起 `Android.MagicAd.origin`。
     * **通用媒体播放器通道（全品牌安卓设备）**：从包内解密音频文件存至工作目录并启动系统媒体播放器，将音量调至最低后接入 Android 全局媒体控制系统，同时注册广播接收器监听按钮点击；随后通过特殊 `adb` 命令模拟用户点击播放器的“录制（record）”按钮并瞬间关闭播放器窗口，借系统媒体接收器触发木马接管控制权并弹出广告。
  2. **案例二（`QR-Code Scanner`）**：一旦无障碍权限获批，`QR-Code Scanner` 立即代为静默批准自身所需的全部剩余敏感权限（包括短信读写发送、获取应用列表、忽略电池优化等），无需用户再次确认；同时利用无障碍服务持续监视系统设置与桌面操作，**彻底阻断用户从桌面或系统设置卸载应用、阻止恢复出厂设置（甚至阻断来自第三方设备的远程重置），并阻止自身进程休眠或关闭，实现开机自启**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持续后台欺诈弹窗变现与自动化网银盗刷及蠕虫式扩散

* **行为序列与强迫交互**：
  1. **案例一（`Android.MagicAd.1`）**：即便是原载体游戏已从 `GetApps` 商店下架，已感染终端仍持续在用户正常使用其他应用时被强行叠弹欺诈广告横幅变现。
  2. **案例二（`QR-Code Scanner`）**：木马首先利用 `QUERY_ALL_PACKAGES` 扫描已安装应用列表，识别设备中是否存在银行或电商类高价值 App；当受害者打开这些应用时，木马通过无障碍权限窃取屏幕显示内容与键盘输入（登录账号、密码、信用卡号等），并拦截短信或通知栏中的一次性动态验证码（OTP），直接绕过除生物识别外的所有认证与支付校验完成盗刷。此外，木马还读取受害者全部通讯录联系人并群发包含钓鱼下载链接的短信，利用熟人号码提升下一轮感染成功率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Android.MagicAd.1` 资源加密与免权弹窗技术栈**：
  * **DEX 隐匿加载**：核心恶意功能位于 DEX 文件中，并隐藏在应用资源目录下的加密 Native 库（`.so`）内，运行时动态解密释放执行（组件检测名 `Android.MagicAd.1.origin`）。
  * **环境反分析校验**：执行展示逻辑前检测虚拟机（VM）环境、校验是否属于自然安装（Organic Installation）及设备 IP 是否命中黑名单。
  * **免 `SYSTEM_ALERT_WINDOW` 后台渲染**：所有广告均作为 `Translucent Activity` 加载覆盖于当前窗口之上；通用绕过方案通过解密内嵌音频、绑定全局媒体控制、监听媒体按键广播并模拟触发 `record` 按键实现跨进程控制权转移。
* **`QR-Code Scanner`（`com.square.boss`）清单权限与自启广播配置**：
  * 核心权限：`android.permission.BIND_ACCESSIBILITY_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.GET_TASKS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.RECEIVE_SMS`、`android.permission.READ_SMS`、`android.permission.WRITE_SMS`、`android.permission.SEND_SMS`、`android.permission.RECEIVE_BOOT_COMPLETED`、`android.permission.QUICKBOOT_POWERON`、`android.permission.RECEIVE_LAUNCH_BROADCASTS`。
  * 持久化自启广播 Action：`android.intent.action.BOOT_COMPLETED`、`com.htc.intent.action.QUICKBOOT_POWERON`、`android.intent.action.QUICKBOOT_POWERON`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android.MagicAd Trojan Concealed in 50+ Xiaomi GetApps & Galaxy Store Games Bypasses OS Background Display Restrictions - Dr.Web](https://news.drweb.com/show/?i=15262&lng=en)
  * [Case Study QR-Code Scanner: Analysis of Phishing-Delivered Malware Exploiting Android Accessibility Services - Pradeo](https://pradeo.com/en/blog/accessibility-services-mobile-analysis-malware)
