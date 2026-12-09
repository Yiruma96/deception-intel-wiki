# [事件] BTMOB演进版本配置应用级排除VPN隧道并在支付宝数字键盘上方铺设透明触控层逐位窃PIN案

* **攻击类型**：高危权限诱导 · 伪装工具诱导侧载 + 无障碍权限（Accessibility Service）与 `VpnService` 滥用 + 透明触控覆盖层逐位窃密
* **活跃时间与地区**：2026 年 12 月前（Joe Security 于 2026-12-01 发布分析） · 面向全球多语种受害者（含中文支付宝用户，及俄语、葡萄牙语、西班牙语、英语地区用户） · 报告深度剖析了跨 `BT-v3.4.1` 至 `BT-v4.6.1` 五个内部版本的 9 个核心样本（`S01`–`S09`）及 1 个额外对照样本（`BT-v4.5.2`）
* **涉事软件与样本**：
  * **恶意家族**：`BTMOB`（演进自 `SpySolr` 家族，注册协议使用 `Slr_client` 与 `BTVR` 标识）
  * **伪装应用标签与诱饵主题**：`BAPTA`（`S01`，`BT-v3.4.1`，内含仿冒 Sberbank 与 Kaspersky 欺骗界面资源）、`Customer Service`（`S02`/`S03`，`BT-v3.4.1`）、`İp Live Tv`（`S04`，`BT-v4.5.6`）、`Cadastro Central`（`S05`，`BT-v4.5.7`）、`Actualizacion de red`（`S06`/`S07`，`BT-v4.6.0`，含 Claro 主题诱饵）、`ReelShort`（`S08`/`S09`，`BT-v4.6.1`）、`myapp`（`BT-v4.5.2` 对照样本，包名 `migrator.provisioner.handler`）
  * **目标应用与高危权限**：针对支付宝（`com.eg.android.AlipayGphone`）；滥用 Android 无障碍服务（Accessibility Service）、`VpnService`、设备管理器（Device Admin）、默认短信/拨号角色及 `CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`ACCESS_FINE_LOCATION`、`SEND_SMS`、`CALL_PHONE` 等权限
  * **C2 基础设施与端点**：`144.31.219[.]143`（`S01`）、`153.75.95[.]211`（`S02`–`S03`）、`195.160.221[.]203`（`S04`）、`151.243.218[.]230`（`S05`）、`149.104.75[.]82` / `38.54.20[.]48` / `38.60.241[.]72`（`S06`–`S07`）、`104.234.172[.]178`（`S08`–`S09`）、`13.233.187[.]149`（`v4.5.2`）；引导接口 `/yaarsa/private/yarsap_80541.php`、备用探测接口 `/yaarsa/private/log_error.php` 及 WebSocket 通道 `ws://<address>:8080/`
  * **样本 SHA-256（外层 APK）**：
    * `S01` (`BT-v3.4.1` / `BAPTA`)：`65f7fdd393643212cc0658860e0b39aa884eceef204d9559998d27f90e9f2b20`
    * `S02` (`BT-v3.4.1` / `Customer Service`)：`702f86b2ceefd1478ab92584b9d309de36c98875327614c509e7a6ece55978a1`
    * `S03` (`BT-v3.4.1` / `Customer Service`)：`f019d8af7e127145c09a412a11b1a3fad115169e9bcd1a13cd3631b46de4d4c8`
    * `S04` (`BT-v4.5.6` / `İp Live Tv`)：`f439aac4ed720d92ce31fc70dca6abbea56e721d2ef394e6a6cf4dea0676e78e`
    * `S05` (`BT-v4.5.7` / `Cadastro Central`)：`91fb33f47462a968f712594b45e03ad35ec3d6b49977584a47f744240d4593e4`
    * `S06` (`BT-v4.6.0` / `Actualizacion de red`)：`b2bc6d34c0c63b77be89d1c82b20512ad0519839665264c1b7ef13714fee4aaf`
    * `S07` (`BT-v4.6.0` / `Actualizacion de red`)：`e3ccafb7ee726a25874ae10535e7e1b5a80d5a6a2d2942c71c675486ea377800`
    * `S08` (`BT-v4.6.1` / `ReelShort`)：`30eb00691721f8348e6e2545ee9d00ce37dcebc38c72f863d5467344ef5bce03`
    * `S09` (`BT-v4.6.1` / `ReelShort`)：`dadf5f78258461c0c1f756c7be7cff0170f1a24cf25697c266075240d1d04a17`
    * 额外对照样本 (`BT-v4.5.2` / `myapp`)：`51c113aa3be9e9526795d886cc34efd30d42efb47c33c691c86e6102bf536165`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装主题引流与恶意安装包投放

* **行为序列与强迫交互**：
  1. 攻击者围绕不同地区用户需求构建多套伪装诱饵（包括在线客服 `Customer Service`、电视直播 `İp Live Tv`、网络升级 `Actualizacion de red`、短视频应用 `ReelShort`、电信运营商 `Claro` 主题页面以及仿冒 `Sberbank` 和 `Kaspersky` 的欺骗界面），诱导受害者下载并侧载安装外层加固 APK。
  2. 不同活动的样本在引导站点、包名与主题资源上各自定制，但内部均搭载同源的 `BTMOB` 远控核心与两阶段 C2 注册逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导授权无障碍、VPN 与厂商自启保活

