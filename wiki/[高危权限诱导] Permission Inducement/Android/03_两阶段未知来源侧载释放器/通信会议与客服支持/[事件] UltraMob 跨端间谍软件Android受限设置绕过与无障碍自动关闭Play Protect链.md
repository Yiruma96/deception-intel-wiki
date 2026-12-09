# [事件] UltraMob 跨端间谍软件Android受限设置绕过与无障碍自动关闭Play Protect链

* **攻击类型**：跨端商业间谍软件（Low-cost Spyware） · Dropper 会话安装绕过 Android 受限设置 · 假 SIM 激活诱骗无障碍自授全权限并关闭 Play Protect · iOS App Store 伪装应用叠加快捷指令激活
* **活跃时间与地区**：2026 年 4 月至 11 月（iOS 版 `MySupport` 于 4 月 2 日上架 v1.0.2 至 9 月 30 日迭代 11 版至 v1.1.7，10 月 1 日通报 Apple 并于 10 月 7 日下架；仿冒 Lotto Italia 子域于 10 月 16 日首次观测；Osservatorio Nessuno 于 2026 年 11 月 30 日公开披露，Amnesty 与 Citizen Lab 复核确认） · 意大利（面向意大利 Android 与 iOS 用户；Sensor Tower 估算 iOS 端下载量低于 5,000 次，原报告暂未发现已确认受害者）
* **涉事软件与样本**：恶意家族 **UltraMob**，归属意大利监控技术公司 **Robco SpA**（与监控企业 Makrovision Srl 及一次性空壳发行商 **MKV Srls** 共用管理者与注册地址，隐私政策虚构实体 `Mobilenet Italia S.p.A.` 并留用 Gmail 邮箱）；Android 样本含 `SupportoVery.apk`（分析版本 v2.9.1）及包名 `com.smart.scan.installer`、`com.smart.scan`、`com.app.smart.scan`；iOS 样本为 App Store 应用 `MySupport`（Bundle ID `com.mkv.MobAssistance`，分析版本 v1.1.4–1.1.7）；共享基础设施包括 IP `80.211.135.203`、域名 `supportassistances[.]com` 与 `mobassistance[.]com`（托管于 Aruba 独服）及 S3 兼容 **MinIO** 存储

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒电信支持页侧载与 App Store 伪装双端引流

* **行为序列与强迫交互**：
  1. **Android 侧载引流**：不经 Google Play 分发，而是克隆 6 家意大利主流电信运营商（Very Mobile、TIM、Vodafone、WindTre、Lyca Mobile、Kena Mobile）官方支持页，在页面植入安装按钮分发针对性 APK（如 `SupportoVery.apk`）；此外还运营仿冒医疗机构 *Istituto Ortopedico Rizzoli* 诊疗记录页（以 GDPR 与医疗数据共享同意为由图文引导安装）以及主要由 AI 生成的 *Lotto Italia* 虚假抽奖页（以赢取最多 1,000 张 50 欧元 Amazon 礼品卡为饵）。
  2. **iOS 商店与带外激活引流**：以移动网络诊断应用 `MySupport` 伪装上架 App Store，内置全意大利基站清单并可离线运行，借助“网络与通话诊断、基站地图、语音通话测试、测速”功能规避审查；运营方另通过电话或短信以“运营商中断联网”为借口向目标单独交付 `"Pro"` 激活码，并经配置子域 JSON 下发已签名 iOS 快捷指令（Shortcuts）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒运营商支持页下载按钮文案】**
> * `"Download Smart Scan"` / `"Install Smart Scan"`（“下载 Smart Scan” / “安装 Smart Scan”）
>
> **【原文转述话术（多载体诱导借口）】**
> * 仿冒医疗页以符合 GDPR 与医疗数据共享同意为借口索权；仿冒 Lotto Italia 页面宣称可赢取最多 1,000 张 50 欧元 Amazon 礼品卡；iOS 端宣称监测“网络与通话状况”（「ネットワークと通話に起きていること」），并借口运营商中断网络连接引导目标输入 `"Pro"` 代码。

![阶段 1–4 实景（报告原图）：UltraMob 在 iOS 与 Android 双端从伪装分发、诱导授权限到共用 C2 与 MinIO 回传的完整攻击流程图](../../../../assets/report_screenshots/p1_perm/piyolog-hatenadiary-jp-efecefe428_5780109e.png)

#### 阶段 2：Dropper 绕过受限设置与伪装功能诱骗核心权限

