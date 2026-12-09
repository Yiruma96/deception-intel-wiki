# [sample] APT_TrojanTelegram_89MB_MediaProj_4f2de912：重打包官方包名 org.telegram.messenger 的免无障碍录屏与设备管理间谍实样

* **攻击类型**：面向 Android 终端的官方即时通讯客户端重打包定向监控（完整 `89.9 MB` 可用 Telegram 客户端重打包 + 伪造极简自签名证书 + `AndroidManifest.xml` 零无障碍服务声明绕过审核 + `MediaProjection` 录屏 / 设备管理员改密 / `PackageInstaller` 会话静默安装 / 动态 DEX 加载）
* **活跃时间与地区**：2025–2026 年捕获 · 靶向依赖 Telegram 进行敏感通信的个人或定向群体（Android 终端） · 原文与归档样本未披露具体发案起数或感染规模。
* **涉事软件与样本**：
  * **伪装应用与包名**：显示名 `Telegram` · 冒用官方包名 `org.telegram.messenger`（体积 `89,981,574` 字节，`SDK 31`，`4` 个未加壳 DEX 共 `23,434,252` 字节，全包 `8,011` 个归档条目）
  * **恶意家族**：`Trojanized-Telegram-APT`
  * **伪造签名证书**：`Common Name: je, Organizational Unit: 1, Organization: 1, Locality: 1, State/Province: 1, Country: 1`（与官方 Telegram 签名链完全不匹配）
  * **核心高敏权限与能力符号**：清单声明零 `BIND_ACCESSIBILITY_SERVICE` 注册，但包含 `READ_CONTACTS`、`WRITE_CONTACTS`、`READ_CALL_LOG`、`READ_CLIPBOARD`、`CAMERA`、`RECORD_AUDIO`、`ACCESS_BACKGROUND_LOCATION`、`REQUEST_INSTALL_PACKAGES`、`INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`USE_FULL_SCREEN_INTENT`、`RECEIVE_BOOT_COMPLETED` 等权限（DEX 权限串共 `65` 条权限声明 / `35` 项标准敏感系统权限）；DEX 静态检出 `mediaprojection_capture`（`MediaProjection` / `createVirtualDisplay`）、`device_admin_reset_pwd`、`package_installer_session`、`dynamic_dex_loader`、`keyguard_pin_check`、`a11y_find_by_text`（`AccessibilityNodeInfo`）及内嵌 `HTML/JS` 资产 `1` 份
  * **样本 SHA-256**：`4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Trojanized-Telegram-APT_4f2de912db0b_4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Trojanized-Telegram-APT_4f2de912db0bed6a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借完整 Telegram 客户端外观与官方包名诱导侧载替换

* **行为序列与强迫交互**：
  1. 攻击者基于真实的 Telegram 客户端（`org.telegram.messenger`）完整代码与资源进行重打包，生成 `89.9 MB`（`89,981,574` 字节）的高保真木马化 APK，使用极简伪造证书（`CN=je, OU=1, O=1, L=1, ST=1, C=1`）重新签名后向外分发。
  2. 受害者通过第三方渠道下载安装后，应用在桌面上呈现与正版完全一致的 `Telegram` 图标、包名与完整即时通讯登录及聊天界面，使目标难以从日常使用体验中察觉异常。
* **真实诱骗原话 / 界面文案**：

> **【应用身份伪装标识（APK 清单与证书直出）】**
> * 显示名：`Telegram`
> * 冒用官方包名：`org.telegram.messenger`
> * *(原文与样本元数据未披露上游聊天话术或独立中文/外文诱骗页面正文。)*

#### 阶段 2：规避系统无障碍审查的常规通讯权限授权

* **行为序列与强迫交互**：
  1. 针对依赖识别“申请系统无障碍服务（`AccessibilityService`）”的检测机制与安全习惯，该重打包样本在 `AndroidManifest.xml` 中**完全不注册任何无障碍服务**。
  2. 在日常聊天、音视频通话或文件收发过程中，恶意客户端名正言顺地向受害者请求通讯录读写（`READ_CONTACTS`/`WRITE_CONTACTS`）、通话记录（`READ_CALL_LOG`）、剪贴板读取（`READ_CLIPBOARD`）、相机/麦克风（`CAMERA`/`RECORD_AUDIO`）、后台定位（`ACCESS_BACKGROUND_LOCATION`）、悬浮窗（`SYSTEM_ALERT_WINDOW`）及应用内安装（`REQUEST_INSTALL_PACKAGES`）等通讯应用常见敏感权限，受害者极易因信任“Telegram”品牌而逐一放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段自定义诱导弹窗文本（依赖原生 Telegram 功能场景触发系统权限弹窗）。

