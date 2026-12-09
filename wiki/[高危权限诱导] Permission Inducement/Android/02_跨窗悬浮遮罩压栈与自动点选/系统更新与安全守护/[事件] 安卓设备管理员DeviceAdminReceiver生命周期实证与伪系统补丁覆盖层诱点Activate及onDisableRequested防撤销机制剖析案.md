# [事件] 安卓设备管理员DeviceAdminReceiver生命周期实证与伪系统补丁覆盖层诱点Activate及onDisableRequested防撤销机制剖析案

* **攻击类型**：高危权限诱导 · 覆盖层点击劫持（Tap-jacking）、设备管理员防撤销驻留与锁屏勒索
* **活跃时间与地区**：2013–2019 年（ESET 2017 白皮书追踪 2013–2017 年安卓勒索木马演进，LiveGrid 显示安卓勒索检测同比增幅超 50%，其中 `Android/Lockerpin` 72% 感染集中于美国、`Android/LockScreen.Jisut` 2016 年检测量翻倍并广泛波及中国；ACM MobiCom '19 对 39,459 款应用开展大规模实证并于 2019 年 2 月 11 日向 Google 负责任披露，2 月 22 日获评中等严重性） · 全球（重点波及美国、俄罗斯、乌克兰、中国及欧洲）
* **涉事软件与样本**：
  * 实证测绘规模（MobiCom '19）：39,459 款应用（20,467 恶意 + 18,992 良性）中检出 4,135 款设备管理员（DA）应用，静态工具 DAAX 标记 691 款疑似抗卸载应用（DDA），经至少 3 台真机动态核验确认 **578 款真实 DDA 应用**（468 款恶意 + 110 款良性，含多款 Google Play 在架应用），细分 `DDA-Reset` 244 款、`DDA-Hide` 7 款、`DDA-Expert` 327 款，归纳出 15 个恶意 DDA 家族；
  * 恶意家族与样本：`Android/Lockerpin`（伪装成人视频播放器）、`Sberbank_Online`（`krep.itmtd.ywtjexf-1.apk` / Krep）、`com.android.system.admin`（`DDA-Hide` 隐藏家族）、`Android/LockScreen.Jisut`（`Hello World` / `log-amd-Jisut`）、`Android/Simplocker`、`Android/Koler`、`Android/FakeAV.B`（Android Defender）、`Android/FakeAV.E`（伪装 PornHub / Avast）、`Android/Charger`（Google Play 伪装省电应用 `EnergyRescue`）、`Dowgin`、`Fusob`，以及 `Adobe Flash Player`（152 样本）、`Installation`（102 样本）、`Adobe Flash Player core`（11 样本）等 DDA 家族；
  * 涉事良性/在架 Google Play 应用（实证确认 DDA 行为）：Check Point Capsule Connect（`com.checkpoint.CloudConnector`，已下架）、Mobile Tracker（`com.nav.mobile.tracker`，100 万+ 安装，已修复）、AppLock（`com.domobile.applock`，1 亿+ 安装，已修复）、MaaS360 MDM（`com.fiberlink.maas360.android.control`，100 万+ 安装，已修复）、SAP Mobile Secure（`com.Android.Afaria`）、Habyts Agent（`com.habyts.agent`）、Bandwidth Meter；
  * 核心权限与接口：`android.permission.BIND_DEVICE_ADMIN`、`DeviceAdminReceiver` 回调（`onDisableRequested()`、`onDisabled()`）、`ACTION_ADD_DEVICE_ADMIN`、`DevicePolicyManager`（`lockNow()`、`resetPassword()`、`wipeData()`）、系统悬浮窗。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：色情影音、安全补丁或工具诱饵分发落地

* **行为序列与强迫交互**：
  1. 攻击者通过第三方站点、钓鱼邮件链接或二次打包，将勒索与窃密木马伪装为成人视频播放器（`Android/Lockerpin`、`Android/FakeAV.E`）、Flash 插件（`Adobe Flash Player` 家族）、银行客户端（`Sberbank_Online`）或系统更新/省电工具（Google Play 渗入样本 `EnergyRescue` / Charger）诱骗用户安装。
  2. 为逃避静态审查，部分变体采用轻量级下载器跳转投递，或将加密载荷隐藏在 `assets/` 资源目录内于运行时解密释放。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪系统补丁覆盖层对位劫持 Activate 点击（Tap-jacking）

