# [事件] AndroidOS_KeepSpy调试证书间谍木马与Rokarolla字库藏DEX双案例：抢占默认短信包及135条指令全链路接管通知与通话案

* **攻击类型**：Android 银行木马与间谍软件（默认短信应用角色抢占、调试证书签名伪装、多阶段载荷藏匿、无障碍与通知监听滥用、动态覆盖层钓鱼）
* **活跃时间与地区**：
  * **AndroidOS_KeepSpy.NGPCA**：2023 年 12 月 4 日发现，2023 年 12 月 7 日 Trend Micro 披露；全球在野传播（已确认感染报告）。
  * **Rokarolla**：基础设施最早于 2026 年 2 月 5 日注册，2026 年 4 月 2 日 Koodous 收录样本，2026 年 6 月–9 月持续观察到证书签发与 DNS 解析活动，2026 年 9 月 21 日 Dark Atlas 披露；面向全球移动端银行与认证通道。
* **涉事软件与样本**：
  * **KeepSpy 样本（`AndroidOS_KeepSpy.NGPCA`）**：别名 `Trojan-SMS.AndroidOS.Agent`（IKARUS）、`TrojanSMS.Agent.DQA`（NOD32）；文件大小 `2,311,681` 字节 APK；采用调试证书（Debug Certificate）签名并混淆包名。
  * **Rokarolla 样本（`com.eje.clx`）**：伪装应用名称 `"TikTok"`（混用西里尔字符、希腊字符与不可见连接符），版本 `code 1 / name 1.0`（compileSdk 35 / minSdk 30 / targetSdk 33），文件大小 `13,595,861` 字节（畸形 ZIP 元数据，含 761 个 ZIP 成员，v2/v3 签名已校验通过，内置 2048 位 RSA 证书）。
    * **外层 APK 哈希**：SHA-256 `726095e56c693977b7796dc7cead2e2a49551d77d3f442aaa28997615ba07e99`，MD5 `114377794c485b464a09d8a712fdf89a`，SHA-1 `0bcad256c661a9de209d4d148901c51be1906896`。
    * **加载器与载荷哈希**：外层加载器 DEX SHA-256 `585867a89fd38b3f43423fc92e6093d0a6b1e0edf71f7351296d8551d70dfb34`；包裹资产（`1,758,522` 字节）SHA-256 `83151a593966689546f4749e51fc54aea16602360747343f3ecc02eedb31e2df`；解码后输出为 `page/moAajk.ttf`（对应 ZIP SHA-256 `24dd3b5488782ca9a95456eef1560fc9258ae75e5552668b486053d700903c9d`），内含 `4,082,008` 字节 DEX 039 主载荷，SHA-256 `47e353081da5d5adfa6f6c10d5949a2ad13149707e0417da3b1230f94414b0d8`；签名证书 SHA-256 `38b9dd49e45ea2a761517a2bbf01743c65663ee533de031c0cf7d26125502fe3`。
    * **网络基础设施**：样本内嵌 HTTPS 基址 `morevoms.cfd`（2026-09-14 解析至 `79.137.202.216`）与 `beralisvc.info`（2026-06 解析至 `79.137.202.216`，2026-07 迁至 `178.173.248.132`）；同簇被动关联域名 `abiorime.cfd`、`blestorians.cfd`（解析至 `62.60.216.130`）及运行时生成 `.xyz` 回退域名机制。
    * **高危权限与组件**：清单声明 33 项权限（涵盖短信收发读写、MMS/WAP Push、通话与电话状态、联系人、悬浮窗、包查询、通知监听、双无障碍服务、前台服务、唤醒锁、电池优化豁免、外部存储管理、系统设置写入及安装包请求等），包含 11 个 Activity、6 个 Service、8 个 Receiver 与 2 个 Provider。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装侧载与多阶段释放

* **行为序列与强迫交互**：
  1. **KeepSpy 变体**：攻击者以常规实用或通讯类 APK 形式分发经过包名混淆与代码保护的安装包，且直接使用调试证书签名绕过正规应用商店审核。
  2. **Rokarolla 变体**：攻击者通过混用西里尔字母、希腊字母及不可见连接符构造仿冒 `"TikTok"` 应用标签诱导侧载安装。该 APK 构造了不一致的 ZIP 压缩字段与 CRC 校验值（含 12 个超长文件名成员），外层包含 9 个合法 DEX 039 文件以干扰常规静态解析工具。
  3. **动态释放主载荷**：Rokarolla 安装启动后，在常规 Activity 运行前先由入口 Application 类 `net.chef.talent.Drealmyself` 读取偏移 `0x5140EE` 处的加密资产，利用硬编码 ASCII 密钥 `oNG` 执行流变换解码，将还原出的载荷以伪字体路径 `page/moAajk.ttf` 写入私有目录，并通过类加载器注入 `4,082,008` 字节主 DEX 载荷，同时拉起黏性前台服务 `Xfbhds`（创建静默通知渠道 `HeartbeatChannel`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒应用桌面显示标签】**
> * `"TikTok"`（采用异体字形与不可见连接符伪装）

#### 阶段 2：端内高危权限与系统默认角色诱骗

