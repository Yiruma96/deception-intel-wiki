# [事件] HackTricks剖析Android无障碍服务滥用与ClayRat v3.0.8：TYPE_ACCESSIBILITY_OVERLAY免悬浮窗弹窗覆盖与AES加密DEX内存释放

* **攻击类型**：Android 无障碍服务（`AccessibilityService`）权限滥用与自动化端侧欺诈（ODF/ATS） · 加壳释放器运行时内存解包 + `TYPE_ACCESSIBILITY_OVERLAY` 免悬浮窗授权覆盖层钓鱼 + 锁屏窃密与 NFC 中继编排
* **活跃时间与地区**：机制专题与多家族实样综合剖析（引用 `ClayRat v3.0.8`、`PlayPraetor`、`RatOn`、`Manic`、`RemControl` 等多篇一线分析报告） · 全球（含跨多语种区域化定向，如针对捷克语银行界面与 30 余种语言设置界面的匹配）
* **涉事软件与样本**：
  * **代表恶意家族**：`ClayRat`（v3.0.8）、`PlayPraetor`、`SpyNote`、`BrasDex`、`SOVA`、`ToxicPanda`、`RatOn`、`NFSkate`、`Manic`、`RemControl`
  * **目标应用与系统组件**：`com.android.systemui`（Keyguard 锁屏组件）、各类银行 App、加密钱包（`MetaMask`、`Trust Wallet`、`Blockchain.com`、`Phantom`）
  * **关键权限与核心机制**：`BIND_ACCESSIBILITY_SERVICE`、`TYPE_ACCESSIBILITY_OVERLAY`、`MediaProjection`、设备管理员（Device Admin）、通知监听（Notification Listener）、默认短信应用角色

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加密隐藏载荷入包，集中话术单点诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 以 `ClayRat v3.0.8` 为代表的分阶段释放器将核心无障碍 RAT 加密藏于 `assets/*.dat`，首次运行时利用内置 AES/CBC 密钥解密并在私有缓存目录通过 `DexClassLoader` 动态加载，以规避应用商店及早期静态特征扫描。
  2. 攻击者通过社工手段集中诱导受害者仅为应用开启高风险的 `BIND_ACCESSIBILITY_SERVICE`（无障碍服务）单一权限，避免同时弹出多项敏感权限请求引发警觉。
* **真实诱骗原话 / 界面文案**：原文为机制剖析专题，未披露前端完整社工引导话术原文（仅指出应用通过虚假无障碍服务说明配置引导授权）。

#### 阶段 2：免悬浮窗弹窗绘制全屏覆盖层，静默自批后续敏感权限

* **行为序列与强迫交互**：
  1. 获权后，恶意服务利用无障碍专属窗口类型 `TYPE_ACCESSIBILITY_OVERLAY` 直接在合法应用上方添加全屏或半透明 `WebView` 覆盖层，完全绕过向用户索要 `SYSTEM_ALERT_WINDOW`（“显示在其他应用上层”）的独立授权弹窗。
  2. 依托 `dispatchGesture` 与 `performGlobalAction`，木马可在覆盖层掩护下自动点击各类系统授权确认框（如在触发 `MediaProjection` 录屏请求时自动点击确认按钮）或关闭 Play Protect，实现零用户介入的权限扩张。
  3. 部分样本通过监听系统设置界面并在多达 30 余种语言环境下匹配“应用管理 / 无障碍设置 / 恢复出厂”界面，一旦用户试图关闭服务或卸载应用即自动触发全局返回键（`GLOBAL_ACTION_BACK`）予以打断。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（覆盖层伪装状态模板）】**
> * `ClayRat` 通过 C2 下发覆盖层模板切换不同掩护界面：包括黑屏遮罩令受害者误以为手机已死机或熄屏；展示虚假的 `"system update / battery optimization"`（系统更新 / 电池优化）提示框解释设备当前处于繁忙状态；或展示高仿系统锁屏的交互式 PIN 键盘实时回传受害者输入的四位数字密码。

#### 阶段 3：键盘精准劫持、语义按键窃取与通知/短信多维收割