* **行为序列与强迫交互**：
  1. 早期恶意家族直接拉起 `ACTION_ADD_DEVICE_ADMIN` 弹窗诱骗用户主动激活；演进后的 `Android/Lockerpin` 采用双层覆盖点击劫持（Tap-jacking），在底层系统设备管理员激活确认框之上精准叠加一层伪造的「更新补丁安装」前景窗口。
  2. 攻击者将假窗口中的 `Continue` 按钮严丝合缝对齐底层系统真实的 `Activate` 按钮坐标，受害者误以为在推进正常补丁安装而点击，实际在不知情中授予了设备管理员权限。
* **真实诱骗原话 / 界面文案**：

> **【`Android/Lockerpin` 覆盖层诱骗界面文案】**
> * 窗口标题：`"Update patch installation"`（更新补丁安装）
> * 劫持对位按钮：`"Continue"`（继续，精准覆盖于底层系统设备管理器 `Activate` 激活按钮上方）

#### 阶段 3：滥用 `onDisableRequested()` 回调与隐藏漏洞阻挠撤销卸载

* **行为序列与强迫交互**：
  1. Android 机制要求卸载设备管理员应用前必须先在系统设置中停用其管理员状态，此过程会回调应用的 `onDisableRequested()` 以获取停用提示，并在约 5 秒的 `stopAppSwitch()` 窗口后由用户确认撤销。
  2. MobiCom '19 实证揭示了三类「不死设备管理员（DDA）」对抗手法：
     * **`DDA-Reset`（不可逆抗撤销）**：恶意样本（如 `Sberbank_Online`、`log-amd-Jisut`）在 `onDisableRequested()` 回调中结合锁屏循环、透明覆盖窗或延迟返回拖过系统 5 秒切换保护期，随即切出新界面销毁系统的停用确认框，或直接重置未知锁屏密码、高频发送停用广播导致系统设置崩溃，迫使受害者只能恢复出厂设置。
     * **`DDA-Hide`（设置列表隐身）**：样本（如 `com.android.system.admin`）利用系统设置仅展示「已激活且已启用标准动作」列表的缺陷，伪造非标准 Intent Action 或配置不可见属性，使其具备管理员特权却从系统设备管理员列表中完全隐身。
     * **`DDA-Expert`（高门槛干扰与反复重激活）**：样本（如 `Android/Lockerpin`、`Dowgin`、`Adobe Flash Player core` 及部分管控类应用）在用户尝试撤销时重新叠加伪补丁窗口诱骗再次激活、持续弹窗响铃逼迫重新授权、尝试终止 `com.android.settings` 及杀软进程（ESET、Avast、Dr.Web），或弹出伪造密码校验框迷惑普通用户。
* **真实诱骗原话 / 界面文案**：

> **【`Adobe Flash Player core` 家族阻挠撤销弹窗文案】**
> * `"Please enter password of local storage for deleting Adobe Flash Player plugin"`（请输入本地存储密码以删除 Adobe Flash Player 插件）
>
> **【原文转述话术】**
> * `Android/Lockerpin` 在用户尝试停用设备管理员时通过回调再次叠加伪造覆盖窗口，诱导点击 `Continue` 重新激活特权。

#### 阶段 4：锁屏改密、文件加密与恐吓勒索收割

