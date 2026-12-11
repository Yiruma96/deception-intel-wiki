# [sample] APT_Lazarus_DaclsSubMenuNib_846d8647（朝鲜 Lazarus 重打包 TinkaOTP 将跨平台后门藏于界面资源 SubMenu.nib）

* **攻击类型**：APT 仿冒安全工具侧载投毒与模块化远控植入（重打包开源双因素认证工具 `TinkaOTP` 制作带自定义安装背景图的 `TinkaOTP.dmg`，利用正常 OTP 验证码功能作掩护，将 64 位 `x86_64` Mach-O 远控载荷伪装成界面布局资源文件 `SubMenu.nib` 并通过 `LaunchAgents`/`LaunchDaemons` 持久化）
* **活跃时间与地区**：收录于 Objective-See 恶意样本归档（关联 Objective-See `blog_0x57` 披露报告及父事件 `[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md`） · 靶向 macOS 等多端用户及加密/安全相关从业者 · 原旧档案未披露具体受害设备总量与涉案金额。
* **涉事软件与样本**：
  * **归因组织与恶意家族**：`Lazarus` / `Dacls`（macOS 模块化 RAT）
  * **归档包与核心成员（`Dacls.zip`，`6,708,413` 字节，共 `3` 项，密码 `infect3d`）**：
    * `Dacls/TinkaOTP.dmg`：`6,462,928` 字节 zlib 压缩 UDIF 磁盘镜像（magic `7801edd0210a0201`，解压后 `15,009,792` 字节，含自定义 Finder 拖拽安装背景图 `has_bg_image=true`，内含 `com.apple.dt.runtime.swiftCore` / `swiftCoreFoundation` / `swiftCoreGraphics` / `swiftDarwin` 等 Swift 运行时组件与 `x86_64` Mach-O，`sym_count=33720`，`LSUIElement=false`）
    * `Dacls/SubMenu.nib`：`673,092` 字节，名义上为 macOS Interface Builder `.nib` 界面资源，实测 magic `cffaedfe07000001`（64 位 `x86_64` Mach-O 可执行文件），内嵌 `wolfSSL`、`CMataNet` 网络通信类、`/bin/bash` 与持久化 plist 路径
    * `Dacls/readme.txt`：`331` 字节说明文档（内附 Objective-See 报告与 VirusTotal 检测链接）
  * **持久化路径与伪装标识**：`/Library/LaunchAgents/com.aex-loop.agent.plist`、`/Library/LaunchDaemons/com.aex-loop.agent.plist`、`/Library/Caches/com.apple.appstore.db`
  * **实样哈希与本地样本总库路径**：
    * `Dacls/TinkaOTP.dmg` SHA-256：`899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53`
    * `Dacls/SubMenu.nib` SHA-256：`846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6`
    * 外层归档 `Dacls.zip` SHA-256：`c4833f2df029efe1a93aa82860c1e927a613282455f58e363143fdda85ff2acd`
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Dacls_899e66ede956_Dacls.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Dacls_899e66ede95686a0.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒开源 2FA 工具 `TinkaOTP.dmg` 投递与诱导挂载

* **行为序列与强迫交互**：
  1. 攻击者将开源两步验证器（2FA）工具 `TinkaOTP` 重新打包为恶意磁盘镜像 `TinkaOTP.dmg`（`6,462,928` 字节），通过外部站点或直链诱导用户下载并挂载运行。
  2. 挂载后的 `TinkaOTP.dmg` 呈现带有自定义背景图（`has_bg_image=true`）的标准 Finder 拖拽安装布局，外观与正版开源双因素认证工具一致，降低用户警惕。
* **真实诱骗原话 / 界面文案**：原文及本地实样未提取到钓鱼下载页文本或自绘密码框弹窗文案。

#### 阶段 2：正常 OTP 功能掩护与 `.nib` 界面资源后缀伪装

* **行为序列与强迫交互**：
  1. 受害者将仿冒应用拖入 `/Applications` 并启动后，应用表面依赖内嵌 Swift 运行时正常运转并保留两步验证（OTP）界面与功能，避免引起怀疑。
  2. 与此同时，真正的恶意远控核心二进制被重命名为 macOS 界面布局资源文件名 `SubMenu.nib`（`673,092` 字节）藏于应用资源中，以非可执行文件后缀绕过粗放的文件类型排查。
* **真实诱骗原话 / 界面文案**：本阶段以正版 2FA 工具 `TinkaOTP` 功能与 `.nib` 资源名伪装作掩护，无独立诱骗弹窗原话。

#### 阶段 3：`LaunchAgents`/`LaunchDaemons` 持久化驻留与系统缓存伪装

* **行为序列与强迫交互**：
  1. 对本地解包实体 `846d8647_SubMenu.nib` 进行静态字符串提取可见，该 `x86_64` Mach-O 二进制内嵌 Apple Property List XML 模板与持久化路径 `/Library/LaunchAgents/com.aex-loop.agent.plist` 及 `/Library/LaunchDaemons/com.aex-loop.agent.plist`。
  2. 同时二进制内引用了伪装成苹果商店数据库的本地缓存路径 `/Library/Caches/com.apple.appstore.db` 与 `/bin/bash` 执行接口，实现驻留自启与隐蔽存储。
