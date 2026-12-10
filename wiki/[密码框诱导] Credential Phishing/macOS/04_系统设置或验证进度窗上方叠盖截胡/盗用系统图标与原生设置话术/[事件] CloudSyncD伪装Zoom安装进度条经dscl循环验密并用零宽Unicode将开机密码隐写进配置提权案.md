# [事件] CloudSyncD伪装Zoom安装进度条经dscl循环验密并用零宽Unicode将开机密码隐写进配置提权案

* **攻击类型**：macOS 伪装磁盘映像（DMG）后门投递（虚假授权弹窗凭据钓鱼、零宽 Unicode 本地密码隐写与 `sudo` 提权）
* **活跃时间与地区**：2026年9月15日首次在 VirusTotal 捕获开发中构建，两天后发现配置活跃 C2 域名的多份部署样本；Jamf Threat Labs 于2026年9月30日公开披露；波及全球 macOS 用户（通用 Mach-O 覆盖 Apple Silicon 与 Intel 双架构）
* **涉事软件与样本**：伪装载体为假冒 Zoom 安装盘（挂载卷名 `Zoom`，主释放器 `Zoom.app/Contents/MacOS/app_installer`，ad-hoc 自签名）；恶意家族 `CloudSyncD`（C++/Objective-C 双阶段后门，二阶段配置守护进程与伪装进程名均为 `cloudsyncd`，内嵌通用 Mach-O 约 756 KB，Apple Silicon 切片签名标识 `main-arm64.out`、Intel 切片签名标识 `cshelper`，应用包 `Resources` 目录另附独立签名副本）；关键 Objective-C 类 `AuthDialog`、`CSURLInsecureDelegate`；关键本地路径 `~/.config/zoom/data.json`、`/tmp/.app_swap_<pid>.sh`、`~/.local/share/cloudsync/.config/logs/sync.err`；外联特征为至少 2 个注册于 2011 年同一注册商且位于 Cloudflare 后的 C2 域名（URI 路径伪装为 jQuery 脚本请求；原文未披露具体域名与 SHA-256 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 DMG 挂载与 Gatekeeper 人工绕过诱导

* **行为序列与强迫交互**：
  1. 受害者下载并挂载伪装成 Zoom 视频会议客户端的恶意磁盘映像（DMG），磁盘映像以名为 `Zoom` 的卷挂载后，呈现标准 macOS 安装器布局：左侧为 `Zoom` 应用图标，右侧为 `Applications` 文件夹替身。
  2. 由于恶意应用包仅使用 ad-hoc 自签名，直接双击会遭 macOS Gatekeeper 拦截无法运行；攻击者在 DMG 窗口背景大图中专门绘制带编号的 `Setup` 操作指引，引导受害者手动打开系统设置点击 `Open Anyway` 并输入管理员密码放行，从而自行解除系统签名拦截并执行 `Zoom.app/Contents/MacOS/app_installer`。
* **真实诱骗原话 / 界面文案**：

> **【DMG 窗口背景 `Setup` 图文指引（实景截图提取）】**
> * `"1. Go to Apple menu > System Settings (or System Preferences on older macOS)."`（1. 前往苹果菜单 > 系统设置（或旧版 macOS 上的系统偏好设置）。）
> * `"2. Click on Privacy & Security in the sidebar."`（2. 在侧边栏中点击“隐私与安全性”。）
> * `"3. Scroll down to the \"Security\" section and click Open or Open Anyway."`（3. 向下滚动至“安全性”部分，点击“打开”或“仍要打开”。）
> * `"4. Enter your administrator password and click OK."`（4. 输入您的管理员密码并点击“好”。）

#### 阶段 2：虚假下载进度条与 `dscl` 循环验密窃取本机密码