* **行为序列与强迫交互**：
  1. **警务恐吓与随机改密锁机（`Android/Lockerpin`、`Android/Koler`）**：冒充 FBI 或当地执法机构指控受害者浏览违禁色情内容，勒索 500 美元；`Lockerpin` 在延迟后调用设备管理员接口将锁屏 PIN 强行重置为随机 4 位数字（且不回传攻击者），无 Root 或 MDM 管理时仅能恢复出厂设置清库。
  2. **假杀软连环弹窗与强制锁屏（`Android/FakeAV.B` / `FakeAV.E`）**：展示伪造扫描结果并高频弹窗干扰正常使用，`Android Defender` 在 6 小时后强制全屏锁定并索要 89.99 美元（同时明文窃取信用卡信息）；`FakeAV.E` 则以设备危险被锁为由要求购买 Pro 版或缴纳 100 美元罚款。
  3. **文件加密与本土化勒索（`Android/Simplocker`、`Android/LockScreen.Jisut`、`Android/Charger`）**：`Simplocker` 加密存储卡内的照片、文档、视频及压缩备份并索要 200–500 美元（MoneyPak / MoneXy / QIWI）；`Jisut` 在中国地区通过中文语音勒索 40 元人民币、附带 QQ 号与支付二维码或设置戏弄式锁屏界面；`Charger` 经 HTTP 远控锁机并索要 0.2 比特币。
* **真实诱骗原话 / 界面文案**：

> **【`Android/FakeAV.E` 假杀软恐吓文案】**
> * `"checked for viruses"`（需先进行病毒检测）
> * `"device is in danger and is now blocked for security reasons"`（设备处于危险状态，出于安全原因已被锁定）
>
> **【`Android/Simplocker` 冒充 NSA 勒索文案】**
> * `"attending forbidden pornographic sites"`（访问违禁色情网站，并索要 500 美元赎金）
>
> **【`Android/LockScreen.Jisut` 锁屏戏弄与勒索文案】**
> * `"Off, you are dead!"`（关机，你死定了！）
> * `"Please click the button below 1000 times"`（请点击下方按钮 1000 次，按钮文字 `"I am an idiot"`）
>
> **【原文转述话术】**
> * `Android/Lockerpin` 展示伪造 FBI 警告页面，以浏览和持有违禁色情材料为由要求支付 500 美元赎金；`Jisut` 语音变体通过中文女声「祝贺」受害者中招并索要 40 元人民币解锁。

---

### 真实样本静态逆向与代码对抗特征

* **`DeviceAdminReceiver` 生命周期信任缺陷**：Android 传统设备管理员撤销流程将不受信任的第三方应用回调（`onDisableRequested()`、`onDisabled()`）置于关键路径上，导致恶意代码得以借用 `lockNow()`、`resetPassword()`、延迟休眠、透明悬浮窗或新 Activity 跳转抢占焦点，瓦解 `stopAppSwitch()` 的 5 秒防干扰保护窗口；而列表展示逻辑对标准 Action 的依赖则衍生出 `DDA-Hide` 隐身机制。
* **自动化静态检测与系统演进防护**：
  * **静态分析框架（DAAX）**：结合清单解析与字节码控制流/逆向数据流分析，依次核查设备管理员接收器实现、激活意图、撤销回调返回值、对话框销毁/阻断行为及停用后强制重激活逻辑，在 39,459 款应用评测中取得 83.7% 精确率、86% 召回率（84.8% F1，单应用分析中位耗时 205 秒）。
  * **平台级纵深缓解**：Android 7.1 起支持在设置内直接卸载设备管理员应用，Android 8.0 引入常驻悬浮窗通知以便用户撤销覆盖层，Android 9/10 起逐步弃用传统设备管理员并转向 Android Enterprise；从架构根治还需在设置列表强制暴露全部持权应用，并将撤销警示改为静态声明文本，彻底将第三方应用代码移出权限撤销关键路径。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Device Administrator Use and Abuse in Android: Lifecycle, onDisableRequested & Detection Characterization - ResearchGate](https://www.researchgate.net/publication/336456839_Device_Administrator_Use_and_Abuse_in_Android_Detection_and_Characterization)
  * [Trends in Android Ransomware: Covert Tap-Jacking 'Update Patch Installation' Over Device Admin Activate Button - ESET White Paper](https://web-assets.esetstatic.com/wls/de/dokumente/white-papers/ESET_Trends_2017_in_Android_Ransomware.pdf)
