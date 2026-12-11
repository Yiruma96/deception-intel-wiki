# [事件] Cleafy拆解RATHat背后Panda Workshop工厂面板（2026-09）：定时重签对抗、Android 14录屏回退与双侧AI协同链

* **攻击类型**：高危权限诱导、无线调试提权与工业化 MaaS 远控木马（恶意广告/短信钓鱼投递 + 定时重编译多态打包 + 无障碍诱导开启无线调试获取 UID 2000 ADB Shell + 原生 Go/FRP 反向隧道 + Android 14+ MediaProjection 录屏回退 + 端/云双侧 Gemini LLM 协同）
* **活跃时间与地区**：2025 年底（加密货币交易机器人诱饵，`Fisher` 面板）→ 2026 年 2 月（`StripChat` 诱饵针对东南亚）→ 2026 年 4 月至 9 月（`BlackCat` → `Panda Workshop V5` → `Panda Workshop V6` 三代面板演化），2026 年 9 月 28 日由 Cleafy Labs 披露 · 覆盖欧洲、拉丁美洲（LATAM）及东南亚 · 定量指标：2026 年 4 月以来识别近 100 个独立面板部署实例，其中近半数 IPv4 托管于新加坡 ASN `AS4907`（BGPNET PTE. LTD.）
* **涉事软件与样本**：
  * **恶意家族与面板代号**：`RATHat`（Android 银行木马）；后端简体中文面板依次为 `Fisher`（2025 年底/2026 年 2 月早期架构）、`BlackCat`（黑猫远控管理 / 安卓管理中心，2026 年 4 月）、`Panda Workshop V5`（熊猫工坊-旗舰版V5，2026 年 8 月）、`Panda Workshop V6`（熊猫工坊-旗舰版V6，2026 年 9 月）
  * **诱饵主题**：加密货币交易机器人（2025 年底）、`StripChat`（2026 年 2 月）、伪造 `Google Store` 应用商店下载落地页模板（V6 新增）
  * **样本哈希（MD5）**：
    * `116346cace7f00ba557034b534d40791`（2026 年 9 月样本）
    * `8fdc21e25097a46528211274e54330e1`（2026 年 2 月样本）
    * `f83357b2d47c7d38ee53943373961211`（2025 年 12 月样本）
  * **投递 URL 与 C2 域名/IP**：
    * `https://dramaspoolcoa[.]com/en.html`（2026 年 9 月投递页）
    * `https://rathat[.]me/app-release-rat-hat-live.apk`（2025 年 12 月 / 2026 年 2 月样本投递 URL）
    * `admin.chunhuating[.]best`（2026 年 9 月 Panda V6 C2）
    * `admin.xiongmaocs[.]pics`（2026 年 8 月 Panda V5 C2）
    * `8.231.120[.]246`（2026 年 4 月 BlackCat C2 IPv4）
    * `admin.rathat[.]live`（2025 年 12 月 / 2026 年 2 月 Fisher C2）
    * 基础设施特征：频繁使用 `admin.` 与 `adminapi.` 子域搭配 `.best`、`.beer`、`.top` 等低价顶级域名轮换
  * **核心载荷与系统工具**：原生 `Go` 服务（绑定本地 HTTP `7912` 端口）、`FRP`（frpc）反向隧道客户端、`minicap`（`/api/bin/arm64-v8a/minicap`）、`minitouch`、`screencap`、落盘路径 `/data/local/tmp`
  * **高危权限与系统能力**：Android 无障碍服务（AccessibilityService）、Android 无线调试（Wireless Debugging，获取 `UID 2000` shell 权限）、`MediaProjection` 屏幕录制授权、动态 HTML 注入覆盖层（`SHOW_INJECTION`）、设备管理器（Device Admin 防卸载）、相机/麦克风/相册/文件管理与双卡短信读取

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工厂化定时重签编译与伪商店落地页投递

* **行为序列与强迫交互**：
  1. 攻击者通过 MaaS 面板（`BlackCat` / `Panda Workshop`）内置的图形化打包器直接生成投放 Dropper APK：面板支持自定义 C2 地址、诱饵页与所需权限开关，并可开启**定时自动构建（scheduled builds）**功能（例如设定每 1 小时自动重编译、打包并重签名发布一次新 APK），使每波投放样本的哈希均发生变化以对抗静态特征检测。
  2. 新构建样本通过面板内置的 **AWS（S3 + CloudFront）CDN 加速**或**宝塔面板（BaoTa）上传接口**自动发布；V6 版本进一步集成了基于模板的钓鱼下载页生成器（包含仿冒 `Google Store` 页面布局），可自由配置应用名称、简介、版本号、评分与下载量字段。
  3. 攻击者借助恶意广告（malvertising）与短信钓鱼（smishing），将伪装为加密货币机器人、直播应用（`StripChat`）或商店热门应用的 `RATHat` 投递给欧洲、拉美及东南亚受害者。