* **行为序列与强迫交互**：
  1. **KeepSpy 抢占默认短信角色**：启动后主动查询系统当前默认短信应用，并向用户发起替换请求，诱导用户确认将恶意应用设为设备默认短信应用（Default SMS Package）。
  2. **Rokarolla 组合索权**：诱导用户依次开启声明为 `"TikTok"` 的无障碍服务 `hLcsddRF`（或备用声明为 `"Software Update"` 的无障碍服务 `PBjIoK`）、通知监听服务 `mlMgEpJh`、悬浮窗权限以及短信/通话筛选角色（`BmjjSWj`/`gxhAU`、`dZqLv`），同时请求豁免电池优化以维持后台存活。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务诱导名称】**
> * `"TikTok"`（主无障碍服务 `hLcsddRF` 显示名称）
> * `"Software Update"`（软件更新，备用无障碍服务 `PBjIoK` 显示名称）

#### 阶段 3：远程指令调度与动态覆盖层诱导

* **行为序列与强迫交互**：
  1. 黏性前台服务 `Xfbhds` 以约 60 秒为默认周期向服务端 `/heartbeat.php` 上报设备 ID、屏幕状态、电量、充电状态及网络类型，并接收服务端下发的 `command` 与 `params` 交给包含 **135 个字面指令标签**的分发器 `g5.i1.c1` 执行。
  2. 通过独立服务端接口动态拉取受控目标应用列表与 HTML 映射表，在用户打开目标金融应用时由 `MyOverlayActivity` 或 `WebViewActivity` 瞬时弹出覆盖层（包括实时覆盖、阻断触摸覆盖、加载等待页、黑屏遮罩以及 PIN/图案锁收集界面），通过 JavaScript 桥接 `HtmlUpdater.updateHtml()` 将界面内容缓存在本地 `cached_html` SQLite 表中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段覆盖层弹窗的具体欺诈文案（钓鱼 HTML 页面由远端动态下发与按语言翻译）。

#### 阶段 4：全渠道窃密、交互劫持与外带收割

* **行为序列与强迫交互**：
  1. **KeepSpy 信息窃取与代发**：借默认短信包身份独占短信收发能力，枚举并回传设备运行进程、运行服务、已安装应用列表、设备账户、本机号码、厂商及型号信息。
  2. **Rokarolla 跨通道认证接管**：
     * **界面与伪 VNC 操作**：通过 `AccessibilityNodeInfo` 树读取界面节点文本、上传界面树并支持文本查找、坐标点击、滑动及手势注入；结合高频屏幕截图与服务端 OCR 文本识别定位坐标（包括专用于识别并点击 `"Cancel"` 按钮的分支逻辑），实现远程实时观察与代操作。
     * **通知与通信拦截**：通知监听服务 `mlMgEpJh` 收集交易提醒与验证码通知并可选择性清除以屏蔽受害者察觉；短信与 WAP Push 接收器（`OnwgPWy`、`ZrVAOk`）结合通话筛选服务 `dZqLv` 与电话状态监听 `CLqLdq` 协同拦截短信验证码并阻断或干扰来电，同步外传凭据、联系人及剪贴板内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层混淆与反分析包装**：外层 APK 利用畸形 ZIP 元数据干扰静态工具，核心载荷经静态流加密伪装为 `page/moAajk.ttf` 字体文件并由 `net.chef.talent.Drealmyself` 在运行时解密注入；此外，部分经翻译的界面锚点配置采用 Android Keystore（别名 `anchor_decrypt_key`）中 2048 位 RSA 密钥配合 RSA-OAEP（主路径 SHA-256/MGF1-SHA256，兼容回退路径 SHA-1/MGF1-SHA1）解封 32 字节密钥后，以 `AES/GCM/NoPadding` 进行应用层解密。
* **关键高危组件分工清单（Rokarolla 主载荷）**：
  * `hLcsddRF` / `PBjIoK`：双无障碍服务（界面树遍历、节点操作、手势注入、截屏与系统界面导航）。
  * `mlMgEpJh`：通知监听服务（读取并选择性取消系统与金融通知）。
  * `Xfbhds`：黏性前台服务（`START_STICKY`，轮询心跳与指令分发）。
  * `OnwgPWy` / `ZrVAOk` / `BmjjSWj` / `gxhAU`：覆盖 `SMS_RECEIVED`、`SMS_DELIVER`、MMS WAP Push 及默认短信角色切换流。
  * `dZqLv` / `CLqLdq`：通话筛选服务与电话状态接收器（拦截或中断通话）。
  * `MyOverlayActivity` / `WebViewActivity`：动态加载与切换可触控/不可触控覆盖层。
* **行为与基础设施检测要点**：重点关联非通信/非工具类应用异常申请默认短信角色（`ROLE_SMS`）、同时启用无障碍与通知监听权限、在私有目录释放伪字体扩展名 DEX/ZIP 文件，以及黏性前台服务与动态生成的 `.xyz` 域名心跳通信模式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Rokarolla Android Banking Trojan Analysis: RC4 Font-Disguised 4MB DEX & 135-Command Notification/SMS/Call Dispatcher - Dark Atlas](https://darkatlas.io/blog/rokarolla-android-banking-trojan)
  * [AndroidOS_KeepSpy.NGPCA Threat Analysis: Debug-Signed Spyware Replacing Default SMS Package - Trend Micro](https://www.trendmicro.com/vinfo/jp/threat-encyclopedia/malware/androidos_keepspy.ngpca)
