# [事件] ESET披露TZRat安卓银行远控木马（2026-12）：滥用无线ADB配对scrcpy隐蔽投屏与无障碍控屏及MediaProjection回退链

* **攻击类型**：Android 金融远控木马（RAT） · 无障碍服务滥用 + 无线 ADB 自配对与 `scrcpy` 隐蔽投屏（含 `MediaProjection` 回退）
* **活跃时间与地区**：2026 年 9 月发现（外部样本源 2026-09-22，实网部署见于 2026-09-26 至 2026-10-03；Censys 显示 12 个管理后台活跃于 2026-06-01 至 2026-10-01），2026 年 12 月 1 日披露 · 受害设备分布于罗马尼亚与阿联酋（高置信度指向中文背景团伙）
* **涉事软件与样本**：
  * **恶意家族**：`TZRat`（检出名 `Android/Spy.TZRat.A`，内部前缀 `tz-admin`、`tz_config`、`tz_keylog.db`、包名含 `tianzeadmin`，管理后台名为 `天泽远控 - 设备管理系统`，代码含 `天泽科技` 字样）
  * **伪装载体**：默认伪装为 `Chrome` 浏览器（亦内置指令支持切换为计算器、系统设置或全透明图标）；从未上架 Google Play
  * **已知样本（SHA-1）**：`file.apk`（`782DAA66B0B57CB4D475D0409C1CDB35735E3C03`）、`chrome.apk`（`043C2EDA6F91DCDAC7E1CD3CE38232E80B416194`）
  * **C2 与管理面板**：样本硬编码注册/WebSocket 地址 `https://v3.p9a[.]xyz`（IP `188.114.97[.]9`，Cloudflare）；关联 12 个管理面板域名（含 `v5.p9a[.]xyz`、`3z4[.]xyz`、`a2d[.]pw`、`4ad[.]pw`、`13d[.]pw`、`2x1[.]xyz` 解析至 `38.22.89[.]117`，曾与 iOS 漏洞链 DarkSword 管理后台同 IP 不同端口共存；以及 `g5k[.]xyz`、`1f46k[.]sbs`、`3gi8r[.]sbs`、`v2.p9a[.]xyz`、`l9t[.]xyz`、`107.148.150[.]50`）
  * **硬编码诱导落地页**：罗马尼亚加密货币购买网站英文版 `https://coindisco[.]com/buy/crypto/romania`
  * **高危权限与组件**：无障碍服务（Accessibility Services）、设备管理员（Device Administrator）、`WRITE_SECURE_SETTINGS`、无线调试 ADB（`tz-admin@android`）、内嵌 `libspake2.so` 与 `scrcpy`、`MediaProjection` 回退投屏

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非官方渠道分发与浏览器伪装安装

* **行为序列与强迫交互**：
  1. 攻击者通过非 Google Play 渠道向罗马尼亚与阿联酋用户投递伪装为 `Chrome` 浏览器的恶意 APK（`chrome.apk` / `file.apk`），ESET 尚未确认具体初始分发媒介。
  2. 受害者完成侧载安装并启动应用，进入初始化引导流程。
* **真实诱骗原话 / 界面文案**：原文未披露安装前引流阶段具体话术。

#### 阶段 2：伪装 Chrome 界面诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 启动后，TZRat 弹出高仿“Chrome”设置引导卡片（内置 39 种语言版本），以获得更流畅体验为由诱导用户前往系统设置开启无障碍服务。
  2. 页面展示“Settings → Accessibility → Enable”三步图示，并给出约 10 秒完成的操作提示及蓝色高亮按钮引导跳转。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Chrome 无障碍引导界面原文（据报告实景图）】**
> * 顶部标签：`"SETUP"`（设置）
> * 主标题：`"Enable Accessibility"`（启用无障碍功能）
> * 副标题：`"Turn on accessibility in Settings for a smoother experience."`（在“设置”中开启无障碍功能以获得更流畅体验。）
> * 应用卡片：`"Chrome / Installed apps"`（Chrome / 已安装的应用）
> * 引导提示框：`"Find Installed apps or Downloaded services, then enable \"Chrome\""`（找到“已安装的应用”或“已下载的服务”，然后启用“Chrome”）
> * 按钮与页脚：`"Go to Enable >"`（前往启用 >） / `"Once · about 10 seconds"`（仅需一次 · 约 10 秒）

![阶段 2 实景（报告原图）：TZRat 伪装 Chrome 诱导开启无障碍服务的界面截图（ESET Figure 1）](../../../../assets/report_screenshots/p1_perm/www-eset-com-89a065bbd0_8bb2c4d5.png)

