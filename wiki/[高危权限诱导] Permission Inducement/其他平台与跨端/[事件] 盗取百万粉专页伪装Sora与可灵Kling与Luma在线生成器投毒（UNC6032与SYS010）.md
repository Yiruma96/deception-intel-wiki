# [事件] 盗取百万粉专页伪装 Sora 与可灵 Kling 与 Luma 在线生成器投毒（UNC6032 与 SYS010）

* **攻击类型**：高危权限诱导（社交广告投毒、伪装生成工具执行欺骗与浏览器托管提权）
* **活跃时间与地区**：2023 年 6 月至 2026 年 11 月 · 全球（重点波及欧洲德、波、意、法、西、荷、比等国及美洲、亚太地区） · 单个仿冒 Midjourney 被盗专页达 120 万粉丝、欧盟触达约 50 万用户（后续新专页达 63.7 万粉）；`UNC6032` 抽样 120 余条 Facebook 广告欧盟触达超 230 万用户，LinkedIn 广告曝光 5 万–25 万次；`Noodlophile` 单帖浏览超 6.2 万次；仿冒 Kling AI 识别约 70 条推广帖；YouTube 幽灵网络累计识别超 3,000 条恶意视频（2025 年产量增至往年 3 倍，单条最高播放 29.3 万次）；`SYS010` 2026 年 10 月起投放数十条广告，单条触达超 6,000 人
* **涉事软件与样本**：伪装平台涵盖 Midjourney、OpenAI Sora、Luma AI（Luma Dream Machine）、Kling AI（可灵）、Canva Dream Lab、CapCut、Adobe Photoshop 及 Wallpaper Engine 等；涉事恶意家族包括 `Rilide Stealer V4`（伪装 Google Translate 扩展）、`Vidar` / `IceRAT` / `Nova Stealer`、`Noodlophile Stealer`（常捆绑 `XWorm`）、`UNC6032` 载荷链（`STARKVEIL`、`COILHATCH`、`GRIMPULL`、`XWorm`、`FROSTRIFT`）、假可灵 `.NET Native AOT` 加载器与 `PureHVNC RAT`、YouTube 幽灵网络分发的 `Lumma` / `Rhadamanthys`（及 `HijackLoader`），以及 `SYS010` 强制策略扩展（Chrome 端 `Docs Helper`、Firefox 端 `Document Hub`）；代表性仿冒域名如 `lumalabsai[.]in`、`klingaimedia[.]com`、`wallpapersengine[.]com`，滥用管理员 UAC 提权、浏览器云管理策略及网页脚本（`scripting`）/Cookie 高危权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：账号劫持与社交广告引流

* **行为序列与强迫交互**：
  1. **劫持高粉专页与广告投放**（Midjourney / Sora / `UNC6032` / 假可灵 / `Noodlophile`）：攻击者先接管既有 Facebook 账号或数十万至 120 万粉丝的专页，更改头像、封面与名称伪装成热门生成式 AI 工具，持续发布盗用或 AI 生成的图文视频提升可信度，并通过 Meta 与 LinkedIn 赞助广告系统向创作者及中小企业精准投流。
  2. **幽灵网络协同造势**（YouTube Ghost Network）：将被盗 YouTube 账号拆分为视频上传、社区发帖与互动刷评三类角色，围绕破解软件（如 Adobe Photoshop、FL Studio）与游戏外挂批量发布教程视频，并由互动账号刷出大量正面评论与点赞制造软件真实可用的假象。
  3. **动态壁纸诱饵切入**（`SYS010`）：自 2026 年 10 月起，通过 Meta 付费广告推广免费 Windows 动态壁纸软件，定向吸引使用同一浏览器管理 Meta Business 资产与广告账户的中小商户及创作者。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 AI 广告与专页标语】**