* **行为序列与强迫交互**：
  1. 应用启动后运行原生加载器与加壳保护层，释放内层载荷并诱导用户授予 Android 无障碍服务（Accessibility Service）权限。
  2. 在 `v3.4.1` 等早期样本中已内置针对华硕（ASUS）、魅族（Meizu）、小米（Xiaomi）、华为（Huawei）、vivo 和 OPPO 等厂商设备的专属自启适配逻辑，以维持后台存活。
  3. 样本调用 `VpnService.Builder` 配置虚拟专网接口，设置应用级排除列表（Application Exclusions）并调用 `establish()` 建立定制 VPN 通道；在 `v4.5.6` 及后续版本中进一步包含请求默认短信/拨号角色以及激活设备管理器（Device Admin）的逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：针对支付宝数字键盘的透明触控覆盖窃密

* **行为序列与强迫交互**：
  1. 恶意软件利用已获取的无障碍服务持续监测前台应用与界面控件，一旦识别到目标包名 `com.eg.android.AlipayGphone`（支付宝）且弹出支付数字软键盘，立即触发专项窃密流程。
  2. 恶意程序在数字键盘各按键坐标上方精准对齐铺设可接收触控事件的透明覆盖层（Touchable Overlays）。
  3. 当受害者点击屏幕输入支付密码时，覆盖层在记录按键数字的同时将真实触摸事件透传给底层支付宝界面，使受害者正常完成操作而毫无察觉，记录到的每一位数字按 `Alipay|PIN|<digit>` 格式送入 `keys` 上报机制（此外在 `BT-v4.5.2` 对照样本中还发现独立的加密凭证采集模板 `assets/1.bt`、`assets/2.bt`、`assets/3.bt`，分别对应图案、PIN 与密码输入界面）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：两阶段 C2 通信与多维度端侧远控收割

* **行为序列与强迫交互**：
  1. 样本先向 `/yaarsa/private/yarsap_80541.php` 发送 HTTP POST 引导请求，获取以 `Conf:` 为前缀的配置响应（包含 `idf`、`cip`、`sk`、`ad` 等字段），随后拼接 `ws://<address>:8080/` 建立 WebSocket 双向通道，并在注册消息中上报设备信息与 `BTVR` 版本号，后续指令及回传均使用 `Slr_client` 标识的 JSON 报文。
  2. 远控核心在 `v3.4.1` 已具备无障碍自动控制、屏幕采集、相机与麦克风调用、短信与文件操作、代理转发及覆盖层窃密能力；演进至 `v4.5.6`–`v4.6.1` 后进一步扩充了 SSH/Telnet 交互式隧道与 `IOT_BOTNET` 模式 HTTP 洪泛模块、`v4.5.7` 起的屏幕采集状态自检与自动重启恢复机制，以及挂断通话与定时服务保活（维护间隔由 `S04` 的 15 秒调整为 `v4.6.0` 的 20 秒）。

![阶段 4 实景（报告原图）：BTMOB 从外层反分析、原生解密、DPT Shell 脱壳到核心远控能力的完整架构图](../../../../assets/report_screenshots/p1_perm/www-joesecurity-org-42eb1a0cf1_7f90d994.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外层 APK 归档与反编译对抗（`S01`–`S09` 共性特征）**：
  * **ZIP 伪加密标志位冲突**：修改 ZIP 中央目录（Central Directory）通用位标志为 `0x0801`（声称加密且启用 UTF-8），而多数本地文件头仍为 `0x0800`，导致常规解压与静态工具报错，但 `classes.dex` 实际以未加密的 `dex\n035\0` 头部直接存储。
  * **ZIP 路径冲突与畸形 AXML**：构造 `classes.dex/`、`AndroidManifest.xml/` 等同名子路径制造文件与目录冲突，使 Apktool 与 Androguard 解析受阻或丢失包名与 SDK 元数据，而不影响 Android 运行时直接加载。
  * **DEX 反反编译干扰**：在外层 `classes.dex` 方法末尾追加未被引用的异常 `array-data` 载荷，干扰 JADX 等工具的反编译还原。
* **多层原生加载与 DPT Shell 脱壳链路**：
  * 外层原生库（如 `S01` 中的 `libhhcbcu.so`）通过 AES-128-CTR 解密 `assets/nvcgehin` 释放内层 APK；内层 APK 采用开源壳 `DPT Shell` 保护，由 `ProxyComponentFactory` 与 `ProxyApplication` 通过 `JniBridge` 加载原生库，解密 `.bitcode` 节与配置，并从 `classes.dex` 尾部偏移 `0x2394` 处附加的 ZIP 中提取应用 DEX，再结合 `assets/OoooooOooo` 还原被抽空的方法体指令。
  * `BT-v4.5.2` 对照样本未使用上述 ZIP 伪加密与 DPT Shell 壳，而是直接包含 3 个 DEX 文件，保留重复 XOR 字符串编码与 AES-CBC（PBKDF2-HMAC-SHA1 派生密钥）加密配置。
* **清单权限与关键组件标识**：`v4.6.0` 样本在 Manifest 中显式补全 `CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`ACCESS_FINE_LOCATION`、`SEND_SMS`、`CALL_PHONE` 及后台任务组件 `MyJobService`、`DeviceAdminReceiver`。

![静态逆向实景（报告原图）：S01 样本外层对抗、原生解密与 DPT Shell 方法体还原六步链路图](../../../../assets/report_screenshots/p1_perm/www-joesecurity-org-42eb1a0cf1_5404c184.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Evolution of BTMOB Android Malware (v3.4.1 to v4.6.1): VpnService & Alipay PIN Overlay - Joe Security](https://www.joesecurity.org/blog/5240302111297252319)
* 本地真实样本总库归档（SHA-256 `b2bc6d34c0c63b77be89d1c82b20512ad0519839665264c1b7ef13714fee4aaf`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_b2bc6d34c0c63b77be89d1c82b20512ad0519839665264c1b7ef13714fee4aaf.zip`
