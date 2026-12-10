# [事件] Glitch SPY伪装波兰租房平台借Brokewell加载器诱开未知来源与无障碍启动隐蔽远程浏览器案

* **攻击类型**：Android 远控木马（RAT）与商业化构建平台 · 虚假本地生活门户诱导侧载（`Brokewell Android Loader` 一阶段释放器）+ 伪造更新界面诱开「安装未知应用」权限 + 无障碍服务（Accessibility Service）自动赋权与防卸载 + 隐蔽远程浏览器（Hidden Remote Browser）会期劫持 + 多链剪贴板盗币（Crypto Clipper）+ AES-GCM `.enc` 文件加密
* **活跃时间与地区**：2026 年 6 月（暴露 C2 登录控制台时间为 `2026-06-19`，Cyble 与 Zimperium 于 2026 年 6 月底联合披露） · 主要针对**波兰**租房群体及海外波兰语用户（网页覆盖华沙、克拉科夫、弗罗茨瓦夫、罗兹、波兹南、格但斯克等波兰城市；内置服务端 Gradle `Builder` 模块支持按活动自定义应用名、包名、图标与诱饵 URL，具备跨地区快速换壳复用能力） · 暴露控制台包含 7 大功能模块，提供 **70 余条** WebSocket 远控指令
* **涉事软件与样本**：
  * **恶意家族与分阶段载荷**：`Brokewell Android Loader`（一阶段 Dropper，`Tutajdom.apk`）→ `Glitch SPY`（二阶段核心 RAT）
  * **仿冒诱饵平台与下载源**：虚假波兰公寓租赁平台 `Tutaj Dom`（`hxxps://tutaj-dompl[.]com/Tutajdom.apk`）
  * **C2 与管理面板**：`sportypointsrewards[.]com`（主 WebSocket C2 与暴露管理登录台 `sportypointsrewards.com/login.html`）、`gich[.]etherraffleexchange[.]us`（另一发现的 Glitch SPY 管理面板）
  * **样本 SHA-256 哈希**（Cyble IOCs）：
    * `Brokewell Loader`：`d439475bf09af7b474cdba2c19e136a1dd38e62b088537445ac3c8e4c2d3a8b1`
    * `Glitch SPY`：`80af5e921cf8a3052fe4483bb2eb15953590e72ed003ac61c0b9135575c32075`
  * **高危权限与系统对抗能力**：安装未知应用权限、无障碍服务（Accessibility Service）、设备管理器（Device Admin）、所有文件访问权限（All files access）、电池优化豁免、屏幕录制与串流、摄像头与麦克风、短信/通讯录/通话记录/定位、生物识别弹窗屏蔽（`block_biometric`）、隐藏桌面图标（`hide_app`）、强行停止与卸载拦截

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：架设波兰语「Tutaj Dom」租房平台诱骗侧载一阶段加载器

* **行为序列与强迫交互**：
  1. 攻击者搭建全波兰语界面的虚假公寓与房屋租赁网站 `tutaj-dompl[.]com`（品牌名 `Tutaj Dom`），标注覆盖华沙、克拉科夫、弗罗茨瓦夫等主要城市，宣传「房东直租」「无中介佣金」「快速在线预约看房」。
  2. 页面通过大量伪造的实时看房预约数与今日新增房源指标制造紧迫感，并声称「必须通过专属手机应用预约看房、查看房源可用性与接收确认更新」，从而绕开 Google Play 官方商店，直接诱导租客点击下载站外 `Tutajdom.apk`（即 `Brokewell Android Loader`）。

> **【虚假租房平台 `tutaj-dompl[.]com` 波兰语引导文案】**
> * `"Tutaj Dom — Sprawdzone mieszkania i domy od właścicieli. Oglądanie umawiasz w aplikacji, bez telefonów do przypadkowych ogłoszeń i bez ukrytej prowizji."`（Tutaj Dom —— 房东直租的核验公寓与住宅。您在应用内即可预约看房，无需拨打随机广告电话，亦无任何隐藏佣金。）
> * `"840+ mieszkań · 7 lat na rynku · 4.9 ocena lokatorów · bez pośredników"`（840+ 套房源 · 深耕市场 7 年 · 租客评分 4.9 · 无中介）
> * `"LIVE: 18 terminów oglądania · ŚREDNI CZAS: 9 min do potwierdzenia · NOWE W APLIKACJI: 12 mieszkań dodanych dziś"`（实时：18 个看房预约时段 · 平均确认耗时：9 分钟 · 应用上新：今日新增 12 套房源）
> * `"Zainstaluj aplikację"` / `"Pobierz aplikację"` / `"Znajdź swoje nowe mieszkanie — Zobacz oferty"`（安装应用 / 下载应用 / 寻找您的新公寓 —— 查看房源）

