# [事件] Vidar 与 StealC 借 TikTok 假破解视频及被黑网站 ClickFix 诱导执行窃密

* **攻击类型**：ClickFix 命令诱导（被黑 WordPress 站点假 Cloudflare 人机验证注入 `mshta` / HTA 链 ＋ TikTok 疑似 AI 生成“免费软件激活”短视频诱导手动执行 PowerShell）
* **活跃时间与地区**：2025 年 9 月至 2026 年 3 月 · 全球（被黑 WordPress 站点分布于意大利、法国、美国、英国、巴西等国；TikTok 视频面向全球 Windows 用户） · 公开披露指标：Trend Micro 披露其中一条诱导执行 PowerShell 的 TikTok 短视频获得超 20,000 次点赞、100+ 条评论，TikTok 数据统计播放量接近 500,000 次
* **涉事软件与样本**：
  * **恶意家族**：`Vidar` 窃密木马、`StealC` 窃密木马
  * **涉案 TikTok 账号与诱饵主题**：`@gitallowed`、`@zane.houghton`、`@allaivo2`、`@sysglow.wow`、`@alexfixpc`、`@digitaldreams771`（均已失效）；冒充 Windows OS、Microsoft Office、CapCut、Spotify 等正版软件激活或高级功能解锁教程
  * **涉案基础设施、C2 与死信箱通道**：
    * 假 CAPTCHA 恶意 iframe 与 WordPress 注入控制域：`cdnwoopress[.]com`、`woopresscdn[.]com`、`walwood[.]be`（被黑站后门插件文件 `wp-cache-manager.php`，接口 `/api/plugin`、`/api/inject?domain=`、`/api/get_payload`）
    * TikTok 线载荷分发 URL：`hxxps://allaivo[.]me/spotify`、`hxxps://amssh[.]co/file[.]exe`、`hxxps://amssh[.]co/script[.]ps1`
    * Vidar 死信箱（Dead Drop Resolver）：`telegram[.]me/dikkh0k`、`telegram[.]me/pr55ii`、`hxxps://t[.]me/v00rd`、`steamcommunity[.]com/profiles/76561198742377525`、`steamcommunity[.]com/profiles/76561198735736086`、`hxxps://steamcommunity[.]com/profiles/76561199846773220`
    * StealC C2：`hxxp://91[.]92[.]46[.]70/1032c730725d1721[.]php`；关联 IP：`49[.]12[.]113[.]201`、`116[.]202[.]6[.]216`
  * **样本路径与哈希（SHA-256）**：
    * 落盘 MSI 示例：`%LocalAppData%\EdgeAgent\WebCore\cleankises.msi`（另含 `lboomy.msi` / `c5bf39bfea.msi` 变体，定义 CustomAction `ConfigureNetFx`）
    * Trend Micro 披露 SHA-256 哈希：`b8d9821a478f1a377095867aeb2038c464cc59ed31a4c7413ff768f2e14d3886`（`allaivo[.]me/spotify` 返回的 PowerShell 脚本）、`3bb81c977bb34fadb3bdeac7e61193dd009725783fb2cf453e15ced70fc39e9b`、`afc72f0d8f24657d0090566ebda910a3be89d4bdd68b029a99a19d146d63adc5`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（被黑 WordPress 站拦截页与 TikTok 算法病毒式引流）

* **行为序列与强迫交互**：
  1. **被黑 WordPress 站点渠道（Malwarebytes 2026-03）**：攻击者入侵位于意、法、美、英、巴等国的 WordPress 网站并植入恶意插件 `wp-cache-manager.php`。访客浏览页面触发 `template_redirect` 时，脚本按 User-Agent 筛选 **Windows 桌面端访客**，请求远端 `/api/inject` 并利用 `cdnwoopress[.]com` / `woopresscdn[.]com` 生成的 iframe 替换原网页，弹出仿冒 Cloudflare 的 `"Verifying you are human"` 人机验证界面。
  2. **TikTok 短视频纯音画诱导渠道（Trend Micro 2025-09）**：攻击者批量运营无露脸账号（`@gitallowed`、`@zane.houghton`、`@allaivo2` 等），利用 AI 工具批量生成高度同质化的配音教程视频（单条播放量逼近 50 万、获赞超 2 万），以“免费激活 Windows OS、Microsoft Office、CapCut 或解锁 Spotify 高级功能”为噱头吸引用户。由于平台内不托管任何代码或恶意链接，纯靠画面与语音传播，完全绕过平台及邮件网关的静态链接检测。
* **真实诱骗原话 / 界面文案**：

> **【假 Cloudflare 验证页文案（Malwarebytes 报告）】**
> * `"Verifying you are human"`（「正在验证您是人类」）
>
> **【原文转述话术（Trend Micro 报告）】**
> * TikTok 短视频画面与疑似 AI 合成配音声称提供“激活合法软件（Windows OS、Microsoft Office、CapCut、Spotify）或解锁高级功能”的简易步骤，仅更换不同视角与下载短链即可批量复制投流。

#### 阶段 2：端内强迫交互（诱导 `Win+R` 运行 `mshta` 或 PowerShell）