* **真实诱骗原话 / 界面文案**：原文未披露面向受害者的具体网页引导文案（面板后台将下载页模板命名为 `"Google Store"` 布局并支持填入虚假评分与下载量）。

#### 阶段 2：诱导授予无障碍权限与跨 ROM 自动化无线调试配对

* **行为序列与强迫交互**：
  1. 受害者侧载安装并打开诱饵 APK 后，木马引导其授予 **无障碍服务（Accessibility Service）** 权限。
  2. 获权后，木马利用无障碍自动操作进入系统“关于手机”与开发者选项（`OPEN_ABOUT_PHONE`、`OPEN_WIFI_DEBUG_SETTINGS`、`AUTO_WIRELESS_PAIRING`），自行开启**无线调试（Wireless Debugging）**，直接从屏幕读取配对码并与本机 ADB 守护进程完成配对，从而在无需用户额外交互的情况下取得 `UID 2000`（`shell` 用户）权限。
  3. 当遇到预置静态控件定位表未覆盖的冷门 OEM 定制系统（ROM）或生僻系统语言导致自动化配对卡住时，端侧木马将当前实时 `AccessibilityNodeInfo` 界面树序列化为 XML，利用配置中内嵌的 API Key 直接请求 Google **Gemini Flash 模型**（`temperature=0.1`、`max_tokens=256`），让模型返回目标控件的屏幕中心坐标 JSON 或读取本地化标签文本，从而在陌生设备上继续推进配对流程。
* **真实诱骗原话 / 界面文案**：原文未披露面向受害者的诱导弹窗文本（仅在面板后台将 LLM 辅助定位开关标注为 `「AI UI 适配功能」`）。

#### 阶段 3：`/data/local/tmp` 落地原生 Go 服务与跨代屏幕控制分流

* **行为序列与强迫交互**：
  1. 无线调试配对成功后，操作者在 C2 面板的“一键部署”区域点击 `「部署服务」`（发送 `DEPLOY_LOCAL_SERVICE`）或 `「完整部署」`（发送 `FULL_DEPLOY`，若尚未配对则先重试无线配对）。
  2. Android 应用将原生 `Go` 服务二进制及 `FRP` 客户端拷贝至 `/data/local/tmp` 目录并脱离主应用进程独立启动；该 `Go` 服务在执行反分析检测后于本地 `7912` 端口监听 HTTP 请求，即便恶意 APK 本身被用户卸载，该驻留于 `UID 2000` 层的服务与 `FRP` 反向隧道仍可持续存活直至设备重启。
  3. 针对不同 Android 系统版本，远控录屏与交互通道自动分流：
     * **Android 14 以下且 ADB Shell 通道可用时**：`Go` 服务按设备 CPU 架构从 C2 拉取 Android 测试工具 `minicap`（例如 `/api/bin/arm64-v8a/minicap`）与 `minitouch` 落盘至 `/data/local/tmp`（文件名未混淆），通过 `UID 2000` 直接捕获帧缓冲并注入底层触摸事件，全程**无系统录屏弹窗、无录屏指示图标、无应用权限留痕**；若 `minicap` 不可用则回退至 `screencap`（约 5 fps）。
     * **Android 14 及以上版本（`minicap`/`minitouch` 失效）**：系统限制导致原生 Shell 工具无法工作，木马被迫回退至经典应用层远控模式——弹出 `MediaProjection` 屏幕投射系统同意弹窗诱导用户授权，配合无障碍服务执行 `GET_UI_HIERARCHY`、`INPUT_TEXT`、`KEY_EVENT`、`CLICK` 与 `SWIPE` 等操作，此时屏幕上会持续出现系统的录屏状态提示。
* **真实诱骗原话 / 界面文案**：原文未披露 `MediaProjection` 触发前的伴随社工话术（`MediaProjection` 为 Android 系统原生录屏授权同意框）。

#### 阶段 4：云端 AI 余额估值筛选高价值目标、HTML 注入与资产收割

* **行为序列与强迫交互**：
  1. 面板后端调用配置好的 LLM（V6 统一收敛为 Gemini 1.5-flash/pro、2.0-flash/flash-lite）遍历从受害设备同步的短信记录（`/api/ai/finance-balance-list` 或单设备 `/api/ai/finance-analysis/<deviceId>`），自动提取银行账户余额与明细并计算 **AI 评分**，将受害设备归入高价值（high-value）与中价值（mid-value）分类池，超过阈值时自动推送 Telegram 告警，指引操作者优先打击高余额目标。
  2. 木马启动时通过 `/api/injection/global-configs` 拉取全局注入模板；操作者通过 WebSocket 下发 `SHOW_INJECTION` 后，每当受害者打开指定金融或支付应用（如内置检测指令针对的支付宝/微信及银行 App），HTML 伪造登录层即覆盖屏幕，并将输入的全部凭据通过 HTTP POST 回传 C2（`password_detected` 实时事件同步上报）。
  3. 配合黑屏遮罩（`ENABLE_BLACK_SCREEN`）、设备管理员防卸载锁定（`ENABLE_UNINSTALL_PROTECTION`）、实时 `SMS_READ`（上限 9999 条）截获验证码，以及相册/文件/联系人/密码记录窃取，操作者在隐藏界面或远控会话中完成资金收割。