![阶段 1 实景（报告原图）：虚假波兰租房分发网站 tutaj-dompl.com 首页诱导下载 Tutajdom.apk](../../../../assets/report_screenshots/p1_perm/cyble-com-dbaf062d9c_f9f8bb9d.png)

![阶段 1–4 全局链路（报告原图）：Cyble 还原的 Glitch SPY 七步完整攻击链](../../../../assets/report_screenshots/p1_perm/cyble-com-dbaf062d9c_4a16aeac.png)

#### 阶段 2：伪造更新页诱开「安装未知应用」释放二阶段并强索无障碍权限

* **行为序列与强迫交互**：
  1. 受害者安装并运行 `Tutajdom.apk`（`Brokewell Android Loader`）后，界面一方面将真实租房网站以诱饵 WebView 形式呈现以维持合理性，另一方面由加载器弹出仿冒应用更新风格的拦截界面，要求受害者批准「允许安装未知来源应用（Install from unknown sources）」。
  2. 一旦未知来源安装权限获批，加载器立即在本地释放并拉起二阶段核心载荷 `Glitch SPY` 的安装确认框。
  3. 二阶段 `Glitch SPY` 启动后，随即强制引导受害者前往系统设置开启 Android 无障碍服务（Accessibility Service）。
* **真实诱骗原话 / 界面文案**：

> **【Brokewell 加载器伪造更新弹窗文案（Cyble 链路还原图标注）】**
> * `"Update available — To continue, please install the latest version. [UPDATE]"`（有可用更新 —— 如需继续，请安装最新版本。[更新]）

#### 阶段 3：滥用无障碍自动赋权、隐藏图标、屏蔽生物识别并拦截卸载

* **行为序列与强迫交互**：
  1. 受害者开启无障碍服务后，`Glitch SPY` 立即利用无障碍事件观察界面控件并自动化点击完成后续权限审批（或按需由远控指令 `prompt_permission_notifications`、`prompt_permission_storage`、`prompt_permission_location`、`prompt_permission_battery`、`prompt_permission_all_files`、`activate_device_admin` 触发并自动确认），无需受害者二次手工操作即可囊括录屏、麦克风、摄像头、短信、通信录、通话记录与全盘文件读写权限。
  2. 木马可通过 `hide_app` 指令禁用启动器组件并抹除桌面图标，同时利用无障碍持续监控设备设置与安全弹窗，在检测到用户尝试「强行停止」或「卸载应用」时立即自动点击打断或回退退出，实现持久化驻留。
  3. 为配合后续账号接管，木马还支持 `block_biometric`（屏蔽指纹/人脸生物识别弹窗，迫使目标应用退回输入密码/PIN）以及手势/PIN 锁屏捕获与自动解锁（`pattern_auto_unlock`、`credential_auto_unlock`）。
* **真实诱骗原话 / 界面文案**：本阶段授权主要依靠无障碍自动模拟点击与后台隐匿自保完成，无额外独立骗术对白。

#### 阶段 4：WebSocket 70+ 指令远控、隐蔽远程浏览器劫持、剪贴板盗币与文件加密

* **行为序列与强迫交互**：
  1. 设备接入后，后台服务向 `sportypointsrewards[.]com` 建立持久 WebSocket 连接，分配 `agent_id` 并上报 `hello` 与 `deviceInfo` 完成注册，接收 `hello_ack` 后通过心跳保活响应逾 70 条指令。
  2. **隐蔽远程浏览器（Hidden Remote Browser）本地环境盗刷**：攻击者下发 `remote_browser_start` 与目标网址，在受害者手机**屏幕之外的隐藏 WebView 窗口**中加载登录页、网银或加密平台（支持切换桌面/移动视图与调节帧率）。所有点击、输入、滑动与 JS 填表（`remote_browser_js_fill`）均直接从受害者本人设备、住宅 IP 及已登录 Cookie 会话发起，绕过银行与交易所的异地设备风控。
  3. **全维监视与实时交互操控**：结合实时屏幕串流（`request_screen_stream`）、无障碍文本提取（`request_screen_reader_text`）、离线键盘记录（`request_offline_keylog`）、黑屏掩护（`hide_screen`）及无障碍远程点击/输入，对银行 App、OTP 提示与通讯应用实施手把手盗刷。
  4. **多链剪贴板盗币（Crypto Clipper）**：开启 `start_clipboard_monitor` 后持续监听剪贴板，剥离空字节与隐藏格式字符并规范化空白，正则匹配 ETH/EVM（`0x`）、TRON/TRX（`T`）、Bitcoin Legacy（`1`/`3`）、Bitcoin Bech32（`bc1q`/`bc1p`）及 `bitcoin:`、`ethereum:`、`erc20:`、`tron:`、`bsc:`、`matic:`、`polygon:`、`arbitrum:`、`optimism:`、`base:`、`ton:` 等 URI 前缀地址，调用 `ClipboardManager.setPrimaryClip()` 瞬间替换为攻击者配置的收款地址并上报 C2。
  5. **远程文件管理与 `.enc` 加密毁档**：攻击者可浏览、打包压缩并外传任意目录（`request_folder_zip_download`），亦可对选定文件下发 `file_crypto_lock` 执行 `AES/GCM/NoPadding` 加密生成 `.enc` 文件（含 `FMENC1` 文件头）并彻底覆写粉碎原明文文件（若常规删除失败则写入随机数据、截断并同步文件描述符后删除）。（注：Cyble 分析样本时暂未发现自动全盘批量勒索弹窗或赎金提示界面。）

