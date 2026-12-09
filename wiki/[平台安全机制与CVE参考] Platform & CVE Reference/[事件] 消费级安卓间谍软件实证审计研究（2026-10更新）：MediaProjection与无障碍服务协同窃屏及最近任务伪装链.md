# [事件] 消费级安卓间谍软件实证审计研究（2026-10更新）：MediaProjection与无障碍服务协同窃屏及最近任务伪装链

* **攻击类型**：Android 消费级间谍软件（Stalkerware） · 高危系统 API 滥用（无障碍服务 + `MediaProjection` 协同窃屏） · 图标隐藏与最近任务伪装持久化
* **活跃时间与地区**：学术论文发表于 2023 年 1 月（*Proceedings on Privacy Enhancing Technologies*, PoPETs 2023(1):207–224，DOI `10.56553/popets-2023-0013`；样本排名快照采集于 2022 年 5 月 5 日，漏洞披露于 2022 年 6 月 14 日） · 全球消费级 Android 监控生态 · 论文引用行业统计指出 2020 年 9 月至 2021 年 5 月间涉间谍软件设备增长 63%（Norton Labs），英国同期增长 93%（Avast）；零售订阅价约 \$30–\$100/月，单个主流厂商据称监控数十万台手机；本研究从前 25 大流行产品中去重筛选出 **14 款独立代表性消费级 Android 间谍软件**开展实证逆向与动态审计
* **涉事软件与样本**：
  * **14 款核心审计样本（名称 · 包名 · APK SHA-1）**：
    * `mSPY`（`core.update.framework`，`4e675734487baaa93533f5c187c376d37ce28eb3`）
    * `Mobile-tracker-free`（`mobile.monitor.child2021`，`3e18637c9576a295b02ab3dc8282eb4ca242942dd`）
    * `Clevguard`（`com.kids.pro`，`e8234174971f4c50964f8b12987f1fa6ce47699a`）
    * `HoverWatch`（`com.android.core.mntw`，`33c12f3fbe2b510ceb3111f8198f974040ab05ba`；同族换壳 `Snoopza`）
    * `Flexispy`（`com.fp.backup`，`7786dc314f8cab968d0c5a310a71601543bea0e`）
    * `Spyic`（`com.sc.spyic.v3`，`37ea4d27e3ac25c48b72d99c1503e56853ce7260`；同族 7 个换壳变体含 `Cocospy`、`Minspy`、`Neatspy`、`Spyier`、`Spyine`、`Spyzie`）
    * `Spyhuman`（`m.mobile.control`，`f567eff3134b04c0efbc14fa6bc4916bb851ae0c`）
    * `TheTruthSpy`（`com.systemservice`，`d421e9a94c742f80e9ff573b73576eaf1bb8dc25`；同族 5 个换壳变体含 `Copy9`、`GuestSpy`、`iSpyoo`、`Mxspy`）
    * `iKeyMonitor`（`com.sec.android.internet.im.service.im20190419`，`f6f807f2ac1b5a423e006a667db15c3f7229c6d`）
    * `Cerberus`（`com.lsdroid.cerberus`，`0345be0287e47224d951cd3644ac0bd7f49e150`）
    * `Spy24`（`net.spy24.wifi`，`24fb89cec42ab67be6b644b62522c89711b53b0`）
    * `Spapp`（`com.monspap.alarm`，`936fa6cf35cf74b5e156d63849188c28de86d0b`）
    * `Meuspy`（`br.com.sistema.aplicativo`，`2eb5bc667a499e44d3c77c9f16c23d278e56e9f7`）
    * `Highstermobile`（`org.secure.smsgps`，`c0d6b1a18a8cc49f7f804451ee992fe0670072ec`）
  * **核心滥用权限与 API**：`AccessibilityService`（无障碍服务）、`MediaProjection`（屏幕捕获）、`DeviceAdministrator`（设备管理器，11/14 款）、`NotificationListenerService`（通知读取，9/14 款）、`SYSTEM_ALERT_WINDOW`（悬浮窗）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Web 门户订购与物理接触侧载部署

* **行为序列与强迫交互**：
  1. 施害方在消费级间谍软件官网注册账号并购买订阅（通常 \$30–\$100/月），随后借助对受害者 Android 手机的短暂物理接触，关闭 Google Play Protect 防护并从官网直接侧载安装官方商店外分发的 APK（全过程无需 Root 权限）。
  2. 其中 3 款应用（`Meuspy`、`Mobile-tracker-free`、`Spy24`）采用独立加载器（Loader App）辅助拉起并部署主监控应用，以解决主包无桌面启动入口（Launcher Activity）的安装启动问题。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：安装向导集中授权与无障碍自动放行 `MediaProjection`

* **行为序列与强迫交互**：
  1. 安装向导统一指引操作者完成四项隐蔽配置：关闭 Google Play Protect、关闭该应用的系统通知、禁用电池优化，并批量授予无障碍服务、通知监听、设备管理器、录音/相机等高危权限，随后登录门户账号绑定目标设备。
  2. **无障碍自动点击放行**：审计发现 **7 款应用**（`Clevguard`、`HoverWatch`、`iKeyMonitor`、`Meuspy`、`Spyhuman`、`Spy24`、`TheTruthSpy`）滥用已获批的 `AccessibilityService` 权限，在程序请求敏感授权（如弹出 `MediaProjection` 录屏确认对话框）时自动模拟点击授权按钮完成静默放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：图标隐藏、最近任务（Recents）伪装与反卸载驻留

