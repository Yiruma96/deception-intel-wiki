# [事件] TZRat天泽远控与RatHat无障碍自配对无线调试ADB

* **攻击类型**：Android 远控木马与无线调试提权（`TZRat` 与 `RatHat`；钓鱼站点/恶意广告引流 + `SessionInstaller` 绕过受限设置 + 多语言模板或生成式 AI 辅助无障碍操作 + 全屏遮罩掩护下开启开发者选项与无线调试 + 本地回环 `SPAKE2` 自配对 ADB 获取 `UID 2000` Shell + 独立守护进程/FRP 反向隧道及 `scrcpy`/`minicap`/`getevent` 绕过 `FLAG_SECURE` 窃密）
* **活跃时间与地区**：2025 年 12 月起（早期 `Fisher` 行动）至 2026 年 12 月持续活跃；2026 年 2 月 `StripChat` 诱饵针对东南亚，2026 年 4–9 月 `BlackCat` / `Panda Workshop` 面板演化出近 100 个独立 MaaS 部署实例（近半数托管于新加坡 `AS4907` BGPNET PTE. LTD.），同步攻击欧洲、拉美与东南亚；`TZRat` 于 2026 年 9 月 22 日首现、9 月底至 10 月初活跃于罗马尼亚（9 月 26 日、10 月 3 日）与阿联酋（9 月 27 日），关联 12 个控制面板（其中 6 个曾与 iOS 漏洞链 `DarkSword` 面板共址）；关联本地实样 `tzrat_stageB_b.apk` 捕获于 2026 年 12 月 3 日。
* **涉事软件与样本**：
  * **恶意家族**：`TZRat`（`Android/Spy.TZRat.A`，代码中含 `tz-admin`、`tz_config`、`tz_keylog.db` 与「天泽科技」，C2 管理后台名为「天泽远控 - 设备管理系统」）；`RatHat`（三代中文 C2 面板：`Fisher` → `BlackCat`（黑猫远控管理/安卓管理中心）→ `Panda Workshop V5/V6`（熊猫工坊-旗舰版V5/V6））
  * **伪装应用与核心组件**：
    * `TZRat`：伪装 Chrome 浏览器（`file.apk`、`chrome.apk`），包名含 `tianzeadmin`，支持指令动态切换伪装身份（`disguise_chrome`、`disguise_calculator`、`disguise_settings`、`disguise_transparent`），ADB 配对标识 `tz-admin@android`，内置 `libspake2.so`、`scrcpy` 与静音保活音频 `res/raw/ka_silence.wav`，设置完成后跳转硬编码购币页 `https://coindisco[.]com/buy/crypto/romania`
    * `RatHat`：伪装流媒体应用、加密交易机器人、东南亚 `StripChat`（2026-02）、Google Store 仿冒下载页及动态 Activity 别名（如 `"Chrome"`），无障碍服务名 `SystemHelperService`；内置 `libadb-android`、Go Agent（`liblocal-service.so`，本地监听 `127.0.0.1:7910` / `7912`）、FRP 反向代理客户端（`libmedia_codec.so`，基于 `fatedier/frp` 释放为 `/data/local/tmp/frpc`）、`minicap`/`minitouch`/`screencap` 与按键坐标映射表 `locateValues.json`；本地实样 `tzrat_stageB_b.apk` 展示 `NETFLIX GRATIS` / `"NovaFlix"` 视频加速诱骗界面
  * **C2 与分发基础设施**：
    * `TZRat`：`https://v3.p9a[.]xyz`（`188.114.97[.]9`）、`v5.p9a[.]xyz` / `3z4[.]xyz` / `a2d[.]pw` / `4ad[.]pw` / `13d[.]pw` / `2x1[.]xyz`（`38.22.89[.]117`，6 月至 8 月曾同址托管 `DarkSword` 面板）、`g5k[.]xyz`（`104.21.20[.]181`）、`1f46k[.]sbs`（`104.21.58[.]190`）、`107.148.150[.]50`、`3gi8r[.]sbs`（`108.165.255[.]120`）、`v2.p9a[.]xyz`（`172.66.42[.]223`）、`l9t[.]xyz`（`172.67.180[.]220`）
    * `RatHat`：`admin.chunhuating[.]best`（2026-09 Panda V6）、`admin.xiongmaocs[.]pics`（2026-08 Panda V5）、`8.231.120[.]246`（2026-04 BlackCat）、`admin.rathat[.]live`（2025-12 / 2026-02 Fisher），分发页 `https://dramaspoolcoa[.]com/en.html`、`https://rathat[.]me/app-release-rat-hat-live.apk`（面板内置 AWS S3+CloudFront 与宝塔面板自动发布）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`WRITE_SECURE_SETTINGS`（ADB Shell 自授）、`QUERY_ALL_PACKAGES`、MediaProjection、读取短信/通讯录/通知/文件/相机/麦克风/定位、无线调试 ADB `UID 2000` Shell 及读取 `/dev/input/*`
  * **样本哈希**：
    * `TZRat` SHA-1：`782DAA66B0B57CB4D475D0409C1CDB35735E3C03`（`file.apk`）、`043C2EDA6F91DCDAC7E1CD3CE38232E80B416194`（`chrome.apk`）
    * `RatHat` MD5：`116346cace7f00ba557034b534d40791`（2026-09 样本）、`8fdc21e25097a46528211274e54330e1`（2026-02 样本）、`f83357b2d47c7d38ee53943373961211`（2025-12 样本）
    * 关联本地实样 `tzrat_stageB_b.apk` SHA-256：`feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/UnknownFamily_feaa6fc6fffe_feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/UnknownFamily_feaa6fc6fffee78c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱饵释放器拆盾侧载，多语言/本地化界面诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. `RatHat` 主要通过定向短信钓鱼（smishing）、恶意广告（malvertising）及第三方论坛引流至高仿下载页（如 `Panda Workshop V6` 面板内置的 Google Store 模板落地页），诱骗受害者手动下载伪装成流媒体应用、加密交易机器人或 `StripChat` 的释放器 APK。
  2. 释放器在本地内存反射解密加载二阶段 DEX，并利用 Android 原生 `SessionInstaller` API 安装载荷 APK，以此直接绕过 Android 13–15 系统对侧载应用的“受限设置（Restricted Settings）”无障碍封锁。
  3. 应用启动后，`TZRat` 支持从 39 种语言中按设备环境自动匹配展示“Enable Accessibility”引导页，伪装成 Chrome 浏览器提示用户开启无障碍服务以获得“更流畅体验”；`RatHat` 则由 `pageStyleConfig` 驱动本地化 HTML 诱饵页 `svc_config.html`，在部分国家宣称“因网络限制（due to network restrictions）”必须开启辅助功能，并配合金钱利益诱饵诱导授权。本地实样 `tzrat_stageB_b.apk` 亦采用相似三步引导页（冒充 `NETFLIX GRATIS` / `"NovaFlix"` 视频加速），引导用户在系统无障碍列表中打开开关。
* **真实诱骗原话 / 界面文案**：

> **【`TZRat` 伪装 Chrome 无障碍引导界面原话（报告图 1 实录）】**
> * `"SETUP · Enable Accessibility — Turn on accessibility in Settings for a smoother experience."`（“设置 · 开启无障碍 — 在设置中开启无障碍以获得更流畅的体验。”）
> * `"Find Installed apps or Downloaded services, then enable \"Chrome\" · Go to Enable > · Once · about 10 seconds"`（“找到‘已安装的应用’或‘已下载的服务’，然后启用‘Chrome’ · 前往开启 > · 仅需一次 · 约 10 秒”）
>
> **【`RatHat` 本地化 `svc_config.html` 诱骗借口】**
> * `"due to network restrictions"`（“由于网络限制”——宣称需启用无障碍服务并配合经济诱饵）
>
> **【本地实样 `feaa6fc6`（`tzrat_stageB_b.apk`）视频加速三步诱导文案】**
> * `"NETFLIX GRATIS · Enable Smooth Playback — One step to enjoy faster, smoother video"`（“免费 Netflix · 启用流畅播放 — 一步即可畅享更快、更流畅的视频”）
> * `"1 Tap the button below (Go to system settings to enable video acceleration) · 2 Find \"NovaFlix\" (Find and tap it in the downloaded services list) · 3 Turn on the switch (Enable it to enjoy smooth playback) · ENABLE NOW"`（“1 点击下方按钮（前往系统设置启用视频加速）· 2 找到‘NovaFlix’（在已下载服务列表中找到并点击）· 3 打开开关（启用以畅享流畅播放）· 立即启用”）
> * `"This feature is only used to optimize video playback and will not collect or upload any personal data"`（“此功能仅用于优化视频播放，不会收集或上传任何个人数据”）

![阶段 1 实景（报告原图）：TZRat 伪装 Chrome 弹出“Enable Accessibility”三步图文引导页](../../../../assets/report_screenshots/p1_perm/www-eset-com-89a065bbd0_8bb2c4d5.png)

![阶段 1 实景（本机实拍）：关联实样 tzrat_stageB_b.apk（feaa6fc6）冒充 NETFLIX GRATIS 弹出“Enable Smooth Playback”三步无障碍诱导页](../../../../assets/samples/android/feaa6fc6fffe_emu_step1.png)

#### 阶段 2：全屏假更新/低电量遮罩掩护下，多语种词库与大模型协同自动开启无线调试

* **行为序列与强迫交互**：
  1. 一旦受害者授予无障碍服务权限，`TZRat` 立即在屏幕上覆盖一层全屏遮罩（如伪造 Chrome 加载页、假系统更新进度页、“电池电量极低（battery critically low）”警示页或纯黑屏 `cover_start`），在遮罩下方暗中接管系统界面交互。
  2. 为兼容全球不同手机品牌（覆盖 12 个 Android UI 版本）与语言环境，`TZRat` 内置 38 种语言的设置菜单词库（以及逾 80 种权限弹窗/防卸载/重置设置变体）；当静态控件匹配失败时，它将实时 UI 节点树上报 C2（`start_uitree`）由服务端生成点击方案（`grant_ai_result`）。`RatHat` 则更进一步，在静态定位表失效时直接由端侧调用 **Gemini Flash** 模型（将实时 `AccessibilityNodeInfo` 树序列化为 XML 发送，固定 `temperature=0.1`、输出上限 256 tokens），直接返回目标控件屏幕中心 JSON 坐标、本地化文本或 `SCROLL_DOWN` 翻页指令。
  3. 依托无障碍自动化点击，木马依次进入 `设置 → 关于手机`，连续点击 7 次 `"Build number"`（版本号）解锁开发者选项，随后开启 `Wireless debugging`（无线调试）并在授权确认框自动点击 `"Always allow"`（始终允许）。
* **真实诱骗原话 / 界面文案**：

> **【`TZRat` 全屏遮罩与自动化操作节点文案】**
> * 遮罩界面伪装：伪造 Chrome 加载界面、假系统更新进度条或 `"battery critically low"`（“电池电量极低”）全屏提示，掩盖后台自动点击 `"Build number"` 与 `"Always allow"` 开启无线调试。

#### 阶段 3：抓取 6 位配对码与端口，本地回环 `SPAKE2` 自配对 ADB 获取 `UID 2000` Shell

* **行为序列与强迫交互**：
  1. 无障碍服务（如 `RatHat` 的 `SystemHelperService`）自动点击系统无线调试页面中的 `"Pair device with pairing code"`（使用配对码配对设备），在弹窗出现时直接抓取屏幕显示的 6 位数字配对码与动态端口（若资源 ID 缺失则遍历所有 `TextView` 提取）。
  2. 恶意应用将“被调试手机”与“开发者电脑”双重角色合二为一，通过内部回环网络（`127.0.0.1`）连接本机正在监听的 ADB 守护进程（`adbd`）：`TZRat` 调用随包携带的合法原生库 `libspake2.so` 完成 SPAKE2 加密配对验证，在已配对设备列表中写入硬编码标识 `tz-admin@android`；`RatHat` 则通过内置 `libadb-android` 完成本地自配对。
  3. 配对成功后，木马即获得无需用户再次弹窗授权的 `UID 2000`（`shell`）系统级命令行权限：`TZRat` 立即将本地 `adbd` 切换为固定端口 `5555` 的常驻模式（即使切换 Wi-Fi、重启或用户手动关闭无线调试开关仍持续监听）并通过 C2 隧道暴露给攻击者，同时通过 Shell 为自身静默授予 `WRITE_SECURE_SETTINGS` 权限；`RatHat` 运营者则在控制面板点击「一键部署」（`DEPLOY_LOCAL_SERVICE` / `FULL_DEPLOY`），通过 ADB Shell 向 `/data/local/tmp` 投递并脱离应用生命周期独立启动 Go Agent（`liblocal-service.so`，监听 `127.0.0.1:7910` / `7912`）及 FRP 客户端（`libmedia_codec.so`，释放 `/data/local/tmp/frpc` 从 C2 拉取隧道配置建立持久化反向代理）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的前端诱骗话术（整个配对与提权操作在 Stage 2 全屏遮罩掩护下由无障碍自动完成）。

#### 阶段 4：无感静默推流、硬件级 `/dev/input/*` 触控窃密、银行覆盖层注入与 AI 资产评估

* **行为序列与强迫交互**：
  1. **绕过 `MediaProjection` 授权与录屏图标的静默投屏**：
     * `TZRat` 将随包携带的开源工具 `scrcpy` 解压至临时目录并以 `shell` 身份启动，直接编码设备实时画面回传给攻击者，完全绕过 `MediaProjection` 弹窗与状态栏录屏指示图标（仅当 ADB 自配对失败时才降级回 `MediaProjection`）。
     * `RatHat` 的 Go Agent 则按设备 ABI、SDK 与品牌从 C2 拉取 `minicap` / `minitouch`（`/api/bin/%s/minicap`）或回退使用 `screencap`（约 5 fps），以 `UID 2000` 直接捕获帧缓冲区与注入触控（注：`minicap` 在 Android 14 及以上失效，而 `TZRat` 使用的 `scrcpy` 可兼容 Android 14+）。
  2. **绕过 `FLAG_SECURE` 与安全键盘的多维凭据窃密**：
     * `TZRat` 利用无障碍按 25 种语言的关键词识别密码框并关联浏览器地址栏或应用名，同时从系统锁屏键盘采集 3×3 图案与 PIN 码存入本地 `tz_keylog.db` 后回传 C2；`TZRat` 还支持 WebView 钓鱼覆盖层，并在完成初始化后直接向受害者展示硬编码的罗马尼亚加密货币购买页 `https://coindisco[.]com/buy/crypto/romania`。
     * `RatHat` 则部署三重键盘与输入窃取机制：`UniversalInputMonitor`（无障碍文本重建，含掩码密码还原）、`KeystrokeCapture`（抓取 Chrome/Brave/Opera/Edge/DuckDuckGo/Samsung Browser/ColorOS 浏览器地址栏）以及由 Go Agent 驱动的硬件级 **`AdbTouchCapture`**——在 `UID 2000` Shell 下直接运行 `getevent` 读取内核 `/dev/input/event*` 原始触摸坐标（`EV_ABS ABS_MT_POSITION_X / Y`）与时间戳，结合内置主流手机品牌键盘坐标字典 `locateValues.json` 与 `Point`/`DotAlign` 几何对齐算法，将触摸坐标直接还原为 PIN 码与 3×3 解锁图案（标记为 `PASSWORD_QUALITY_TOUCH_POINTS`），彻底穿透 `FLAG_SECURE`、第三方安全键盘及锁屏隐藏保护。
     * `RatHat` 进一步从 `/api/v2/dev/inj/global-configs` 拉取全局 HTML 注入模板，在目标银行/加密应用或微信、支付宝前端弹出高仿登录/支付 PIN 覆盖层（`SHOW_INJECTION`），同时在服务端由 **Gemini** 批量解析窃取短信中的银行账户余额并划分 `high-value` / `mid-value` 评级，通过 Telegram 机器人向操盘手推送高价值目标告警。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖层内置具体文字内容（报告展示了 `RatHat` 针对银行应用及微信、支付宝的仿冒支付/登录界面截图，以及 `TZRat` 启动后跳转的 `coindisco[.]com` 罗马尼亚购币页面）。

#### 阶段 5：防卸载拦截、1% 音量静音保活与独立守护进程自动重装自愈

* **行为序列与强迫交互**：
  1. `TZRat` 在初次启动即激活设备管理器权限，在受害者试图取消设备管理或卸载应用时，利用无障碍自动点击“返回”、“取消”或触发 `HOME` 键打断卸载流程；同时循环播放资源文件 `res/raw/ka_silence.wav`（音量设为 1%），欺骗系统判定应用正“活跃播放媒体”从而防止被后台查杀。
  2. `RatHat` 除激活设备管理器（支持拒抗卸载时远程擦除设备 `FACTORY_RESET`）并在用户点击卸载确认框时覆盖伪造 Google Play 失败提示弹窗取消卸载外，还依赖脱离包生命周期驻留于 `/data/local/tmp` 的 Go Agent（`liblocal-service.so`）：即使主 APK 被强行卸载，只要设备尚未重启，Go Agent 仍通过 `pm install -r -g -i com.android.packageinstaller /data/local/tmp/app.apk` 自动静默重装恶意应用并授予全部运行时权限，再执行 `settings put secure enabled_accessibility_services '%s'` 与 `settings put secure accessibility_enabled 1` 无交互重新激活无障碍服务，同时调用 `dumpsys deviceidle whitelist +%s`、`am set-standby-bucket %s active`、`pm disable-user` / `pm uninstall` 屏蔽或卸载安全软件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `RatHat` 拦截系统卸载确认框并覆盖呈现伪造的 Google Play 样式错误提示弹窗以阻断用户卸载操作。

---

### 真实样本静态逆向与代码对抗特征

* **`RatHat` 四层反静态分析与六重反调试体系（Zimperium 实证）**：
  * **释放器载荷解密算法**：跳过资产前 24 字节头部后读取大端序长度，按每字节 `((b ^ 0x4A) - 0xD2) ^ 0xF1` 逐字节解密并执行 `gunzip`，得到二阶段内存反射加载 DEX。
  * **Layer 1（ZIP 容器篡改）**：在 ZIP 目录项中将部分文件声明为目录或置位通用加密标志位；Android `libziparchive` 忽略该异常可正常安装，而 `unzip`、`apktool` 等工具解析失败。
  * **Layer 2（61 MB Manifest Bomb）**：`AndroidManifest.xml` 体积膨胀至 61 MB，其中 99% 由位于字符串池与真实元素流之间的 2 个未文档化类型 `0x9999` 分块填充；Android 原生解析器跳过未知 `0x9999` 分块，静态反编译管线则因解析失败或内存耗尽崩溃。
  * **Layer 3（DEX 字节码投毒）**：大量 DEX 伪指令配置非法 `element_width` 属性，ART 运行时永不执行该区域，但反汇编器计算指令长度时发生异常。
  * **Layer 4（双层字符串加密）**：常规字符串采用 `StringFog`（Base64 密文与每串独立 Base64 密钥异或），敏感字符串叠加 `StringCrypto: base64`，并在外层交换相邻字节对后与 16 字节密钥异或。
  * **六重运行时反调试检测**：① `Debug.isDebuggerConnected()` / `Debug.waitingForDebugger()`；② 读取 `/proc/self/status` 中的 `TracerPid:`；③ 检查 `FLAG_DEBUGGABLE` 防重打包；④ 校验 `getprop ro.debuggable == "1"` 与 `ro.secure == "0"`；⑤ 探测 Frida 默认端口 `27042`、`ps` 进程名及 `/proc/self/maps` 中的 `libfrida-agent.so`；⑥ 检查 20 条 Root 路径/包名、3 个 Xposed 管理器包名、`persist.sys.xposed.enable`、Build 指纹与 QEMU 节点。
* **`RatHat` C2 面板演化与核心接口锚点（Cleafy & Zimperium 实证）**：
  * **三代简体中文面板同源演进**：`BlackCat`（黑猫远控管理，2026-04）→ `Panda Workshop V5`（熊猫工坊-旗舰版V5，重命名 `/api/v2/dev/list` → `/api/device/list`、`/ws/ctrl?token=` → `/ws/panel?token=`，新增 TOTP 与 AI 余额悬浮窗）→ `Panda Workshop V6`（全前端混淆、新增仿冒下载页生成器、统一 AI 后端至 Gemini `1.5-flash/pro` / `2.0-flash/flash-lite`）；`BlackCat` 与 `V5` 的 `react-vendor` / `redux-vendor` SHA-256 完全一致，`V6` 残留 `localStorage["fisher_current_page"]`。面板支持定时自动重构打包（如每 1 小时）以绕过哈希查杀。
  * **关键 C2 端点与 Go Agent 持久化命令**：`/api/node/register`、`/api/adbk/upload`（上传 `cert.pem` 与 `private.key`）、`/api/adbk/port`、`/api/v2/dev/data/screen-monitor`、`/api/tun/config`（`main.fetchFrpcConfigFromServer`）、`/api/sapp`（敏感应用规避列表）；Go Agent 关键命令包括：
    ```bash
    pm install -r -g -i com.android.packageinstaller /data/local/tmp/app.apk
    settings put secure enabled_accessibility_services '%s'
    settings put secure accessibility_enabled 1
    dumpsys deviceidle whitelist +%s
    am set-standby-bucket %s active
    pm disable-user --user 0 %s
    pm uninstall -k --user 0 %s
    ```
* **`TZRat` 核心指令集与本地实样 `tzrat_stageB_b.apk` 静态特征**：
  * **`TZRat` WebSocket 百余条远控指令簇**：涵盖屏幕/音视频采集（`start_screen`、`start_uitree`、`request_uitree`）、手势与锁屏窃取（`pattern_capture_arm/query`、`gesture_record_start`、`remote_polyline`、`disable_biometric`、`unlock_credential`）、遮罩与伪装（`cover_start/update`、`overlay_phish_start`、`phish_hook_set`、`disguise_chrome/calculator/settings/transparent`）、AI 辅助与 ADB 自配对（`grant_perm`、`grant_ai_result`、`adb_auto_pair_start`、`adb_local_pair`、`adb_tunnel_open`、`adb_a11y_set`、`anti_uninstall_set`）。
  * **本地实样 `tzrat_stageB_b.apk`（SHA-256 `feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2`）逆向数据**：APK 体积 `4,545,331` 字节（内含 16 个未加壳 DEX 共 `19,772,447` 字节），Manifest 声明 35 项权限并明文包含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Silent takeover - TZRat (2026-12-01)](https://www.eset.com/blog/en/research/silent-takeover-new-android-malware-secretly-streams-screens)
  * [Zimperium zLabs: RatHat AI-Powered Mobile Threat (2026-09-16)](https://zimperium.com/blog/rathat-ai-powered-mobile-threat-is-here-for-your-credentials-bank-accounts)
  * [Cleafy: From BlackCat to Panda Workshop Behind RATHat (2026-09-28)](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat)
* **真实下载样本**：
  * `UnknownFamily_tzrat_stageB_b.apk`（`MalwareBazaar` 捕获于 `2026-12-03 06:15:57` | [MalwareBazaar 档案](https://bazaar.abuse.ch/sample/feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2/)）| SHA-256：`feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/UnknownFamily_feaa6fc6fffe_feaa6fc6fffee78ce9f80d3dc6aa741e9585e9faeb2145b130766904293139d2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/UnknownFamily_feaa6fc6fffee78c.apk`
