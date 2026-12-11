# [事件] Android TZRat无障碍自配对无线调试与伪Chrome遮罩控屏（Ostorlab）

* **攻击类型**：Android 远程访问木马（RAT） · 无障碍服务（Accessibility Services）诱导授权 + 伪造 Chrome 加载遮罩掩盖无线调试本地自配对及 `scrcpy` 静默控屏
* **活跃时间与地区**：2026-06-01 至 2026-08-07（发现 12 个 TZRat 管理面板，其中 6 个曾位于 `38.22.89[.]117` 不同端口；2026-07-30 Censys 曾在同一 IP 观测到 DarkSword 管理面板） · 2026-09-22（ESET 收到首个样本） · 2026-09-26 与 2026-10-03（罗马尼亚观测到变种） · 2026-09-27（阿联酋观测到变种） · 2026-12-01（ESET 披露报告） · 2026-12-03（Ostorlab 发布分析）｜受感染设备数量较少（非大规模扩散），但样本内置 **38 种语言导航短语库**、**39 种语言无障碍授权请求**、**超 80 种权限与卸载弹窗语言变体**、**25 种语言密码字段关键词**，适配 **12 个 Android UI 版本**并支持 **100 余条远控指令**；未发现经 Google Play 分发，已知版本已被 Google Play Protect 拦截
* **涉事软件与样本**：恶意家族 `TZRat`（无对应 CVE，滥用 Android 11+ 无线调试与无障碍机制；ESET 中等置信度归因于讲中文的逐利行为者） · 伪装应用 `Google Chrome`（`chrome.apk`、`file.apk`；包名含 `tianzeadmin`） · 伪借公司名 `天泽科技`（Tianze Technology）与面板标题 `天泽远控 - 设备管理系统` · 捆绑组件 `libspake2.so`、`scrcpy`、静音音频 `res/raw/ka_silence.wav`、本地按键数据库 `tz_keylog.db`、可信调试设备标识 `tz-admin@android` · C2 与面板域名 `v3.p9a[.]xyz`（WebSocket 信道）、`v5.p9a[.]xyz`、`p9a[.]xyz`、`3z4[.]xyz`、`a2d[.]pw`、`4ad[.]pw`、`13d[.]pw`、`2x1[.]xyz`、`g5k[.]xyz`、`1f46k[.]sbs`、`3gi8r[.]sbs`、`v2.p9a[.]xyz`、`l9t[.]xyz` · 关联 IP `38.22.89[.]117`、`104.21.20[.]181`、`104.21.58[.]190`、`107.148.150[.]50`、`108.165.255[.]120`、`172.66.42[.]223`、`172.67.180[.]220`、`188.114.97[.]9` · 高危权限与能力：无障碍服务、设备管理器（Device Administrator）、`WRITE_SECURE_SETTINGS`（自配对后自行授予）、ADB `shell`（UID 2000，固定端口 `5555`）、摄像头、麦克风、位置、短信、通讯录、通知、文件及应用列表 · SHA-1 哈希（原文未提供 SHA-256）：`782DAA66B0B57CB4D475D0409C1CDB35735E3C03`（`file.apk`）、`043C2EDA6F91DCDAC7E1CD3CE38232E80B416194`（`chrome.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用伪装与无障碍服务诱导授权

* **行为序列与强迫交互**：
  1. 恶意应用以未知的非 Google Play 渠道落地受害者设备（观测于罗马尼亚与阿联酋），在系统内伪装为 `Chrome`。
  2. 应用启动后向受害者展示适配本机语言的无障碍服务（Accessibility Services）开启请求（内置 39 种语言版本），诱导用户主动授予屏幕内容读取与模拟点击权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用以 `"Chrome"` 名义向用户弹出无障碍服务授权请求界面（支持 39 种语言），诱导用户授予 Accessibility 权限（原文未披露逐字诱导文案）。

#### 阶段 2：伪造 Chrome 加载遮罩与无线调试自配对

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，TZRat 在屏幕上绘制一张仿冒 Chrome 加载页面的全屏遮罩图像，遮挡受害者视线。
  2. 在遮罩掩护下，木马后台自动导航至系统设置，连续点击 7 次 `"Build number"` 开启开发者选项，随后开启 `"Wireless debugging"` 并自动确认 `"Always allow"` 信任弹窗；若 UI 导航失败，则将当前屏幕状态发送至 C2 `v3.p9a[.]xyz` 接收后续点击指令。
  3. 木马进入 `"Pair device with pairing code"` 页面读取屏幕显示的 6 位配对码与端口，调用内置 `libspake2.so` 通过本地回环信道连接设备自身 ADB 守护进程完成自配对，将自身登记为可信计算机 `tz-admin@android`。
  4. 配对成功后，TZRat 以 `shell` 用户（UID 2000）身份自行授予 `WRITE_SECURE_SETTINGS`（可重新启用自身无障碍），并将 ADB 固定监听在 `5555` 端口，使其在设备重启、切换 Wi-Fi 或用户关闭无线调试后仍可通过 C2 转发维持开发者会话。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 木马在前景持续覆盖仿冒 Google Chrome 加载页面的遮罩图像（`"an image that mimics a Chrome loading page"`）以掩盖底层系统设置与调试配对交互；原文未披露该遮罩页面的具体文字内容。

#### 阶段 3：`scrcpy` 静默录屏、凭证窃密与远控收割

* **行为序列与强迫交互**：
  1. TZRat 将捆绑的开源投屏工具 `scrcpy` 解压至临时目录，通过已建立的 ADB `shell` 会话在后台启动（仅配置为镜像模式，实际操作由无障碍服务或 `input tap` 完成），经本地 socket 与 C2 WebSocket 信道实时回传屏幕画面。由于不经过应用层的 `MediaProjection` API，因此不会弹出每次录屏授权框，也规避了 Android 15 QPR1+ 状态栏录屏/投屏提示图标（仅在自配对失败时才回退到会弹窗的 `MediaProjection`）。
  2. 木马通过无障碍服务读取各应用界面文本，依据 25 种语言的密码输入框 hint 或 view-id 关键词识别密码，并附带浏览器地址栏 URL 或应用名写入本地 `tz_keylog.db` 后回传 C2；同时从 System UI 键盘捕获锁屏 PIN 码与 3×3 图案密码。
  3. 远控端（管理面板标题为 `天泽远控 - 设备管理系统`）可执行 100 余条指令，包括坐标点击/滑动/手势回放、剪贴板注入、WebView 展示钓鱼页面、采集摄像头/麦克风/定位/短信/通讯录/通知/文件与已安装应用列表、禁用生物识别、发送短信及恢复出厂设置。
* **真实诱骗原话 / 界面文案**：

> **【恶意控制台与 WebView 钓鱼标识】**
> * 管理面板标题：`天泽远控 - 设备管理系统`（关联公司名标识：`天泽科技`）
>
> **【原文转述话术】**
> * 样本支持在 WebView 中向受害者展示钓鱼页面（`"show phishing pages in a WebView"`）以实施二次凭证窃取，原文未披露具体钓鱼页面文案。

#### 阶段 4：设备管理器锁死与反卸载对抗

* **行为序列与强迫交互**：
  1. TZRat 申请并启用设备管理器权限（Device Administrator），同时隐藏应用图标，并以 1% 音量循环播放内置静音音频 `res/raw/ka_silence.wav`，使系统将其识别为正在播放媒体以降低后台被查杀概率。
  2. 当用户尝试进入设置取消设备管理器或卸载应用时，无障碍服务（内置超 80 种语言的弹窗适配）自动点击返回、点击卸载确认框上的 `"Cancel"` 或按下 Home 键强制中断卸载流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主要通过无障碍自动化操作中断卸载与撤权界面）。

---

### 真实样本静态逆向与代码对抗特征

* **关键模块与持久化特征**：
  * 局部回环自配对依赖原生库 `libspake2.so`，配对后在系统中注册可信主机名 `tz-admin@android`，从而取得 UID `2000`（`shell`）权限并解锁 `WRITE_SECURE_SETTINGS` 与固定端口 `5555`。
  * 屏幕镜像通过 `scrcpy` 在 `shell` 上下文运行，绕过应用侧 `MediaProjection` 的权限与状态栏指示器约束。
  * 本地数据与资源标识包括包名关键词 `tianzeadmin`、配置前缀 `tz_config`、凭证库 `tz_keylog.db` 以及媒体保活文件 `res/raw/ka_silence.wav`。
* **端侧高风险状态核查点（Ostorlab 报告披露）**：
  * 系统设置无线调试已配对设备列表中存在异常主机 `tz-admin@android`。
  * 全局配置 `adb_enabled`、`adb_wifi_enabled` 异常开启或 `service.adb.tcp.port` 设为 `5555`。
  * 伪装 Chrome 的第三方包名同时出现在 `device_policy` 设备管理器列表与 `enabled_accessibility_services` 列表中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ostorlab (2026-12-03) — TZRat Android RAT ADB Scrcpy Self-Pairing](https://blog.ostorlab.co/tzrat-android-rat-adb-scrcpy-self-pairing.html)
* [ESET Research discovers new Android malware that secretly streams screens](https://www.eset.com/us/about/newsroom/research/eset-research-android-malware-tzrat-streams-screens)
* [TZRat：警告なしで画面をまるごと覗きみるAndroidマルウェア - Constella Security Japan](https://constella-sec.jp/blog/hobokomo-securitynews/tips-1331)
* [Infosecurity Magazine — New TZRat Android Malware Abuses Debugging to Stream Screens](https://www.infosecurity-magazine.com/news/tzrat-android-malware-screen)
* [TZRat Android Malware Streams Victims' Screens Without a Consent Prompt - eSecurity Planet](https://www.esecurityplanet.com/malware/news-tzrat-android-malware-screen-streaming)
* [TZRat Bypasses Android Protections to Spy on Users - Security Affairs](https://securityaffairs.com/204523/malware/tzrat-bypasses-android-protections-to-spy-on-users.html)
* [RatHat Android Malware Posing as Chrome Abuses Accessibility and Wireless ADB Pairing](https://www.esecurityplanet.com/ja/malware/news-keenadu-android-malware-kaspersky-ja)
