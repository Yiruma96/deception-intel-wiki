# [事件] 安全内参解析macOS ClickFix绕过26.4终端扫描（2026-04）：仿冒苹果磁盘清理支持页与applescript协议诱导链

* **攻击类型**：高危权限与脚本执行诱导 · 仿冒系统支持页 ClickFix 社工攻击（`applescript://` URL 协议唤起脚本编辑器）
* **活跃时间与地区**：2026 年 4 月 13 日由安全内参援引 Jamf 威胁实验室披露 · 面向全球 macOS 用户（重点针对已部署终端粘贴预扫描机制的 macOS 26.4 及更早版本终端）
* **涉事软件与样本**：仿冒苹果官方磁盘清理支持页（实景域名 `cleanupmac.mssg.me`，带搜索广告参数 `gad_source=1`、`gad_campaignid=23708793071`）；滥用系统自带应用「脚本编辑器（Script Editor）」与 `applescript://` 自定义 URL 协议；最终投递家族为 **Atomic Stealer**（Mach-O 窃密木马）；原文未披露样本哈希与 C2 完整域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告引流与仿冒苹果支持页伪装

* **行为序列与强迫交互**：
  1. 攻击者通过搜索广告投放仿冒页面 `cleanupmac.mssg.me`，整体视觉、导航栏与排版高度模仿 Apple 官方支持文档，以「解决 Mac 磁盘空间不足」为由降低受害者戒备。
  2. 页面展示两步式清理指引，并内嵌仿真脚本预览框与「Execute」按钮，以「仅清理临时文件、缓存与旧日志，不影响个人文档」承诺诱导点击。
* **真实诱骗原话 / 界面文案**：

> **【仿冒苹果支持页标题与导语】**
> * `"Reclaim disk space on your Mac"`（回收你的 Mac 磁盘空间）
> * `"Find out how to recover storage when your Mac warns about low disk space, or when there isn't enough room to save, install, or transfer files."`（了解当 Mac 提示磁盘空间不足，或没有足够空间保存、安装或传输文件时如何释放存储空间。）
>
> **【页面引导步骤与无害化承诺文案】**
> * `"Step 1: Open the Cleanup Script — Click the Execute button below — the script will open automatically in Script Editor"`（步骤 1：打开清理脚本——点击下方“执行”按钮，脚本将在脚本编辑器中自动打开）
> * `"Step 2: Confirm and Run — A security prompt will appear — click New Script to continue. In the Script Editor window, press Command (⌘) + R or click the ▶ Play button in the toolbar"`（步骤 2：确认并运行——将弹出安全提示，点击“新建脚本”以继续；在脚本编辑器窗口中按 Command (⌘) + R 或点击工具栏中的 ▶ 播放按钮）
> * `"How this script works: Scans and deletes unnecessary temporary files from the system / Purges stale application caches and old log entries / Recovers storage without affecting your personal documents"`（脚本工作原理：扫描并删除系统不必要的临时文件 / 清除过期应用缓存与旧日志 / 释放空间且不影响个人文档）

![阶段 1 实景（报告原图）：仿冒苹果官方磁盘清理支持页 cleanupmac.mssg.me 及两步式脚本编辑器诱导界面](../../assets/report_screenshots/p1_perm/www-secrss-com-82ebf0590f_1a143fa0.png)

#### 阶段 2：借 `applescript://` 协议绕过终端预扫描并唤起脚本编辑器

* **行为序列与强迫交互**：
  1. Apple 在 macOS 26.4 中新增终端命令预扫描机制，当用户向 Terminal 粘贴恶意命令时自动拦截并弹出强警告，压制了传统 ClickFix 复制粘贴链路。
  2. 攻击者改为在网页「Execute」按钮绑定 `applescript://` URL 方案，省去手动打开终端与复制粘贴操作；点击后浏览器直接弹出外部协议确认框（询问是否允许该网站打开脚本编辑器），将恶意代码自动载入系统原生 Script Editor。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增施害方话术（页面已在阶段 1 预先引导用户通过后续安全提示）。

![阶段 2 实景（报告原图）：攻击者意在绕过的 macOS 26.4 终端粘贴恶意命令预扫描拦截警告框](../../assets/report_screenshots/p1_perm/www-secrss-com-82ebf0590f_39b95704.png)

#### 阶段 3：诱导确认安全提示并手动触发脚本执行

* **行为序列与强迫交互**：
  1. 在 macOS 26.0 及更早版本中，Script Editor 直接载入脚本并允许执行；在 macOS 26.4 中，系统会追加「未识别开发者」警告并要求先保存到磁盘。
  2. 在钓鱼页预先话术（「点击 New Script 继续，再按 `Command + R` 或 ▶ Play 运行」）的心理铺垫下，受害者仅需网页点击与编辑器运行两次交互即可触发载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立新增话术（承接阶段 1 的 Step 2 操作指令）。

#### 阶段 4：无文件多级载荷加载与 Atomic Stealer 植入

* **行为序列与强迫交互**：
  1. 脚本启动后在内存中解码远端地址并拉取二级载荷，全程绕过终端剪贴板检测且避免首阶段原始脚本落地。
  2. 二级载荷进一步解压释放并下载 **Atomic Stealer** 的 Mach-O 可执行文件，最终实现对受感染 macOS 设备的敏感信息窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **执行通道规避架构**：利用浏览器对 `applescript://` 自定义 URI 协议的外部应用唤起能力，将初始执行载体从受预扫描保护的 Terminal 转移至系统自带 Script Editor，属于典型的原生受信任工具滥用与执行规避思路。
* **多级混淆与无文件加载机制**：
  * 首阶段通过字符替换解码还原远端下载路径，并在网络请求阶段关闭 TLS 证书校验以兼容自签名或非可信基础设施，随后经管道交由 `zsh` 内存执行。
  * 二级载荷采用 Base64 编码叠加 Gzip 压缩封装的 Shell 加载结构，在运行时动态解码并拉取最终的 **Atomic Stealer** Mach-O 窃密二进制文件。
* **核心防御边界**：端侧防护需将浏览器的可执行外部协议调用（如 `applescript://`）及 Script Editor 的子进程外连行为纳入与终端同级的策略管控与行为审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MacOS ClickFix攻击升级，改用脚本编辑器绕过防护 - 安全内参](https://www.secrss.com/articles/89346)