* **行为序列与强迫交互**：
  1. **桌面图标隐藏与无害伪装（13/14 款）**：Android 9 及以下通过运行时禁用启动组件隐藏图标；Android 10 起系统限制运行时隐藏，11 款应用改用无害系统风格图标与名称伪装（如 `"Wi-Fi"`、`"SyncService"`、`"InternetService"`，`iKeyMonitor` 还支持自定义图标和名称）；另有 2 款（`Spy24`、`Meuspy`）通过彻底不声明常规 `CATEGORY_LAUNCHER` 入口，在 Android 12 下仍可实现无桌面图标隐身。
  2. **最近任务列表隐藏（12/14 款）**：将临时或透明 Activity 标记为从系统“最近任务（Recents）”视图排除，即使后台短暂拉起界面执行截屏或授权桥接，受害者在多任务切换视图中也无法察觉监控进程痕迹。
  3. **反卸载与保活驻留**：11 款应用注册设备管理器（Device Administrator）禁用“强行停止”按钮（Android 7.1 以下同时禁用“卸载”）；`Cerberus` 会在用户试图取消设备管理或卸载时触发锁屏或覆盖拦截界面，`Mobile-tracker-free` 则弹出需输入操作者密码的阻断界面阻止卸载；全部 14 款应用均借助任务调度、系统广播监听（如开机广播）或无障碍/通知服务实现死灰复燃式保活。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用图标常见伪装名称（原文披露）】**
> * 伪装应用名示例：`"Wi-Fi"`（无线网络，实测 `Spyhuman` 采用）、`"SyncService"`（同步服务）、`"InternetService"`（网络服务）

#### 阶段 4：后台协同窃屏、多模态窃密与云端二次隐私泄露

* **行为序列与强迫交互**：
  1. **协同窃屏**：早期版本及 Android 10 环境下，后台服务通过创建短生命周期的透明 Activity（借 `AccessibilityService` 或 `SYSTEM_ALERT_WINDOW` 绕过 Android 10 后台启动限制）触发 `MediaProjection` 截屏并立即销毁界面；Android 11 起则直接调用无需 Activity 的 `AccessibilityService.takeScreenshot()` 接口完成静默截屏。
  2. **无感音视频与跨应用窃密**：利用 1×1 透明预览、无预览原始帧采集或 1×1 隐形 `WebView` 实现偷拍/视频回传；利用 Android 10 允许无障碍服务并发录音的特性录制 WhatsApp 等第三方语音通话；通过无障碍文本读取（`getText`）记录全机按键与受保护聊天内容，9 款应用亦借通知监听被动抓取消息。
  3. **厂商后端薄弱引发二次泄露**：动态抓包与门户审计暴露出五类高危缺陷——4 款存在明文 HTTP 传输或有缺陷的自定义加密（`TheTruthSpy`、`mSPY`、`Clevguard`、`Flexispy`）；`TheTruthSpy` 因可预测的 6 位递增设备 ID 与鉴权缺失可被跨账号伪造请求窃取他人受害者全量数据；6 款将受害者照片/音频置于无需认证的公开 URL（含时间戳可枚举路径）；4 款在订阅过期或账号删除后仍持续上传或留存可访问媒体；2 款短信远控应用因弱口令/默认密码可被第三方未授权触发（含远程清空手机或回传位置）。研究团队于 2022 年 6 月 14 日向涉事厂商披露漏洞，截至论文发表均未获回应。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **协同窃屏与最近任务隐身机制**：针对 `MediaProjection` 要求关联前台 Activity 的系统约束，样本普遍采用“短生命周期透明 Activity + `android:excludeFromRecents` / `FLAG_ACTIVITY_EXCLUDE_FROM_RECENTS` 标志 + 无障碍自动确认”组合打通静默截屏链路；在 Android 11+ 环境进一步收敛为直接调用 `AccessibilityService.takeScreenshot()`，彻底消除界面切换痕迹。
* **新发现的两类 Android API 滥用**：
  * **隐形浏览器视频回传（`Spy24` 独有）**：以 1×1 像素尺寸将 `WebView` 置为不可见覆盖层，在运行时动态加载远端 JavaScript 版 WebRTC 脚本采集全分辨率摄像头画面，借动态脚本加载规避对 APK 原生相机 API 调用的静态特征检测。
  * **规避 Android 10+ 图标隐藏限制的新手法**：`Spy24` 仅声明面向电视设备的 `LEANBACK_LAUNCHER` 意图，`Meuspy` 仅声明 `ACTION_MAIN` 而不含 `CATEGORY_LAUNCHER`，利用系统对无默认启动入口应用的豁免规则在 Android 12 上持续隐藏桌面图标（向 Google 报告后被归类为非安全漏洞，且因侧载分发不受 Google Play 政策约束）。
* **代码混淆分布**：14 款样本经反编译审计显示，2 款未做混淆（`Highstermobile`、`iKeyMonitor`），9 款采用常规类名/方法名混淆（如 ProGuard 风格），3 款（`Meuspy`、`Spapp`、`Spyhuman`）进一步实施字符串加密混淆（其中 `Meuspy` 使用开源 `paranoid` 字符串混淆工具）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [No Privacy Among Spies: Assessing the Functionality and Insecurity of Consumer Android Spyware Apps - ResearchGate](https://www.researchgate.net/publication/367110564_No_Privacy_Among_Spies_Assessing_the_Functionality_and_Insecurity_of_Consumer_Android_Spyware_Apps)