* **行为序列与强迫交互**：
  1. 在不伪造整页银行界面的情况下，部分变体（如 `Manic` 模式）聚合真实应用数字键盘节点的屏幕坐标边界，仅在键盘区域上方铺设小型触摸拦截层记录点击后再调用 `dispatchGesture` 原样重放，做到界面无感知窃取 PIN。
  2. 借助无障碍事件监听器记录 `Keyguard` 锁屏密码、PIN 与 3×3 图案轨迹并序列化保存，后续通过自动唤醒与手势重放实现静默解锁；同时对输入内容按来源包名、是否来自自动填充及格式特征分类筛选出 4–6 位 OTP、登录密码与钱包助记词。
  3. 配合通知监听服务拦截推送中的 OTP 并支持伪造交互式通知诱导录入凭据；在诱导成为默认短信应用后读取收件箱/通话记录，并向通讯录群发钓鱼链接传播。
* **真实诱骗原话 / 界面文案**：原文未披露伪造推送通知的具体台词原文。

#### 阶段 4：端侧自动转账（ATS）、加密钱包洗劫与 NFC 中继套现

* **行为序列与强迫交互**：
  1. 通过 WebSocket、HTTP 或 `MediaProjection` + `VirtualDisplay`（及低带宽 UI 树文本转储）建立实时远程桌面视图，结合 `DevicePolicyManager` 强制立即锁屏、令当前密码过期或禁用指纹解锁，迫使受害者重新输入明文 PIN。
  2. 操作者下发自动化转账或提额指令，由无障碍服务按多语言标签或坐标自动操作银行客户端完成交易（可绕过绑定本机的多因素认证）。
  3. 针对 `MetaMask`、`Trust Wallet`、`Blockchain.com`、`Phantom` 等加密钱包，利用已窃取的解锁凭据自动导航至安全设置页导出助记词；另可安装拉起第三方 NFC 中继组件（如 `NFSkate`）并用覆盖层引导持卡完成非接触式套现。若设备离线，部分样本通过 Wi-Fi Direct 或蓝牙在邻近感染机间加密队列中继回传数据。
* **真实诱骗原话 / 界面文案**：原文记录目标银行业务自动化标签示例（如捷克语 `"Nová platba"`→`"Zadat platbu"`→`"Zaplatit"`）并指出借覆盖层引导 NFC 中继操作，未披露完整中文诱骗对话脚本。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽载荷暂存与无障碍声明特征**：
  * `ClayRat v3.0.8` 采用受保护的分阶段加载模式，将核心模块加密存放于 `assets/*.dat`，运行时解密为 DEX 后交由 `DexClassLoader` 在私有代码缓存中加载，逃避常规静态特征查杀。
  * 恶意无障碍服务在清单中声明 `BIND_ACCESSIBILITY_SERVICE` 权限与监听意图，并在配置元数据中开启全事件监听（`typeAllMask`）、手势分发（`canPerformGestures="true"`）与窗口内容读取（`canRetrieveWindowContent="true"`）。
* **核心交互劫持与 C2 通信特征**：
  * **免弹窗覆盖窗口**：创建窗口时直接指定 `TYPE_ACCESSIBILITY_OVERLAY` 并组合非聚焦与非触摸模态标志，使恶意视图叠加在敏感金融界面之上或实现透传。
  * **多渠道控制架构**：`ClayRat` 通过自定义远程桌面协议回传帧流或借助邻近设备无线协议（`WifiP2pManager`、`BluetoothSocket`、`BluetoothGatt`）结合 `AES/GCM/NoPadding` 进行多跳中继；`PlayPraetor` 则采用 HTTP 心跳探测、WebSocket 控制信道、RTMP 视频流与 REST 端点分离外传设备指纹、通讯录、短信及银行凭据。
* **平台加固与检测建议**：
  * **开发者端加固**：对敏感输入控件设置 `android:accessibilityDataSensitive="accessibilityDataPrivateYes"`（API 34+），联合启用 `setFilterTouchesWhenObscured(true)` 与 `FLAG_SECURE` 抵御点击与截屏劫持，并在检测到非可信无障碍服务或覆盖层活跃时拒绝处理交易。
  * **系统与运维审计**：在 Android 13+ 企业管控下启用 `ACCESSIBILITY_ENFORCEMENT_DEFAULT_DENY` 限制侧载应用开启无障碍；排查时核查已启用无障碍服务列表（排除非官方商店来源），并重点关联“小范围边界覆盖层 + 频繁手势回放 + 多语言设置页返回拦截”等运行时信号。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Accessibility Service Abuse - HackTricks](https://hacktricks.wiki/en/mobile-pentesting/android-app-pentesting/accessibility-services-abuse.html)
