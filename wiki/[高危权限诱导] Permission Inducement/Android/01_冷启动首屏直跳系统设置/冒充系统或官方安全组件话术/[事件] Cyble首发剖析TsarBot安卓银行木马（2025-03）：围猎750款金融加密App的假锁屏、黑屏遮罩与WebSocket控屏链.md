# [事件] Cyble首发剖析TsarBot安卓银行木马（2025-03）：围猎750款金融加密App的假锁屏、黑屏遮罩与WebSocket控屏链

* **攻击类型**：Android 银行木马（Banking Trojan）/ 覆盖层攻击（Overlay Attack）+ 假锁屏凭据窃取（Lock Grabbing）+ 全屏黑屏遮罩掩护（Black Overlay）+ 多端口 WebSocket 实时录屏控屏（On-Device Fraud）+ 键盘记录与短信拦截
* **活跃时间与地区**：2025 年 3 月由 Cyble Research and Intelligence Labs（CRIL）首发披露（代码日志含俄语文本，疑似俄语背景威胁团伙开发） · 面向全球跨区域金融与加密行业（攻击目标应用列表覆盖法国、波兰、英国、印度、阿联酋、澳大利亚等国家与地区） · 定量指标：单家族内置超过 750 款银行、金融、加密货币、支付、社交及电商应用目标清单；钓鱼页面 `cashraven[.]online` 以 `$250` 下载奖励作为社工诱饵。
* **涉事软件与样本**：
  * **恶意家族**：TsarBot（Android 银行木马，俄语开发特征）
  * **伪装载体与钓鱼分发站点**：
    * 释放器与隐藏载荷：Dropper 内部 `res/raw` 目录嵌入 `implant.apk`，落地后伪装成 `Google Play Service`（无桌面启动器图标）
    * 仿冒平台与钓鱼域名：仿冒 Photon Sol 交易平台（`hxxps://solphoton[.]io/`、`hxxps://solphoton[.]app/`，分发 `hxxps://solphoton[.]io/PhotonSol.apk`）、`hxxps://cashraven[.]online/`（分发 `hxxps://cashraven[.]online/CashRaven.apk`）
  * **C2 与注入托管基础设施**：
    * 多端口 WebSocket / C2 服务器：`hxxp://95.181[.]173.76`（端口 `9001` 接收控制指令、`9002` 回传屏幕录制内容、`9004` 接收黑屏遮罩与树节点控制指令、`9030` 回传窃取凭据）
    * 注入页面与目标名单 URL：`hxxps://xdjhgfgjh[.]run/injects/ServiceName.txt`、`hxxps://xdjhgfgjh[.]run/injects/html/{packagename}.html`、`hxxps://xdjhgfgjh[.]run/injects/htmlPIN/android.PinCode.html`、`hxxps://xdjhgfgjh[.]run/injects/htmlPIN/android.Passcode.html`、`hxxps://xdjhgfgjh[.]run/injects/htmlPIN/android.Pattern.html`
  * **高危权限与系统事件**：无障碍服务（Accessibility Service）、悬浮窗/覆盖层权限、屏幕捕获权限（`REQUEST_CAPTURE`）、开机自启广播（`BOOT_COMPLETED`）、设备解锁广播（`USER_PRESENT`）、短信读取与键盘输入监听
  * **样本 SHA-256 哈希**：
    * Dropper 释放器样本（4 个）：`13c30f24504cb83c8f90747a51aebc0f8fb7ed8c41fb87419b7300376cfbd7f2`、`1a41ae507d6f67385e2e10f106cedf80632f1eb42b864e722ad4c2e0d2b91aca`、`291f807cc1d9a26a04da128f3de6d136fd0974a66c38694d0559ca884bd0d359`、`2c4574fb07eb254e845eb86f76d8e353d13d671ba71b6e79c1e55485664d666c`
    * TsarBot 主体样本（4 个）：`8d2e3f46c71ba5f3dcb4e7a0359693765bf4d8e0152ad82906c42d9f7573c88f`、`73a6ae8331cd01dd59b8c526df2a90771dcf9d74048dc7ea51d75a3beacbd95b`、`0e8569ec252caf58f72c43358472f22786cd32685d23c882b4b2e38409cf2e47`、`957df5b8998780c50ee630ad70926bdd4ee83748ee89c3a7916e8eace9b95d88`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒加密交易与网赚应用钓鱼站）