* **行为序列与强迫交互**：
  1. **Android 受限设置绕过与无障碍诱骗**：一阶段 Dropper（`com.smart.scan.installer`）引导受害者点击「安装验证应用」按钮安装二阶段主体 `Smart Scan`（`com.smart.scan`），借助 Dropper 会话安装绕过 Android 受限设置（Restricted Settings）拦截；随后二阶段以「SIM 卡激活验证」为幌子，诱导受害者在系统设置中开启无障碍服务（Accessibility Service）。
  2. **iOS 伪装工具分级索权**：`MySupport` 利用看似正常的三大交互功能分别骗取对应系统权限——借「语音测试（要求复述朗读数字）」获取麦克风权限、借「联系人去重」获取通讯录权限、借「照片去重」获取相册权限，并同步索取位置（常时与使用中）与日历读写权限；受害者输入 `"Pro"` 代码后，应用将 C2 返回值经内置密钥处理为终端 ID 存入钥匙串（Keychain）并加密回传 APNs 令牌，后续触发已签名快捷指令即验证终端 ID 并建立 C2 WebSocket 通道。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Android Dropper 与二阶段诱导界面）】**
> * 一阶段 Dropper 界面展示「安装验证应用」（「検証アプリをインストール」）按钮引导安装二阶段应用；二阶段启动后伪装为「SIM 卡激活验证」（「SIMの有効化確認」）诱导开启无障碍服务。

#### 阶段 3：无障碍全自动点击自授高危权限并关闭 Play Protect

* **行为序列与强迫交互**：
  1. Android 二阶段获得无障碍权限后，立即在屏幕顶层覆盖伪造等待界面遮挡后台操作，同时将闹钟、媒体、通知与系统警告音量全部静音。
  2. 恶意服务自动操控系统设置与权限弹窗，依次完成通知读取、未知来源应用安装、电池优化白名单、多品牌 Android 厂商定制后台运行与自启动、全盘文件访问等高危授权，并导航至安全设置**自动关闭 Google Play Protect**。
  3. 同步自动批量点击允许通讯录、短信、通话记录、位置、存储、相机与麦克风全量运行时权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐蔽驻留、防撤权阻断与双端全量监控回传

* **行为序列与强迫交互**：
  1. **隐蔽覆盖与防卸载**：一阶段 Dropper 以不显示在桌面的伪装设置图标三阶段组件覆盖二阶段主体以维持全部权限；当受害者试图撤销权限或卸载应用时，恶意程序叠加透明遮罩层拦截屏幕触控输入。
  2. **全量数据窃取**：Android 端按 C2 指令采集环境录音、VoIP 通话记录配置、前后摄像头拍照、录屏与指定应用截图、指定路径文件、已启动应用与主流浏览器历史、Gmail 通知及打开的 WhatsApp、Telegram、Facebook Messenger 聊天内容；iOS 端借后台播放无声 MP3 保活并在锁屏/后台持续录音（受 `START_ENVIRONMENTAL` 指令控制，未开常亮显示时解锁即停）、记录位置、窃取通讯录与相册，v1.1.7 针对未更新系统（iOS 26.0–26.6.1、iOS 27.0 beta 4）集成 `bad_query` 沙盒逃逸以读取 WhatsApp App Group 聊天库。
  3. **统一回传通道**：双端采用相同通信协议与 MinIO 对象存储外传数据（iOS 打包为 `archive.zip` 并内嵌存储凭证；Android 由 C2 `INIT_CONNECTION` 指令动态下发 MinIO 凭证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：远控分级卸载与痕迹清理

* **行为序列与强迫交互**：
  1. 运营方可通过远程 `UNINSTALL` 指令终止监控任务并执行分级清理：Android 端在 `HARD` 模式下由 Dropper 拉起四阶段空白应用覆写替换监控主体，在 `soft` 模式下则借助无障碍权限自行停用；iOS 端现阶段通过推送通知触发间谍功能停止。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 四阶段组件解耦与 UI 自动化架构**：将投递（Dropper 绕过受限设置）、提权（Smart Scan 无障碍自动点击与关闭 Play Protect）、隐藏驻留（无桌面图标伪设置三阶段覆盖 + 透明防卸载遮罩）与清理（四阶段空包替换）分离，并针对多家手机厂商定制 ROM 的自启动与后台保活界面内置自动化操控逻辑，以规避系统权限约束与安全审计。
* **iOS 双条件门控与保活机制**：通过“仅在执行外部已签名快捷指令 + 手动输入带外 `Pro` 代码并写入 Keychain 终端 ID 后才连接 C2”的门控设计防止无关下载者触发恶意流量，以此绕过 App Store 静态与动态审核；后台录音期间循环播放无声 MP3 防止进程被系统挂起，且在 v1.1.7 中针对旧版系统集成公开 `bad_query` 沙盒逃逸以跨容器读取即时通讯数据库。
* **共享多租户基础设施**：双端共用 Aruba 专用服务器上的钓鱼页、快捷指令 JSON 配置端、测试环境与 MinIO 对象存储；由于 Android APK 按冒充运营商与诱骗主题分批定制，静态哈希易变，需结合包名模式、C2/存储协议及多阶段无障碍越权行为特征进行关联识别。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [piyolog / Osservatorio Nessuno — UltraMob Android & iOS Spyware Multi-Stage Chain](https://piyolog.hatenadiary.jp/entry/2026/12/04/172241)