> * `"Convert Image to Video with AI"`（用 AI 将图片转为视频）
> * `"Luma Dream AI Machine"`（Luma 梦境 AI 生成机）
>
> **【原文转述话术】**
> * 仿冒专页与广告宣称提供 Midjourney、Sora、Luma AI、Kling AI 或免费动态壁纸软件的免费试用、功能增强及桌面新版下载；YouTube 幽灵网络利用受控账号在评论区密集发表正面反馈，鼓励观众下载运行破解工具。

#### 阶段 2：伪造交互工作台与诱导关闭防护下载

* **行为序列与强迫交互**：
  1. **模拟在线生成流**（`UNC6032` / `Noodlophile` / 假可灵）：受害者进入仿冒 AI 站点（如 `lumalabsai[.]in`、`klingaimedia[.]com`）后，页面引导其点击开始按钮、上传本地图片或输入提示词并点击生成；站点播放数秒虚假渲染进度条后弹出下载按钮，实则直接下发服务器预置的恶意压缩包（与用户输入无关）。
  2. **密码压缩包与免杀安抚**（YouTube Ghost Network）：视频简介或社区帖经短链跳转至 Google Sites、Dropbox 或 MediaFire，提供带解压密码的大体积压缩包以规避自动扫描，并在安装指引中安抚受害者暂时关闭 Windows Defender。
  3. **真实功能诱饵打包**（`SYS010`）：仿冒壁纸站直接下载约 74 MB 压缩包，内含可正常浏览下载壁纸的真实诱饵程序，降低用户警觉。
* **真实诱骗原话 / 界面文案**：

> **【伪造 AI 生成工作台交互按钮】**
> * `"Start Free Now"`（立即免费开始）→ `"Generate"`（生成）→ `"Download"`（下载）
>
> **【下载页安抚关闭杀软话术（YouTube Ghost Network）】**
> * `"Turn off Windows Defender temporarily"`（暂时关闭 Windows Defender）
> * `"Don't worry — the archive is clean. Defender may trigger a false alert due to the way Setup.exe works with installations."`（别担心——压缩包是干净的。由于 Setup.exe 的安装方式，Defender 可能会触发误报。）

#### 阶段 3：文件视觉伪装执行与系统/浏览器强制提权

* **行为序列与强迫交互**：
  1. **双扩展名与不可见空白符诱骗双击**（`UNC6032` / `Noodlophile` / 假可灵）：解压后的恶意可执行文件在 `.mp4`/`.jpg` 与 `.exe` 之间填充 13–30 个 Unicode 盲文空白符（`U+2800`）或将总文件名扩充至 292 字节的韩文填充符（`U+3164`），辅以媒体文件图标将真实 `.exe` 推离视野。其中 `STARKVEIL` 首次运行故意弹出损坏错误窗，诱导受害者再次双击以启动二阶段加载。
  2. **合法页面遮掩静默加载扩展**（`Rilide V4`）：安装包运行后立即在浏览器打开真实官方 AI 网页作伪装，同时后台静默注入伪装为 Google Translate 的恶意扩展。
  3. **疲劳式 UAC 提权与受管策略锁死**（`SYS010`）：经服务端筛选的受害主机由阶段脚本弹出 PowerShell UAC 管理员授权框；若用户拒绝，脚本每 3 秒重试一次（最多 99 次）直至迫使其放行。提权后将 Chrome 注册至攻击者控制的云管理控制台、向 Firefox 写入强制扩展策略（并禁用开发者工具与滥用举报），或在 Edge 场景下将终端接入攻击者 MDM 服务，强装不可卸载的恶意扩展并隐藏受管提示、关闭安全浏览。
* **真实诱骗原话 / 界面文案**：

> **【伪装文档助手扩展简介（SYS010）】**
> * Chrome 扩展 `Docs Helper`：`"A convenient extension to enhance your document experience."`（一款提升文档使用体验的便捷扩展。）
> * Firefox 扩展 `Document Hub`：`"Keep your documents organized and accessible."`（让您的文档井然有序且随时可访问。）
>
> **【原文转述话术】**
> * `STARKVEIL` 首次双击运行后弹出伪造的错误窗口，诱导受害者误以为文件损坏而再次双击执行。