* **行为序列与强迫交互**：
  1. 攻击者搭建高仿 Photon Sol 官方网站的钓鱼站点 `solphoton[.]io` 与 `solphoton[.]app`，欺骗性地提供正规官网并不存在的 Android 客户端下载入口，诱导用户下载安装即可抢跑交易 SOL 代币。
  2. 同步运营 `cashraven[.]online` 钓鱼站点，宣称分享网络带宽即可赚取被动收入，并以“今日下载即获 250 美元奖励”诱导用户点击下载。
* **真实诱骗原话 / 界面文案**：

> **【`solphoton.io` 钓鱼下载页原话】**
> * `"SNIPE AND SELL TOKENS AT LIGHTNING SPEED"`（以闪电般的速度狙击并卖出代币）
> * `"Download to start trading SOL now"`（立即下载以开始交易 SOL）
> * `"Download On The Android"`（在 Android 上下载）
> * `"By downloading the app, I agree to Terms & Privacy"`（下载该应用即表示我同意条款与隐私政策）
>
> **【`cashraven.online` 钓鱼下载页原话】**
> * `"Earn Passive Income"`（赚取被动收入）
> * `"Share your internet and earn money"`（分享您的网络并赚钱）
> * `"Earn a $250 bonus by download CashRaven today!"`（今日下载 CashRaven 即可赚取 250 美元奖励！）

![阶段 1 实景（报告原图）：仿冒 Photon Sol 的钓鱼站点 solphoton.io 提供 Android 客户端下载按钮及诱导勾选条款](../../../../assets/report_screenshots/p1_perm/cyble-com-b1ee303269_78aa7da4.png)

![阶段 1 实景（报告原图）：cashraven.online 钓鱼页面以分享网络赚取被动收入与 250 美元下载奖励诱导下载恶意 APK](../../../../assets/report_screenshots/p1_perm/cyble-com-b1ee303269_eb2f14eb.png)

#### 阶段 2：诱导进入与下载/侧载（两阶段 Dropper 释放器落地）

* **行为序列与强迫交互**：
  1. 受害者从上述钓鱼站下载并侧载安装释放器（`PhotonSol.apk` 或 `CashRaven.apk`）。
  2. 释放器将内嵌于 `res/raw` 目录下的 `implant.apk`（TsarBot 主体载荷）提取出来，并调用基于会话的软件包安装器（session-based package installer）完成 TsarBot 在设备上的二次安装。
  3. 落地后的 TsarBot 隐藏桌面启动器图标，在系统应用列表中伪装为 `Google Play Service`，同时注册 `BOOT_COMPLETED` 广播实现开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权 / 凭据输入（假 Play 更新诱导 + 假锁屏窃密 + 750+ 应用覆盖页）

* **行为序列与强迫交互**：
  1. **假 Google Play Service 更新诱导无障碍权限**：TsarBot 安装后主动弹出仿冒的 Google Play Service 更新页面，诱导受害者进入系统设置开启无障碍服务（Accessibility Service）。
  2. **锁屏类型探测与假锁屏套取解锁凭据**：内置 `LockTypeDetector` 模块通过无障碍读取屏幕特定文本或控件描述（如 `"PIN area"`、`"Device password"` 或图案锁），识别设备当前锁屏方式并保存状态；当首次监听到 `USER_PRESENT`（设备解锁）广播时，根据锁屏类型从 `hxxps://xdjhgfgjh[.]run/injects/htmlPIN/` 动态加载 `android.PinCode.html`、`android.Passcode.html` 或 `android.Pattern.html` 假锁屏页面，窃取受害者的解锁 PIN、密码或手势图案。
  3. **750+ 金融与加密应用动态覆盖钓鱼**：TsarBot 从 `hxxps://xdjhgfgjh[.]run/injects/ServiceName.txt` 拉取目标包名清单，并与本机已安装应用列表比对；一旦监测到受害者打开命中列表的银行、金融、加密货币、电商或社交应用，立即拉取对应 `hxxps://xdjhgfgjh[.]run/injects/html/{packagename}.html` 在 WebView 中构建覆盖窗口（如报告展示的 Indian Bank 仿冒页面），诱导输入网银登录凭据与信用卡详情。数据经 `9030` 端口回传后，木马随即将该包名从目标名单中移除，避免重复弹窗引起怀疑。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 木马安装后展示伪造的 Google Play Service 更新页面，诱导用户为其开启无障碍服务；随后在监听到设备解锁后弹出高仿系统锁屏界面索要锁屏 PIN/密码/图案，并在用户打开目标银行 App 时叠加高仿登录与信用卡信息采集页面。