![阶段 4 实景（报告原图）：暴露的 Glitch SPY C2 控制台登录界面 sportypointsrewards.com/login.html](../../../../assets/report_screenshots/p1_perm/cyble-com-dbaf062d9c_725f324c.png)

* **真实诱骗原话 / 界面文案**：本阶段全部劫持与盗币动作在隐藏 WebView、黑屏遮罩或后台剪贴板服务中静默执行，未向受害者展示前台欺骗文本。

---

### 真实样本静态逆向与代码对抗特征

* **分阶段投放与暴露服务端平台架构**：
  * 一阶段载体沿用 2024 年 4 月首现的 `Brokewell Android Loader`，以虚假更新界面规避 Android 权限限制并释放二阶段 `Glitch SPY`。
  * 暴露管理控制台包含 7 大模块：`Agents`（受害者设备检索）、`Viewer`（实时画面与 70+ 远控操作）、`Builder`（服务端使用 Gradle 实时编译定制 APK，可配应用名、包名、图标、版本、前台通知文本、诱饵 WebView URL、Device Admin 与 Telegram 告警）、`Cryptor`（标注 `"Coming soon"`，规划重打包、重签名、assets 噪声填充与镜像混淆）、`Dropper`（包装独立释放器 APK）与 `Payloads`。
* **C2 WebSocket 协议与关键指令分类**：
  * 建连交互：`hello`（携带 `agent_id`、`deviceInfo`）→ `hello_ack` → 回传类型 `command_result`、`screen_frame`、`sms_data`、`contacts_data`、`file_list`、`browser_command_result`。
  * 核心指令全集（70+）：
    * 屏幕与输入：`request_screen_stream` / `stop_screen_stream`、`request_screenshot`、`request_screen_reader_text`、`start_keylogger` / `stop_keylogger` / `request_offline_keylog`、`tap_ui_submit`、`wake_screen` / `lock_device` / `hide_screen`
    * 隐蔽远程浏览器：`remote_browser_start` / `stop` / `navigate` / `click` / `text` / `swipe` / `key` / `js_fill` / `clear_field` / `action` / `set_mode` / `fps`
    * 剪贴板盗币：`start_clipboard_monitor` / `stop_clipboard_monitor`、`clipper_get_config` / `clipper_set_config` / `clipper_inject_clipboard`
    * 文件与加密：`request_file_list`、`request_file_download`、`request_folder_zip_download`、`file_upload_start/chunk/finish/cancel`、`file_mkdir`、`file_rename`、`file_run`、`file_zip_here`、`file_crypto_lock`（`AES/GCM/NoPadding` + `FMENC1` 头部 + 随机覆写安全删除）、`file_crypto_unlock`
    * 凭据解锁与权限控制：`pattern_fetch/store/clear_store/auto_unlock`、`credential_fetch/manual_save/manual_save_unlock/auto_unlock/clear`、`prompt_permission_notifications/storage/location/battery/all_files`、`activate_device_admin` / `deactivate_device_admin`、`block_biometric`、`hide_app` / `show_app`、`self_uninstall` / `uninstall_app`、`execute_command`、`request_camera_stream` / `start_audio`、`request_sms` / `send_sms` / `request_contacts` / `request_call_log` / `request_location` / `request_app_list` / `request_device_accounts` / `request_system_info`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Glitch SPY: Android RAT with 70+ Commands & Hidden Remote Browser Distributed via Fake Polish Rental App - Cyble](https://cyble.com/blog/glitch-spy-rat-distributed-via-fake-polish-app)
  * [Rapid Response: Brokewell Android Loader Delivering Glitch SPY RAT Abusing Accessibility - Zimperium](https://zimperium.com/blog/rapid-response-zimperium-delivers-immediate-coverage-for-emerging-glitch-spy-rat-campaign)
