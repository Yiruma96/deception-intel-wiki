# [事件] FileFix 滥用Windows文件资源管理器地址栏绕过Win+R监控攻击

* **攻击类型**：ClickFix 命令诱导（FileFix 变种：借 HTML 文件上传控件拉起资源管理器地址栏执行命令）
* **活跃时间与地区**：2025 年 6 月公开并迅速演进为在野利用（Huntress 于 2025 年 9 月 29 日披露；2024 年 8 月至 2025 年 8 月的半年内 ClickFix 相关事件激增 631%）· 全球 Windows 用户（及跨平台演进变种）
* **涉事软件与样本**：伪装域名 `physiciansallianceofconnecticut.com`（早期在野 FileFix 诱骗站点）、统计回传端点 `swedrent.com/stat.php`（记录客户端 IP `68.56.92[.]113`）、Cloudflare Tunnel 载荷域 `blake-wright-andorra-learners.trycloudflare.com`（托管伪装为 `.jpg` 的 PowerShell 载荷 `/rhugei.jpg`）；关联 ClickFix 对照组域 `capchabot.cc` 与 `213.209.150[.]188:8112/a.exe`、TerminalFix 载荷主机 `93.185.166[.]113`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与人机验证伪装展示

* **行为序列与强迫交互**：
  1. 攻击者通过恶意广告（Malvertising）、被入侵网站或 SEO 投毒将用户引流至恶意页面（如在野 FileFix 样本中的 `physiciansallianceofconnecticut.com`），页面整体仿冒常见的 Cloudflare 反机器人安全检查或人工验证插页（Interstitial）。
  2. 页面弹出橙白配色的步骤提示弹窗，以“反机器人验证”为由要求访客先阅读操作说明并点击界面中的验证启动按钮。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Cloudflare 安全检查与 FileFix 启动提示弹窗】**
> * `"physiciansallianceofconnecticut.com"`
> * `"Complete these Verification Steps"` （完成以下验证步骤）
> * `"Please read the instructions carefully before starting the anti-bot verification."` （请在开始反机器人验证前仔细阅读说明。）
> * `"1. Click Start Verification button."` / `"START VERIFICATION"` （1. 点击“开始验证”按钮。/ 开始验证）
>
> **【对照组：传统 ClickFix 仿冒 Cloudflare 提示页（capchabot.cc）】**
> * `"Verify you are human by completing the action below."` （请完成以下操作以验证您是人类。）
> * `"capchabot.cc needs to review the security of your connection before proceeding."` （capchabot.cc 需要在继续前审查您的连接安全性。）

![阶段 1 实景（报告原图）：Huntress 报告展示的传统 ClickFix 仿冒 Cloudflare 验证页对比图](../assets/report_screenshots/p4_cf/www-huntress-com-b9dc8b842c_1dcdf307.png)

#### 阶段 2：HTML 上传按钮唤起资源管理器与静默写入剪贴板

* **行为序列与强迫交互**：
  1. 不同于传统 ClickFix 指示用户按 `Win+R` 打开“运行”对话框，FileFix 页面将标准 HTML 文件上传控件（`<input type="file">`，常见默认按钮文案为 `Choose File` 或 `Browse...`）伪装或绑定至验证按钮 `START VERIFICATION`。
  2. 当受害者点击按钮时，浏览器立即拉起操作系统原生的文件浏览窗口（Windows 端为文件资源管理器 `File Explorer`，macOS 端对应 `Finder`），同时页面 JavaScript 通过隐藏输入框静默将 PowerShell 下载执行指令写入系统剪贴板，并向外部统计接口发送访问状态。
* **真实诱骗原话 / 界面文案**：

> **【HTML 原生文件选择控件与伪装验证注释】**
> * `"Choose File"` / `"Browse..."` （选择文件 / 浏览…）
> * `"# Capcha Verify"` （# 验证码验证——附加于剪贴板 PowerShell 命令末尾用于掩饰命令行外观）

![阶段 2 实景（报告原图）：早期在野 FileFix 诱骗弹窗完整界面与键盘操作指引](../assets/report_screenshots/p4_cf/www-huntress-com-b9dc8b842c_c179d282.png)

#### 阶段 3：诱导在资源管理器地址栏粘贴执行以绕过 Win+R 监控

