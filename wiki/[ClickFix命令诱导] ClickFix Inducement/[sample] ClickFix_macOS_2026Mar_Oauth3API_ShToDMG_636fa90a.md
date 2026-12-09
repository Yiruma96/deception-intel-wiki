# [sample] ClickFix_macOS_2026Mar_Oauth3API_ShToDMG_636fa90a（2026-03-21 macOS ClickFix 终端粘贴与 DMG 伪安装器窃密实样）

* **攻击类型**：macOS 伪安装器社会工程学诱导 · ClickFix 终端命令执行、未签名 DMG 侧载与系统口令/全盘访问权限（TCC FDA）套取
* **活跃时间与地区**：2026-03-21 首次捕获（`MalwareBazaar_MacLocal`） · 面向 macOS 开发者与 Web3 用户群体；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **诱饵样本与伪装应用**：`Oauth3API.dmg`（`bzip2` 压缩封装镜像，原始文件 `221,285` 字节，解压后 HFSX 镜像 `52,465,664` 字节）；释放伪装包 `$HOME/Applications/installer.app`（`CFBundleIdentifier` 为 `com.app.installer`）
  * **恶意家族与签名状态**：`ClickFix-macOS-DMG`（无合法开发者签名，脚本内部采用临时自签名 `codesign -s -`）
  * **远程下载端点与持久化路径**：`hxxps://cdn[.]filestackcontent[.]com/EVvXtHQTTeWyiJ1rM62A`；本地驻留文件 `~/Library/LaunchAgents/com.app.installer.plist`；状态标记 `/tmp/installer_fda_granted`
  * **SHA-256**：`636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/ClickFix-macOS-DMG_636fa90aebab_636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/ClickFix-macOS-DMG_636fa90aebab9853.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Web3 主题引流与镜像挂载

* **行为序列与强迫交互**：
  1. 根据原档案情报上下文，攻击者先以 Web3 `Oauth3API` 认证为由诱骗 macOS 用户接触或下载未签名磁盘镜像 `Oauth3API.dmg`（本地样本为 DMG 载体本身，不含上游网页 HTML）。
  2. 用户挂载镜像后，Finder 窗口（卷名 `Install`）在窗口内附带面向 Terminal 的分步安装指引，诱导用户脱离常规图形化拖拽验证，直接以 Shell 方式执行镜像内脚本 `Install.sh`。
* **真实诱骗原话 / 界面文案**：

> **【DMG 卷内终端安装引导文案（镜像二进制实测）】**
> * `"How to install:\n1. Open Terminal (double-click the Terminal icon in this window)\n2. Copy and paste this command into Terminal:\n   bash \"/Volumes/Installer/Install.sh\"\n3. Press Enter and follow the on-screen instructions"`（英语：“安装方法：1. 打开终端（双击此窗口中的 Terminal 图标） 2. 将以下命令复制并粘贴到终端中：bash "/Volumes/Installer/Install.sh" 3. 按回车键并按屏幕提示操作”）

#### 阶段 2：二阶段载荷拉取与 Gatekeeper 隔离标记清除

* **行为序列与强迫交互**：
  1. 镜像内脚本将一段 Base64 编码内容解码后直接送入 `bash` 执行，在终端打印 `"Downloading..."` 伪装正常安装进度，同时从 `cdn[.]filestackcontent[.]com` 拉取二阶段可执行体至 `/tmp/client_download`。
  2. 脚本为临时文件赋予可执行权限并调用扩展属性清理命令移除 `com.apple.quarantine` 隔离属性，规避 macOS Gatekeeper 运行阻断，随后输出 `"OK"`。
* **真实诱骗原话 / 界面文案**：

> **【终端伪装下载进度回显】**
> * `"Downloading..."`（英语：“正在下载……”）
> * `"OK"`（英语：“完成”）

#### 阶段 3：终端循环索要并本地核验系统登录密码

* **行为序列与强迫交互**：
  1. 完成载荷下载后，脚本进入死循环在 `/dev/tty` 向用户索要 macOS 登录密码，并调用本地目录服务工具对输入密码进行实时真实性校验；若输入为空或校验未通过则持续拦截重试，直至获取有效登录口令。
* **真实诱骗原话 / 界面文案**：

> **【终端交互式密码套取提示】**
> * `"Password: "`（英语：“密码：”）
> * `"Password cannot be empty"`（英语：“密码不能为空”）
> * `"Incorrect password"`（英语：“密码错误”）

#### 阶段 4：隐蔽应用构建、持久化驻留与 TCC 全盘访问权限（FDA）诱导

* **行为序列与强迫交互**：
  1. 获取有效密码后，脚本在 `$HOME/Applications/installer.app` 内生成嵌入式图标、`Info.plist`（配置 `LSUIElement` 与 `LSBackgroundOnly` 为 `true` 以隐藏 Dock 图标）及复制自 `/tmp/client_download` 的二进制主体，并对整个应用包移除隔离属性及重新执行临时自签名。
  2. 随后在 `~/Library/LaunchAgents/` 写入持久化配置 `com.app.installer.plist` 并经 `launchctl` 立即拉起守护进程（将所获用户密码通过环境变量 `CLIENT_PASSWORD` 传入）。
  3. 最后在终端打印引导提示，诱导用户手动前往系统设置开启对 `installer` 的“完全磁盘访问权限”（Full Disk Access），同时以 `120` 秒循环检测标记文件等待授权完成。
* **真实诱骗原话 / 界面文案**：

> **【终端诱导开启完全磁盘访问权限文案】**
> * `"Full Disk Access required"`（英语：“需要完全磁盘访问权限”）
> * `"System Settings > Privacy & Security > Full Disk Access"`（英语：“系统设置 > 隐私与安全性 > 完全磁盘访问权限”）
> * `"Enable 'installer' in the list"`（英语：“在列表中启用 ‘installer’”）
> * `"Waiting for permission..."`（英语：“正在等待授权……”）
> * `"Running but FDA not granted yet"`（英语：“正在运行但尚未授予完全磁盘访问权限”）

---

### 真实样本静态逆向与代码对抗特征

* **bzip2 镜像封装与无证书侧载结构**：落盘样本首部魔数为 `BZh`（`bzip2` 压缩包裹 HFSX 镜像），无合法 Apple 开发者签名证书；镜像内部借助终端操作引导与 `xattr` 剥离机制绕过浏览器下载隔离审查。
* **终端口令校验与后台持久化设计**：解码后的安装脚本利用标准目录服务接口（`dscl`）实现本地口令离线核验以确保密码真实可用，结合 `LSUIElement`/`LSBackgroundOnly` 属性及用户级 `LaunchAgents` 驻留实现无感知后台运行，并通过终端指引诱导受害者主动授予 TCC 完全磁盘访问权限；防御侧应重点阻断未签名磁盘镜像对 `Terminal` 的命令引导、监控非受信任目录对 `LaunchAgents` 的写入及对 `dscl` 认证接口的异常调用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地落地 DMG 实样的静态解包逆向档案；关联背景可参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS.md`）。
* **真实下载样本**：
  * **来源池**：`MalwareBazaar_MacLocal`（情报标签：`ClickFix-sh-dmg, dmg`；原始文件名 `Oauth3API.dmg`）
  * **SHA-256**：`636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/ClickFix-macOS-DMG_636fa90aebab_636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/ClickFix-macOS-DMG_636fa90aebab9853.dmg`
