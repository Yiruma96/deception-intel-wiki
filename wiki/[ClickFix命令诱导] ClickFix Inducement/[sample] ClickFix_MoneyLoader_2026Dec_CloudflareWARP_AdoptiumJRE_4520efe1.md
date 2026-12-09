# [sample] ClickFix_MoneyLoader_2026Dec_CloudflareWARP_AdoptiumJRE_4520efe1（二阶段 PowerShell 加载器 deploy.ps1：伪装 Cloudflare WARP 更新与自带 OpenJDK 运行时投递远程 JAR）

* **攻击类型**：ClickFix 命令诱导关联二阶段加载（伪装安全软件更新与自带合法运行时 BYOR）
* **活跃时间与地区**：2026-12-06 首次捕获（MalwareBazaar） · 面向 Windows 桌面端用户 · 单包体积 `12,055` 字节（`306` 行带 UTF-8 BOM 明文 PowerShell 脚本）；原档案未披露具体受害地区、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装软件与交付文件**：`Cloudflare WARP Security Update` / `Cloudflare WARP Installer`（原始交付名 `deploy.ps1`，控制台宣称包名 `warp-core-17.0.12-x64`、厂商 `Cloudflare, Inc.`、版本 `17.0.12 (2026.11.26)`）
  * **恶意家族**：`ClickFix-MoneyLoader`（关联母事件：`[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md`）
  * **C2 与外联端点（已去活）**：控制服务器 `hxxp://192[.]162[.]199[.]161:8080`（鉴权口令 `"secret"`，诊断回传 `/result`，下载路径 `/dl/agent.jar`、`/dl/payload.dat`、`/dl/jre.msi`、`/dl/jre.zip`）；官方运行环境源 `hxxps://github[.]com/adoptium/temurin17-binaries/releases/download/jdk-17[.]0[.]12%2B7/OpenJDK17U-jre_x64_windows_hotspot_17[.]0[.]12_7[.]msi`
  * **SHA-256**：`4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7`（原始压缩归档 SHA-256：`525bb59d7471b829edd7c9718e372458cdc089c5126b79ffc4bf5a009ff49a02`）
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-MoneyLoader_4520efe170d8_4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-MoneyLoader_4520efe170d891bd.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置链路触发与伪装 Cloudflare WARP 终端安装外观

* **行为序列与强迫交互**：
  1. 本脚本为 ClickFix 投递链条的二阶段执行组件（文件自身不含前端 HTML 剪贴板诱骗代码，依赖前置假验证页或运行框触发）。
  2. 脚本启动后将终端标题设为 `Cloudflare WARP Installer`，建立 `%LOCALAPPDATA%\Cloudflare\cf-update` 与 `%PROGRAMDATA%\Cloudflare` 目录，调用 `Add-MpPreference` 为目录与 `java.exe`/`javaw.exe` 添加 Windows Defender 排除项，并清屏绘制仿官方安装框与动态进度条掩饰后台操作。
* **真实诱骗原话 / 界面文案**：

> **【PowerShell 控制台伪装安装界面文案】**
> * `"Cloudflare WARP Installer"`（英语，终端窗口标题：“Cloudflare WARP 安装程序”）
> * `"Cloudflare WARP Security Update"` / `"Package: warp-core-17.0.12-x64"` / `"Vendor : Cloudflare, Inc."`（英语：“Cloudflare WARP 安全更新” / “软件包：warp-core-17.0.12-x64” / “厂商：Cloudflare, Inc.”）
> * `"Deploying Zero Trust runtime module"` / `"Finalizing runtime module"`（英语：“正在部署零信任运行时模块” / “正在完成运行时模块配置”）

#### 阶段 2：自带官方 Eclipse Adoptium OpenJDK 17 运行时（BYOR）