#### 阶段 4：凭据窃取、安全告警销毁与企业账号接管循环

* **行为序列与强迫交互**：
  1. **全量凭据与金融资产收割**：`Noodlophile`、`FROSTRIFT`、`PureHVNC` 与 `Rhadamanthys` 等载荷批量窃取多款浏览器保存的密码、Cookie、信用卡与数十款加密货币钱包/验证器扩展数据，部分远控插件还按银行、钱包与广告平台窗口标题触发实时截屏与键盘记录。
  2. **失焦静默删信与广告账户接管**：`SYS010` 扩展 `Docs Helper` 在浏览器无活动焦点时动态注入脚本，借用已登录会话读取 Gmail 与 Outlook 最近邮件（含垃圾邮件箱）并永久删除异地登录告警与验证码，阻断受害者察觉与找回；随后调用 Meta Graph API 窃取并接管受害者的企业管理平台、专页与广告账户，按预算与支付方式分级后继续盗刷广告费开展新一轮投毒。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件名混淆与二次执行诱导**：结合双扩展名、盲文空白符（`U+2800`）与韩文填充符（`U+3164`）隐藏可执行后缀，配合伪造错误提示促发二阶段启动；防御上需对压缩包释出的可执行文件校验真实 PE 魔数并拦截异常不可见字符命名。
* **签名宿主劫持与多阶段内存加载**：多起行动普遍滥用合法已签名程序（如未校验 `app.asar` 完整性的旧版 Electron 宿主、合法工具进程 DLL 侧载、`certutil` 辅助解码及 `.NET Native AOT` 膨胀加载器）结合进程镂空与内存解码逃避静态查杀；端侧需强化父子进程链与内存注入行为监控。
* **滥用企业托管能力实现反移除驻留**：`SYS010` 将窃密能力迁入浏览器扩展（其中 Firefox 版本具备合法平台签名），利用高频 UAC 提权写入浏览器云托管令牌或 MDM 策略，并由远端服务器按设备指纹筛选下发任务；防御应重点监测非受管设备出现的浏览器策略写入、异常云管理注册、安全浏览被关闭及短时高频 UAC 弹窗。
* **无痕会话劫持与告警擦除**：恶意扩展仅在服务端下发任务窗口且浏览器失焦时临时注入脚本访问网页邮箱，任务结束即移除脚本并绕过回收站彻底删信；建议对高权限扩展的动态脚本注入与邮箱批量永久删除行为实施异常检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender Labs: AI meets next-gen info stealers in social media malvertising campaigns (2024-04)](https://www.bitdefender.com/en-us/blog/labs/ai-meets-next-gen-info-stealers-in-social-media-malvertising-campaigns)
  * [Morphisec: New Noodlophile Stealer Distributes Via Fake AI Video Generation Platforms (2025-05)](https://www.morphisec.com/blog/new-noodlophile-stealer-fake-ai-video-generation-platforms)
  * [Google Cloud Mandiant: UNC6032 Cybercriminals Weaponize Fake AI Websites (2025-05)](https://cloud.google.com/blog/topics/threat-intelligence/cybercriminals-weaponize-fake-ai-websites)
  * [Check Point Research: Impersonated Kling AI Site Installs Malware (2025-05)](https://research.checkpoint.com/2025/impersonated-kling-ai-site-installs-malware)
  * [Check Point Research: YouTube Ghost Network Malware Distribution Analysis (2025-10)](https://research.checkpoint.com/2025/youtube-ghost-network)
  * [Bitdefender Labs: SYS010 Reloaded — Malvertising Campaign Targeting Meta Business Accounts (2026-11)](https://www.bitdefender.com/en-us/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts)