* **真实诱骗原话 / 界面文案**：原文未披露具体 HTML 覆盖页内的伪造提示文案。

---

### 真实样本静态逆向与代码对抗特征

* **三代简体中文面板同源演化（BlackCat → Panda Workshop V5 → V6）**：
  * **同源证据**：`BlackCat` 与 `Panda Workshop V5` 的前端构建产物 `react-vendor` 与 `redux-vendor` 块 SHA-256 哈希完全一致；`Panda Workshop V6` 将导航状态写入 `localStorage["fisher_current_page"]`（沿用早期 `Fisher` 面板命名，而 `BlackCat` 使用 `device_current_page`），证实三者基于同一源码树持续迭代。
  * **接口与硬化演进**：`V5` 全面重命名 REST 命名空间（`/api/v2/dev/list` → `/api/device/list`、`/api/lsvc` → `/api/local-service`）与 WebSocket 端点（`/ws/ctrl?token=` → `/ws/panel?token=`），并新增操作员 TOTP 双因素认证与浮动 AI 余额评分微件；`V6` 对整个前端 Bundle 进行代码混淆，新增 `adminapi.` 独立后端子域、钓鱼下载页管理器，并将 AI 配置从多模型选择器（早期支持 Alibaba、Anthropic、DeepSeek、Google、OpenAI、Z.ai）收敛为仅限 Google Gemini。
  * **商业化 MaaS 权限隔离**：面板内置 `/api/license/max-users` 并发账号上限控制及基于 `role === 'superadmin'/'admin'` 的菜单权限隔离，用于约束和审计租赁独立实例的下游客户。
* **本地驻留服务与指令路由机制**：
  * `Go` 服务绑定本地 `7912` 端口，控制台 ADB 标签页按钮触发 `bridge()` 调用，优先走 WebSocket 通道，失败时自动降级走 `FRP` 反向隧道下发。
  * C2 数据拉取区分“历史缓存”与“实时强采”：打开短信标签页仅向 `/api/sms/notifications?deviceId=...` 分页拉取云端已库容数据而不惊动手机；点击刷新才通过 WebSocket 下发限额为 `9999` 的 `SMS_READ` 指令强制从终端读取最新短信。
* **双侧 AI 调用细节**：
  * **端侧（Android Implant）**：内置独立 Gemini API Key，直接向 Gemini Flash 发起推理请求，将 `AccessibilityNodeInfo` 树序列化为 XML，参数固定为 `temperature=0.1` 与 `256 tokens` 输出上限，返回 JSON 中心点坐标或本地化按钮文本；面板亦提供强制 AI 模式开关（标注为测试用）。
  * **云端（C2 Panel）**：调用 `/api/ai/config` 配置的 Gemini 密钥批量解析短信余额，在 V6 专属页面生成账户拆解自由文本与高/中价值分级标签，并联动 Telegram Bot 触发高价值目标告警。