* **真实诱骗原话 / 界面文案**：

> **【持久化与缓存路径伪装标识（`SubMenu.nib` 实样明文提取）】**
> * `/Library/LaunchAgents/com.aex-loop.agent.plist`
> * `/Library/LaunchDaemons/com.aex-loop.agent.plist`
> * `/Library/Caches/com.apple.appstore.db`

#### 阶段 4：`wolfSSL` 加密通道回连与模块化远控插件执行

* **行为序列与强迫交互**：
  1. `SubMenu.nib` 二进制静态链接 `wolfSSL` 加密通信库及自定义 C++ 网络模块 `CMataNet`（含 `make_connection`、`MataConnect`、`http_send_get`、`http_send_post` 等符号），支持加密 HTTP 会话与参数上报。
  2. 结合 Objective-See 对 Lazarus `Dacls` 家族的公开动态分析，该载荷作为跨平台模块化 RAT（对应微软/卡巴斯基等报告中的 `Dacls` / `Mata` 框架关联组件），可接收 C2 指令执行文件窃取、`/bin/bash` 命令执行及下发扩展功能插件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`TinkaOTP.dmg` 容器与内层运行时结构（`899e66ed_TinkaOTP.dmg`）**：
  * 磁盘实测为 `6,462,928` 字节 zlib 压缩 UDIF DMG（magic `7801edd0210a0201`），解压后 `15,009,792` 字节，含自定义安装背景图（`has_bg_image=true`）。
  * 内层封装 `com.apple.dt.runtime.swiftCore`、`swiftCoreFoundation`、`swiftCoreGraphics`、`swiftDarwin` 等 Swift 运行时 plist（`LSUIElement=false`，无敏感 `usage_descs` 声明）及 `x86_64` Mach-O（`sym_count=33720`，依赖 `CoreFoundation`、`Foundation`、`libobjc`）。
* **`SubMenu.nib` 二进制伪装与核心符号（`846d8647_SubMenu.nib`）**：
  * 扩展名为 `.nib`（界面布局资源文件），实测文件体积 `673,092` 字节、magic `cffaedfe07000001`（标准 64 位 `x86_64` Mach-O 可执行文件），链接 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib`。
  * **持久化与系统路径明文**：
    ```text
    /Library/LaunchAgents/com.aex-loop.agent.plist
    /Library/LaunchDaemons/com.aex-loop.agent.plist
    /Library/Caches/com.apple.appstore.db
    /bin/bash
    ```
  * **加密通信与网络类符号（C++ / wolfSSL）**：
    * `_wolfSSL_library_init`、`_wolfSSL_connect`、`_wolfSSL_BIO_new_socket`、`_wolfSSL_CTX_sess_connect`
    * `__Z11MataConnectv`、`__Z15make_connectionPcS_`、`__Z13http_send_getPc`、`__Z14http_send_postPciP12http_param_t`、`__Z21make_http_post_headerPcS_iS_`、`__Z20CMataNet_CloseSocketP9_CMataNet`
* **归档随附说明原文（`Dacls/readme.txt`，`331` 字节）**：
  ```text
  DACLS

  writeup(s):
  https://objective-see.com/blog/blog_0x57.html

  file(s):
  TinkaOTP.dmg -> https://www.virustotal.com/gui/file/899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53/detection

  SubMenu.nib -> https://www.virustotal.com/gui/file/846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6/detection
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See Blog (blog_0x57): DACLS Writeup（归档内 `readme.txt` 附带链接）](https://objective-see.com/blog/blog_0x57.html)
  * [VirusTotal 检测记录：TinkaOTP.dmg (`899e66ed...`)](https://www.virustotal.com/gui/file/899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53/detection)
  * [VirusTotal 检测记录：SubMenu.nib (`846d8647...`)](https://www.virustotal.com/gui/file/846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6/detection)
  * 关联父事件档案：[朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）](./%5BAPT%5D%20%E6%9C%9D%E9%B2%9CLazarus%E4%B8%8ESlow%20Pisces%E8%B7%A8%E4%BB%A3macOS%E8%A1%8C%E5%8A%A8%EF%BC%88Dacls%E3%80%81WatchCat%E3%80%81GMERA%E3%80%81BotKing%E4%B8%8ERNStealer%EF%BC%89.md)
* **真实下载样本**：
  * `Dacls/TinkaOTP.dmg` 完整 SHA-256：`899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53`
  * `Dacls/SubMenu.nib` 完整 SHA-256：`846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6`
  * 外层归档 `Dacls.zip` 完整 SHA-256：`c4833f2df029efe1a93aa82860c1e927a613282455f58e363143fdda85ff2acd`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Dacls_899e66ede956_Dacls.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Dacls_899e66ede95686a0.dmg`
  * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/846d8647d27a0d72/inner_extracted/899e66ed_TinkaOTP.dmg`、`诱骗类调研wiki/corpus/samples/unpacked/846d8647d27a0d72/inner_extracted/846d8647_SubMenu.nib`