#### 阶段 3：假加载/假系统更新遮罩掩护下的无线 ADB 自配对与提权

* **行为序列与强迫交互**：
  1. 一旦获得无障碍权限，TZRat 立即在屏幕前台盖上伪造的 Chrome 加载页（配置完成后跳转至硬编码的加密货币购买页面 `coindisco[.]com/buy/crypto/romania`），或在后续操作中覆盖假系统更新、电量极低警告或纯黑遮罩（`cover_start`）。
  2. 在遮罩掩护下，木马调用内置覆盖 38 种语言与 12 种 Android UI 版本的词库，利用无障碍点击自动进入“设置 → 关于手机”，连续点击 7 次“版本号”解锁开发者选项。
  3. 自动开启“无线调试（Wireless debugging）”并点击确认框中的“始终允许（Always allow）”，随后进入“使用配对码配对设备”，读取屏幕显示的 6 位配对码与端口号。
  4. 木马在手机本地回环通道上冒充开发者电脑端，调用内置的合法 `libspake2.so` 完成 SPAKE2 加密握手，将自身配对为受信任设备 `tz-admin@android`，由此获得 `UID 2000` shell 权限。
  5. 借助 shell 权限，木马静默授予自身 `WRITE_SECURE_SETTINGS` 权限以随时自动重开被关闭的无障碍服务，并将 ADB 守护进程切换至固定端口 `5555` 常驻监听，再通过 C2 通道中继实时开发者会话。
* **真实诱骗原话 / 界面文案**：

> **【覆盖层遮罩文案类型】**
> * 后台自动化提权期间向受害者展示伪造的 `"Chrome"` 加载画面、虚假系统更新界面、虚假 `"battery critically low"`（电量严重不足）告警或纯黑屏遮罩。

#### 阶段 4：`scrcpy` 静默投屏、双通道窃密与防卸载对抗

* **行为序列与强迫交互**：
  1. 获得 ADB shell 后，TZRat 将内置的开源工具 `scrcpy` 释放到临时目录并以 shell 用户身份启动（仅开启镜像模式，配合无障碍服务进行操控），彻底绕过 Android `MediaProjection` 授权弹窗与状态栏投屏图标提示（兼容 Android 14+）；若无线 ADB 自配对失败，则自动回退至应用层 `MediaProjection` 投屏。
  2. 木马激活设备管理员权限，并循环播放 `res/raw/ka_silence.wav` 静音音频（1% 音量）使系统将其判定为“正在播放媒体”以防后台被杀；当用户尝试取消设备管理员或卸载应用时，利用无障碍服务自动点击“返回”、“取消”或触发 Home 键阻断卸载。
  3. 通过无障碍服务与 25 种语言的密码框关键词匹配记录全应用按键、系统锁屏 PIN 与 3×3 九宫格解锁图案（存入 `tz_keylog.db`），可禁用生物识别强制输入 PIN，并通过 WebView 覆盖层钓鱼页面及逾 100 条 WebSocket 指令实施相机拍照、麦克风录音、定位、短信/通讯录窃取及远程设备操控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体网页钓鱼话术。

---

### 真实样本静态逆向与代码对抗特征

* **代码标识与归因线索**：代码中残留 `tz-admin`、`tz_config`、`tz_keylog.db`、`tianzeadmin` 与 `天泽科技` 字样，管理面板标题为 `天泽远控 - 设备管理系统`，且无障碍/权限自动化包含 38 种语言设置导航词库、39 种语言无障碍引导词库及 80 余种语言授权弹窗适配，适配 12 种 Android 厂商 UI；当导航遇到未知界面时会将 UI 树回传 C2 获取服务端点击规划（`request_uitree` / `grant_ai_result`）。
* **无线 ADB 自配对与持久化机制**：内置合法组件 `libspake2.so` 执行本地 SPAKE2 协议自配对（配对名硬编码为 `tz-admin@android`），随后固定监听 `5555` 端口并通过资源文件 `res/raw/ka_silence.wav` 循环静音播放维持前台保活状态。
* **C2 通信与指令面**：通过 `https://v3.p9a[.]xyz` 注册并建立无额外加密层的 WebSocket 信道，支持屏幕镜像、输入注入、锁屏凭据窃取、应用图标伪装/隐藏、凭据覆盖钓鱼及远程恢复出厂设置等指令集。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Silent takeover: New Android malware secretly streams screens - ESET](https://www.eset.com/blog/en/research/silent-takeover-new-android-malware-secretly-streams-screens)