* **行为序列与强迫交互**：
  1. 受害者放行并启动 `app_installer` 后，界面先弹出显示 `"Downloading Zoom..."` 的虚假进度窗口；该进度条在后台没有任何真实网络下载流量的情况下自行推进，以此营造客户端正在正常拉取更新的假象。
  2. 紧接着，Objective-C 类 `AuthDialog` 弹出高仿 macOS 系统认证样式的密码授权对话框（顶部带黄色锁图标，预设当前用户名输入框与密码输入框，配 `Cancel` / `OK` 按钮）。
  3. 当受害者输入密码后，释放器直接调用系统工具 `dscl` 对本机账户进行真实性校验；若输入错误则重复弹出该对话框死循环校验，直至捕获到真实有效的本机登录密码为止。
  4. 验密通过后，释放器尝试对扩展包 `.r.tar.gz` 发起 3 次递增长超时的下载请求（分析所见构建中包 URL 为空而失败，并记录 `[installer] Skipping embedded app extraction (HAS_EMBEDDED_APP not defined)`），随后在系统临时目录拼装执行 `.app_swap_<pid>.sh` 脚本尝试在 2 秒延迟后删除原诱饵包、移入替身应用并调用 `open` 打开以掩人耳目（脚本执行后双向自删）。
* **真实诱骗原话 / 界面文案**：

> **【虚假安装进度窗口文案】**
> * `"Downloading Zoom..."`（正在下载 Zoom...）
>
> **【`AuthDialog` 伪造系统授权弹窗文案（正文与实景截图）】**
> * `"Application wants to make changes."`（应用程序想要进行更改。）
> * `"Enter your password to allow this."`（输入您的密码以允许此操作。）
> * `"To allow this, enter your password."`（若要允许此操作，请输入您的密码。）

![阶段 2 实景（报告原图）：后台 Zoom 磁盘映像背景图中的 Gatekeeper 绕过 Setup 指引与前台弹出的 AuthDialog 伪造系统密码授权框](../../../../assets/report_screenshots/p1_perm/www-jamf-com-9865611e85_e9b8a94c.png)

#### 阶段 3：零宽 Unicode 密码隐写与 `sudo` 提权启动二阶段载荷

* **行为序列与强迫交互**：
  1. 取得真实开机密码后，CloudSyncD 并不将密码外传至远端，也不内置收集浏览器数据、钥匙串条目或加密货币钱包的功能（借此规避传统窃密器特征检测），而是将密码写入看似正常的配置文件 `~/.config/zoom/data.json`（含 `theme`、`language`、`notifications` 等常规应用配置项）。
  2. 恶意软件将密码先做 Base64 编码，前后各填充 32 至 64 个随机生成的字符后写入 `data.json` 的 `cache` 字段；在相邻的 `version` 字段可见字符 `"1.0.0"` 之后，紧接拼入 48 个不可见的零宽 Unicode 字符（由 `U+200B` ZERO WIDTH SPACE 与 `U+200C` ZERO WIDTH NON-JOINER 构成），用来编码实际密文在 `cache` 串中的偏移量与长度（例如报告示例解码为偏移量 64、长度 8）；因每次随机填充长度不同，偏移量每次均变化。
  3. 释放器不从网络下载二阶段木马，而是从自身内部提取约 756 KB 的通用 Mach-O 载荷（同时在应用包 `Resources` 目录另存一份独立签名副本），先将其写入匿名文件描述符尝试通过 `/dev/fd` 进行无文件内存执行。
  4. 受 macOS 系统完整性保护（SIP）阻断，无文件执行以 `/dev/fd spawn failed rc=13` 失败；释放器随即转入降级分支，调用 `mkstemp` 将载荷临时写入磁盘，并利用此前捕获的受害者登录密码通过 `sudo` 以 root 特权启动二阶段后门。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`cloudsyncd` 隐蔽日志、主机勘测与高频加密信标外联