* **行为序列与强迫交互**：
  1. **被黑站点 ClickFix 路径**：假 Cloudflare 验证页从 `/api/get_payload` 拉取动态命令写入剪贴板或提示复制，引导受害者在 Windows 上通过运行框执行 `mshta` 指向被黑站点挑战路径（`https://{compromised website}/challenge/cf`）。
  2. **TikTok 短视频手动敲入路径**：视频以清晰的 3 步操作字幕和口播指导观众自行按下快捷键打开运行框、启动 PowerShell 并手打或粘贴执行远程拉取命令（如指向 `hxxps://allaivo[.]me/spotify` 的内存加载指令），将传统钓鱼页面转化成“用户自主操作的命令行教学”。
* **真实诱骗原话 / 界面文案**：

> **【TikTok 视频分步操作指引（Trend Micro 报告）】**
> * 步骤 1：`"Press Windows + R"`（「按下 Windows + R」）
> * 步骤 2：`"Type powershell and press Enter"`（「输入 powershell 并按回车」）
> * 步骤 3（去毒示意）：引导执行从 `hxxps://allaivo[.]me/spotify` 内存加载远端脚本的 PowerShell `iex (irm ...)` 命令。

#### 阶段 3：隐蔽中间加载链落地（HTA 反检测投放 MSI / PowerShell 双重持久化）

* **行为序列与强迫交互**：
  1. **HTA → MSI → Go 加载器链（被黑站点路径）**：`mshta` 拉取混淆 HTA 脚本后立即将窗口缩为 `0x0` 并移出屏幕实现零视觉感知；脚本校验 `document.location.href` 必须以 `http` 开头并通过 WMI 查询本地已安装的杀毒软件，随后在 `\AppData\Local` 下创建隐藏随机工作目录（如 `EdgeAgent\WebCore`），利用 `curl.exe` 下载体积大于 100 KB 的恶意 MSI（如 `cleankises.msi`），清除 `:Zone.Identifier` 备用数据流标记并调用 `msiexec.exe /qn` 静默安装；MSI 内部 `ConfigureNetFx` 自定义动作随即释放并执行 Go 语言编写的加载器，完成反调试校验后在内存中解密运行 **Vidar**。
  2. **PowerShell 隐藏目录与启动项驻留（TikTok 路径）**：二阶段脚本在 `%APPDATA%` 与 `%LOCALAPPDATA%` 下新建隐藏目录并将其加入 Windows Defender 排除列表，随后带重试逻辑从 `hxxps://amssh[.]co/file[.]exe` 拉取 **Vidar** 或 **StealC** 以隐藏高权限进程运行；成功后继续下载 `hxxps://amssh[.]co/script[.]ps1` 写入注册表启动项实现持久化，并删除临时目录抹除痕迹。

![阶段 3 实景（报告原图）：Malwarebytes 披露的恶意 HTA 混淆脚本逆向截图（包含随机键 XOR 解码 `oqvhdc`、MSI 文件 >102,400 字节校验及 ActiveX 回退下载逻辑）](../assets/report_screenshots/p4_cf/www-malwarebytes-com-85506c55d9_4a2c6294.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术（均为后台无窗静默执行）。

#### 阶段 4：死信箱解析 C2 与全量窃密收割

* **行为序列与强迫交互**：
  1. **Steam / Telegram 死信箱寻址**：内存运行的 **Vidar** 并不直接连接硬编码长效 C2，而是访问预设的 Steam 社区个人主页（如 `steamcommunity[.]com/profiles/76561199846773220`）或 Telegram 频道（`t[.]me/v00rd`、`telegram[.]me/dikkh0k`、`pr55ii`），从个人资料正文动态解析真实 C2 IP 并建立回连；**StealC** 变体则直接回连 PHP 接口（`91[.]92[.]46[.]70/1032c730725d1721[.]php`）。
  2. **敏感资产窃取与外传**：窃密木马静默扫描并打包回传浏览器保存的用户名与密码、会话 Cookie 与认证令牌、自动填充及保存的支付卡信息、加密货币钱包数据以及含敏感凭据的本地文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **被黑 WordPress 服务端注入架构**：`wp-cache-manager.php` 若不存在则向 `/api/plugin` 拉取生成，每小时向远端发送包含域名、站点 URL、WordPress 版本及状态的心跳包；仅针对 Windows 桌面端 `User-Agent` 触发 `/api/inject?domain=` 页面替换，并由 `/api/get_payload` 动态下发最新 ClickFix 指令。
* **HTA 脚本隐藏与多层回退下载**：通过 `0x0` 窗口缩放与屏幕外位移隐藏 GUI，强校验 `document.location.href` 前缀防止离线沙箱脱离 URL 孤立分析；采用随机密钥 XOR 解码（`oqvhdc(...)`）还原命令与 COM 对象名，通过 WMI 枚举杀软，并要求下载的 MSI 体积严格大于 `102400` 字节（100 KB），同时清除 `:Zone.Identifier` 绕过系统互联网文件来源标记。
* **Go 加载器内存解密与反调试**：MSI 通过 `CustomAction ConfigureNetFx` 触发 Go 加载器，其解码的 Shellcode 在内存解密 Vidar 前连续调用 `CheckRemoteDebuggerPresent`、`IsDebuggerPresent`、`QueryPerformanceCounter` 与 `GetTickCount` 检测调试器与沙箱时间加速特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Hacked Sites Deliver Vidar Infostealer via ClickFix](https://www.malwarebytes.com/blog/threat-intel/2026/03/hacked-sites-deliver-vidar-infostealer-to-windows-users)
  * [Trend Micro: TikTok Videos Distributing Infostealers](https://www.trendmicro.com/en/research/25/e/tiktok-videos-infostealers.html)