#### 阶段 4：窃密、盗刷与收割（黑屏遮罩掩护下多端口 WebSocket 实时控屏）

* **行为序列与强迫交互**：
  1. 权限就绪后，TsarBot 与 `95.181[.]173.76` 的 4 个端口分别建立连接：`9001` 与 `9004` 接收远程控制指令，`9002` 上传实时录屏画面，`9030` 回传窃取数据与按键记录。
  2. 当服务器经 `9001` 端口下发 `REQUEST_CAPTURE` 时，木马请求用户授予屏幕捕获权限并启动后台录屏服务，将实时画面推送至 `9002` 端口。
  3. 在执行真机盗刷期间，攻击者通过 `9004` 端口下发 `show_black_overlay` 指令在受害者屏幕前端拉起全屏黑屏遮罩掩盖操作，同步利用 `9001`/`9004` 端口的 `LAUNCH_APP`、`TAP`、`TAP_COORDINATES`、`CLICK_TEXT`、`CLICK_DESCRIPTION`、`CLICK_NEAR_TEXT`、`SWIPE_UP/DOWN/LEFT/RIGHT`、`paste_text` 等指令在后台真机银行/加密应用内自动化完成资金转移，同时截获短信验证码与键盘记录，操作结束后再通过 `hide_black_overlay` 撤除黑屏遮罩。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多端口 WebSocket 指令集（`hxxp://95.181[.]173.76`）**：
  * **9001 端口指令**：`REQUEST_CAPTURE`（请求并启动屏幕录制）、`LAUNCH_APP`（启动指定应用）、`TAP` / `TAP_COORDINATES`（点击与坐标点击）、`CLICK_DESCRIPTION` / `CLICK_TEXT` / `CLICK_NEAR_TEXT` / `CLICK_INDEX`（按描述/文本/邻近文本/索引点击控件）、`SWIPE_UP` / `SWIPE_DOWN` / `SWIPE_LEFT` / `SWIPE_RIGHT`（四向滑动手势）、`ZOOM_IN` / `ZOOM_OUT`（缩放）、`BACK` / `HOME` / `RECENT_APPS`（导航键模拟）。
  * **9004 端口指令**：`show_black_overlay` / `hide_black_overlay`（显示/隐藏全屏黑屏遮罩）、`start_sending_tree` / `stop_sending_tree`（启停节点树/键盘记录回传）、`click_by_text`（按文本点击）、`paste_text`（向输入框粘贴文本）、`tap`、`swipe_up/down/left/right`、`home`、`recents`。
* **锁屏识别与动态注入机制**：
  * `LockTypeDetector` 利用无障碍节点匹配 `"PIN area"`、`"Device password"` 或图案锁控件特征判定设备锁屏类型；监听 `USER_PRESENT` 广播触发首次假锁屏。
  * 持久化与隐藏：监听 `BOOT_COMPLETED` 广播实现重启自启，且抑制桌面启动器图标，仅在系统后台以 `Google Play Service` 名称驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TsarBot Trojan Hits 750+ Banking & Crypto Apps! - Cyble](https://cyble.com/blog/tsarbot-using-overlay-attacks-targeting-bfsi-sector)