* **行为序列与强迫交互**：
  1. 页面弹窗继续引导受害者在已弹出的本地文件资源管理器窗口中按下 `Ctrl + L` 将光标定位至地址栏，按 `Ctrl + V` 粘贴剪贴板中的恶意指令，最后按 `Enter` 键提交并关闭验证窗口。
  2. 用户在资源管理器地址栏按下回车后，Windows 直接由当前浏览器进程（如 `chrome.exe`）派生 PowerShell 子进程执行命令，全过程不触及 `Win+R` 对话框（即不写入 `RunMRU` 注册表项，也不触发常规下载文件的互联网区域标记 MotW），仅在 `TypedPaths` 留下输入痕迹。
* **真实诱骗原话 / 界面文案**：

> **【FileFix 资源管理器地址栏快捷键诱导指令】**
> * `"2. In the verification window, press Ctrl + L."` （2. 在验证窗口中，按 Ctrl + L。）
> * `"3. Press Ctrl + V after."` （3. 随后按 Ctrl + V。）
> * `"4. Press Enter on your keyboard."` （4. 按键盘上的 Enter 键。）
> * `"5. Close verification window."` （5. 关闭验证窗口。）
>
> **【延伸变种话术示例（Huntress 披露的后续二阶段社会工程话术方向）】**
> * `"Download failed due to a virus!"` （由于病毒原因下载失败！）
> * `"Your session expired. Please sign in again to complete your download"` （您的会话已过期。请重新登录以完成下载）

#### 阶段 4：远程载荷拉取与无文件内存执行

* **行为序列与强迫交互**：
  1. 被派生的 `powershell.exe` 进程向攻击者控制的 Cloudflare Tunnel 域名 `blake-wright-andorra-learners.trycloudflare.com` 发起远程请求，拉取伪装成图片后缀的二阶段脚本 `/rhugei.jpg`。
  2. 脚本内容直接在内存中解释执行，完成第二阶段恶意载荷投递；Huntress 指出同家族演化链路（如 DownloadFix、TerminalFix 及后续变种）亦可根据目标系统分流至其他脚本下载或转入虚假技术支持/凭据钓鱼页面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页触发与剪贴板劫持架构**：FileFix 页面核心包含两处解耦逻辑：一是标准 `<input type="file">` 控件用于无权限弹窗诱导用户打开本地资源管理器；二是剪贴板操作函数创建 `position: fixed; opacity: 0` 的隐藏输入节点并调用 `document.execCommand('copy')`，将预设于全局变量的 PowerShell 远程执行命令（通过 `irm` 请求 Cloudflare Tunnel 托管的伪装静态资源并交由 `iex` 执行）写入剪贴板，同时借助全局统计 URL（`swedrent.com/stat.php`）追踪触发事件。
* **同族演进与检测绕过对比**：
  * **ClickFix（基线形态）**：在受控页面利用 Base64 解码后写入 `navigator.clipboard.writeText()`，引导用户通过 `Win+R` 触发 `explorer.exe` 派生无头 `conhost.exe` 代理 `cmd.exe` 与 `curl.exe` 落地载荷，在 `RunMRU` 留痕。
  * **FileFix（地址栏替代形态）**：将执行入口转移至资源管理器地址栏，进程链精简为浏览器进程直接派生 PowerShell 并写入 `TypedPaths`，从而规避了专门针对 `explorer.exe` 派生链及 `RunMRU` 的早期防御规则。
  * **TerminalFix 与 DownloadFix（关联变种）**：TerminalFix 通过检测 `navigator.platform` 与 `userAgent` 区分 Windows 与 macOS 访客并诱导直接打开系统终端粘贴执行；DownloadFix 则在隐藏 `<iframe>` 中模拟 `.pdf.crdownload` 下载中断假象，延时触发 Blob 下载并诱导手动运行修复脚本（落地后带有 `Zone.Identifier` Zone 3 标记）。
* **核心防御视角**：Huntress 提出基于攻击链瓶颈（Chokepoints）的纵深检测思路，聚焦浏览器或 `explorer.exe` 异常派生脚本解释器及随后发起外联拉取远程载荷的共同行为特征，而非依赖易变的剪贴板话术或单一注册表路径。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix Attack: Variants, Detection & How It Works (FileFix analysis) - Huntress](https://www.huntress.com/blog/dont-sweat-clickfix-techniques)