#### 阶段 3：后台隐蔽激活 MediaProjection 录屏、设备管理改密与动态加载

* **行为序列与强迫交互**：
  1. 在前台提供完整可用聊天功能的掩护下，木马模块借由代码内植入的高敏能力伺机触发屏幕录制与虚拟显示捕获（`MediaProjection` + `createVirtualDisplay`），绕过传统无障碍读屏路径直接截取屏幕敏感信息。
  2. 同时，DEX 字节码内置设备管理器密码重置能力（`device_admin_reset_pwd`）、锁屏 PIN 检查（`keyguard_pin_check`）、`PackageInstaller` 会话静默/引导装包能力（`package_installer_session`）以及动态 DEX 加载器（`dynamic_dex_loader`），可在运行期扩展控制模块或联动 `SYSTEM_ALERT_WINDOW` / `AccessibilityNodeInfo` 辅助界面交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互文案。

#### 阶段 4：长期潜伏监控、跨应用信息窃取与持久化外传

* **行为序列与强迫交互**：
  1. 应用借助 `RECEIVE_BOOT_COMPLETED` 与前台服务（`FOREGROUND_SERVICE`）维持后台驻留，持续窃取受害者的 Telegram 聊天明文、通讯录、通话记录、剪贴板、位置轨迹以及通过 `MediaProjection` 录屏捕获的跨应用敏感画面，并保留利用 `PackageInstaller` 会话或动态 DEX 拉取后续载荷的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器结构、签名错配与未加壳 DEX 实证**：
  * 样本全包体积 `89,981,574` 字节（`badpack=False`），内含 4 个未加壳 DEX（`classes.dex`–`classes4.dex`，共 `23,434,252` 字节）及 1 份内嵌 HTML/JS 资产，编译目标 `SDK 31`。
  * 包名与签名证书严重背离：包名为官方 `org.telegram.messenger`，但签名证书为伪造的单字符/数字填充字段：
    ```text
    Common Name: je
    Organizational Unit: 1
    Organization: 1
    Locality: 1
    State/Province: 1
    Country: 1
    ```
* **`AndroidManifest.xml` 权限与组件特征（实测二进制 XML 核验）**：
  * **零无障碍服务声明**：`AndroidManifest.xml` 未注册任何 `android.permission.BIND_ACCESSIBILITY_SERVICE` 服务。
  * **高敏权限清单片段（全量 `65` 条声明中之高危项）**：
    ```text
    android.permission.ACCESS_BACKGROUND_LOCATION
    android.permission.READ_CONTACTS / WRITE_CONTACTS
    android.permission.READ_CALL_LOG / CALL_PHONE
    android.permission.READ_CLIPBOARD
    android.permission.CAMERA / RECORD_AUDIO
    android.permission.REQUEST_INSTALL_PACKAGES / INSTALL_PACKAGES
    android.permission.SYSTEM_ALERT_WINDOW
    android.permission.USE_FULL_SCREEN_INTENT
    android.permission.RECEIVE_BOOT_COMPLETED
    android.permission.FOREGROUND_SERVICE
    ```
  * **DEX 实测行为与 API 指纹**：命中 `MediaProjection`、`createVirtualDisplay`、`AccessibilityNodeInfo`（`a11y_find_by_text`）、`device_admin_reset_pwd`、`package_installer_session`、`dynamic_dex_loader` 与 `keyguard_pin_check`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部新增网页报告链接（本篇为本地落盘实样独立逆向剖析；同主题战役背景参见仓库同目录 `[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动`）。
* **真实下载样本**：
  * `Trojanized-Telegram-APT` (`org.telegram.messenger`)：MalwareBazaar 归档 [bazaar.abuse.ch/sample/4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42](https://bazaar.abuse.ch/sample/4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42/) | SHA-256 `4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Trojanized-Telegram-APT_4f2de912db0b_4f2de912db0bed6a882b61766e45a5f07003c040505456d36135a9d61c4a7e42.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Trojanized-Telegram-APT_4f2de912db0bed6a.apk`