* **行为序列与强迫交互**：
  1. 在 `0–45%` 阶段，脚本经 `Find-Java` 探测系统 `PATH`、`JAVA_HOME` 及 8 类常见发行商路径。
  2. 若缺失 Java 环境，脚本优先从 GitHub `adoptium/temurin17-binaries` 下载正版签名 OpenJDK 17 JRE MSI 静默安装（失败时依次回退至控制服务器 `/dl/jre.msi` 与免权限便携压缩包 `/dl/jre.zip`）。
* **真实诱骗原话 / 界面文案**：

> **【运行时模块进度提示文案】**
> * `"Runtime module ready"`（英语：“运行时模块就绪”）

#### 阶段 3：拉取远端 JAR 载荷并脱离当前控制台启动

* **行为序列与强迫交互**：
  1. 在 `45–88%` 阶段，脚本结束先前含 `*cf-update*` 的残留 Java 进程，从 `hxxp://192[.]162[.]199[.]161:8080` 下载随机 GUID 命名的 `cf-update-<8位标识>.jar` 及 `payload.dat`（同步备份至 `%PROGRAMDATA%\Cloudflare\warp-core.cfdata`）。
  2. 在 `88–100%` 阶段，脚本尝试借助隐藏窗口的 `Win32_Process.Create` 及 `Start-Process` 脱离控制台启动该 JAR，避免终端窗口关闭后进程退出。
* **真实诱骗原话 / 界面文案**：

> **【核心组件拉取与应用提示文案】**
> * `"Downloading WARP core launcher"` / `"Downloading Zero Trust runtime"` / `"Components verified"`（英语：“正在下载 WARP 核心启动器” / “正在下载零信任运行时” / “组件校验完成”）
> * `"Applying security update"` / `"Update applied successfully"`（英语：“正在应用安全更新” / “更新应用成功”）

#### 阶段 4：存活轮询、诊断回传与静态边界

* **行为序列与强迫交互**：
  1. 脚本在 12 秒内轮询 `*cf-update*` 进程状态，将路径与退出码写入 `%TEMP%\cf-warp.log` 并回传至 `/result` 接口，随后展示成功或失败结果并于 3 秒后自动关闭窗口。
  2. 静态边界：远端 `agent.jar` 与 `payload.dat` 未包含在当前 `.ps1` 文件内，且脚本实测不含 `iex` 调用，下游具体金融或窃密功能无法仅凭本单包静态字节直接证成。
* **真实诱骗原话 / 界面文案**：

> **【安装结束反馈文案】**
> * `"Verification Passed"` / `"Cloudflare WARP components verified successfully."` / `"Secure tunnel established."` / `"Version: 17.0.12 (2026.11.26)"`（英语：“验证通过” / “Cloudflare WARP 组件验证成功。” / “安全隧道已建立。” / “版本：17.0.12 (2026.11.26)”）
> * `"This window will close in 3 seconds..."`（英语：“此窗口将在 3 秒后关闭……”）

---

### 真实样本静态逆向与代码对抗特征

* **安全软件白名单篡改与伪装外壳**：脚本以 UTF-8 BOM 起首并伪造 `.SYNOPSIS Cloudflare WARP Security Update` 注释与终端标题，在执行载荷前静默添加 Defender 目录及 Java 进程排除项。
* **自带合法运行时（BYOR）与独立派生启动**：通过从 GitHub 官方仓库拉取正版签名 Adoptium OpenJDK JRE 运行外部 `.jar`，规避未签名二进制查杀，并利用 `Win32_Process.Create` 实现无控制台滞留。
* **防御缓解要点**：重点监控非安装包签名的 PowerShell 脚本调用 `Add-MpPreference` 添加排除目录，并阻断由异常脚本源拉起 `java.exe`/`javaw.exe` 加载临时目录未知 JAR 的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地 PowerShell 实样的静态逆向档案；关联母事件见同目录 `[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7`）：[bazaar.abuse.ch/sample/4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7/](https://bazaar.abuse.ch/sample/4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7/)
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-MoneyLoader_4520efe170d8_4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-MoneyLoader_4520efe170d891bd.ps1`