* **完整 C2 WebSocket 指令集（Appendix A）**：
  * **ADB 隧道**：`DEPLOY_LOCAL_SERVICE`、`START_PAIRING`、`OPEN_WIFI_DEBUG_SETTINGS`、`FULL_DEPLOY`、`OPEN_ABOUT_PHONE`、`AUTO_WIRELESS_PAIRING`、`DIRECT_PAIR`、`SYNC_LOCAL_CONFIG`、`RESTART_LOCAL_BRIDGE`、`RESTART_LOCAL_FRPC`、`CHECK_LOCAL_STATUS`、`APPLY_SECURE_SETTINGS`
  * **黑屏控制**：`ENABLE_BLACK_SCREEN`、`DISABLE_BLACK_SCREEN`
  * **文件管理**：`FILE_LIST`、`FILE_DOWNLOAD`、`FILE_DOWNLOAD_HTTP`、`FILE_DELETE`、`FILE_RENAME`、`FILE_CREATE_FOLDER`、`FILE_COPY`、`FILE_MOVE`、`FILE_SEARCH`、`FILE_STORAGE_INFO`、`FILE_UPLOAD`、`FILE_DOWNLOAD_FROM_SERVER`
  * **短信与通讯录**：`SMS_READ`、`SMS_SEND`、`SMS_SEND_ALL_CONTACTS`、`SMS_GET_DUAL_SIM_STATUS`、`CONTACTS_READ`、`GET_CONTACTS`、`CONTACTS_SEARCH`、`CONTACTS_STATS`
  * **应用管理与注入**：`GET_APP_LIST`、`LAUNCH_APP`、`UNINSTALL_APP`、`BLOCK_APP`、`UNBLOCK_APP`、`HIDE_APP`、`SHOW_APP`、`CHANGE_SERVER_URL`、`BLACKLIST_DEVICE`、`DEVICE_BLOCK_INPUT`、`DEVICE_ALLOW_INPUT`、`ENABLE_LOGGING`、`LOG_ENABLE`、`DISABLE_LOGGING`、`LOG_DISABLE`、`SET_BRIGHTNESS`、`MUTE`、`VOLUME_UP`、`VOLUME_DOWN`、`GET_PERMISSIONS`、`REQUEST_PERMISSION`、`SHOW_INJECTION`、`STOP_INJECTION`、`GET_INJECTION_STATUS`、`SEND_NOTIFICATION`
  * **特定应用与策略监测**：`ALIPAY_DETECTION_START`、`ALIPAY_DETECTION_STOP`、`WECHAT_DETECTION_START`、`WECHAT_DETECTION_STOP`、`AUTO_PASSWORD_DETECTION_START`、`AUTO_PASSWORD_DETECTION_STOP`、`SET_VIEW_CACHE_RULES`、`ADD_VIEW_CACHE_RULE`、`REMOVE_VIEW_CACHE_RULE`、`CLEAR_VIEW_CACHE_RULES`、`GET_VIEW_CACHE_STATUS`、`SET_PAYMENT_STRATEGIES`、`SET_SENSITIVE_APPS`、`SET_BLACK_APPS`、`LOCAL_SERVICE_PROXY`
  * **设备状态与日志**：`GET_DEVICE_STATE`、`GET_PASSWORD_STATUS`、`CLEAR_PASSWORD`、`DEVICE_PING`、`GET_CURRENT_WINDOW`、`GET_LOG_LIST`、`GET_ALL_LOG_LISTS`、`READ_LOG`、`DELETE_LOG`、`CLEAR_LOGS`、`CLEAR_ALL_LOGS`、`SET_LOG_OPTIONS`、`GET_LOG_OPTIONS`
  * **音视频与解锁**：`CAMERA_START`、`CAMERA_STOP`、`CAMERA_SWITCH`、`MICROPHONE_SET_CONFIG`、`MICROPHONE_START_RECORDING`、`MICROPHONE_STOP_RECORDING`、`ALBUM_READ_THUMBNAILS`、`ALBUM_STOP`、`ALBUM_GET_ORIGINAL`、`POWER_WAKE`、`POWER_SLEEP`、`SMART_UNLOCK_SWIPE`、`NUMERIC_PIN_INPUT`、`SMART_CONFIRM_DETECTION`、`UNLOCK_DEVICE`、`GET_DEVICE_PASSWORD`、`SMART_NUMERIC_UNLOCK`、`SMART_MIXED_UNLOCK`、`ENABLE_PASSWORD_MONITORING`
  * **屏幕捕获、手势与设备管理**：`SCREEN_MODE`、`SCREEN_QUALITY`、`GET_UI_HIERARCHY`、`SCREEN_CAPTURE_RESUME`、`SCREEN_CAPTURE_PAUSE`、`SCREEN_CAPTURE_STOP`、`SCREEN_CAPTURE_SET_TECH`、`SCREEN_CAPTURE_DISABLE`、`REPLAY_TOUCH_CIPHER`、`CLICK`、`SWIPE`、`SWIPE_PATH`、`LONG_PRESS`、`LONG_PRESS_DRAG`、`BACK`、`HOME`、`RECENTS`、`INPUT_TEXT`、`KEY_EVENT`、`START_GESTURE_RECORDING`、`STOP_GESTURE_RECORDING`、`PLAYBACK_GESTURE`、`GET_GESTURE_RECORDING_STATUS`、`RESET_GESTURE_RECORDING`、`CLEAR_GESTURE_RECORDED_FLAG`、`START_GLOBAL_PERMISSION_AUTO_CLICK`、`STOP_GLOBAL_PERMISSION_AUTO_CLICK`、`ENABLE_UNINSTALL_PROTECTION`、`DISABLE_UNINSTALL_PROTECTION`、`DISABLE_BIOMETRIC`、`UNINSTALL_SELF`、`SET_DEVICE_ADMIN_PASSWORD`、`FACTORY_RESET`、`GET_ADMIN_STATUS`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [From BlackCat to Panda Workshop: Inside the Evolving C2 Panel Behind RATHat - Cleafy](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat)