* **行为序列与强迫交互**：
  1. 二阶段植入体运行后，执行 `sh -c mkdir -p '<install dir>/.config/logs' 2>/dev/null` 创建日志目录（加密配置中预设的安装路径指向 `~/.local/share/cloudsync/.config/logs/sync.err`，守护进程名与进程伪装字段均设为 `cloudsyncd`；在报告沙箱实测中载荷直接自暂存路径以原文件名运行，仅生成 `sync.err`，未观察到 LaunchAgent 或 LaunchDaemon 持久化落地）。
  2. 通过 `sh -c /usr/sbin/ioreg -rd1 -c IOPlatformExpertDevice 2>/dev/null` 读取设备硬件 UUID，并使用 ChaCha20-Poly1305 逐行加密写入 `sync.err`（首行 `start` 记录包含 C2 端点、主机标识与尝试次数上限）。
  3. 植入体通过 `sysctl` 与 `ioreg` 收集主机软硬件指纹（字段包括 `hwid`、`cpu_name`、`cpu_cores`、`ram`、`os`、`machine_name`、`user_name`、`mac`、`hw_model` 及原始 `ioreg` 输出），借助 `CSURLInsecureDelegate` 无条件信任服务器提供的任意 TLS 证书，向伪装为普通 jQuery 脚本请求的 C2 URI 发送约 2 KB 的首次主机勘测信息。
  4. 随后后门进入每 8 至 16 秒一次的定期轮询，仅上传硬件 UUID；函数 `handle_task_response` 解析服务端返回的 JSON，若存在 `task` 字段则对其进行 Base64 解码与解密：若结果为 gzipped tar 归档则调用 `/usr/bin/tar` 解包，若为原始 Mach-O 则直接执行（代码内标记为 legacy 路径），实现不下发 Shell 命令而直接投递可执行文件的隐蔽远控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 2 实景（报告原图）：假冒 Zoom 安装器 DMG 窗口，底部内嵌 4 步 Setup 指引诱导用户前往“隐私与安全性”点击“仍要打开”并输入管理员密码绕过 Gatekeeper](../../../../assets/report_screenshots/p1_perm/moonlock-com-5499f0b6bb_0a98b4fc.png)

### 真实样本静态逆向与代码对抗特征

* **关键 Objective-C 类与 TLS 校验绕过**：
  * `AuthDialog`：负责弹窗诱导并循环调用 `dscl` 校验本地账户密码。
  * `CSURLInsecureDelegate`：在双阶段样本中均存在，通过调用 `SecTrustCopyExceptions` 与 `SecTrustSetExceptions` 接受任意服务端 TLS 证书。
* **零宽 Unicode 隐写机制（`~/.config/zoom/data.json`）**：
  * `cache` 字段中将 Base64 编码密码嵌入前后各 32–64 个随机字符填充之间；`version` 字段在 `"1.0.0"` 后附加 48 个 `U+200B`（ZERO WIDTH SPACE）与 `U+200C`（ZERO WIDTH NON-JOINER）编码偏移量与长度。
* **内存执行回退与持久化日志特征**：
  * 匿名文件描述符无文件执行失败日志：`/dev/fd spawn failed rc=13`，随后退回 `mkstemp` 临时落盘 + `sudo` 提权执行。
  * 嵌入式应用包未编译日志：`[installer] Skipping embedded app extraction (HAS_EMBEDDED_APP not defined)`。
  * 临时自毁换包脚本：系统临时目录 `/tmp/.app_swap_<pid>.sh`，由运行时混淆片段拼装并经 `/bin/bash` 执行，延迟 2 秒后删除原应用、移入替代应用并调用 `open` 启动，两分支末尾均删除自身。
  * 二阶段命令行指纹：`sh -c mkdir -p '<install dir>/.config/logs' 2>/dev/null` 与 `sh -c /usr/sbin/ioreg -rd1 -c IOPlatformExpertDevice 2>/dev/null`。
  * 跨构建共享硬编码加密物料：所有已分析构建共用相同的字符串混淆表、安装路径、守护进程/伪装进程名，以及完全相同的 C2 密钥、初始化向量（IV）与逐字符串种子（仅 C2 端点不同）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CloudSyncD: Two-Stage macOS Backdoor Hidden in Fake Zoom Installer Using Zero-Width Unicode - Jamf Threat Labs](https://www.jamf.com/blog/cloudsyncd-macos-backdoor-fake-zoom-installer)
* [Moonlock (2026-10-09) — New macOS Backdoor CloudSyncD Is Hiding in a Fake Zoom Installer](https://moonlock.com/macos-backdoor-cloudsyncd)
* [CloudSyncD macOS Backdoor Hides Behind Fake Zoom DMG, Guides Gatekeeper Override & Conceals Password with Zero-Width Unicode - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/cloudsyncd-macos-backdoor-fake)
