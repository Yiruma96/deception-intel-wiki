# [事件] Huntress综述ClickFix跨端诱骗演进（2026-11）：仿冒Cookie同意弹窗触发假Cloudflare验证与终端命令执行链

* **攻击类型**：高危权限诱导 · 多层伪装 ClickFix 诱骗与后渗透横向移动演进
* **活跃时间与地区**：2026 年 11 月发布演进综述（涵盖 2026 年 2 月、5 月、8 月初至 9 月初多起实网事件） · 全球跨企业与个人环境 · 披露多条独立变种活动，其中 5 月横向移动事件在被阻断前导致 11 台主机受陷
* **涉事软件与样本**：仿冒/被入侵载体 `Westlaw (Thomson Reuters)`、`LinkedIn`、房产站点、被入侵牙科诊所网站、假 `Cloudflare` Turnstile 人机验证框、假 RMM 工具 `DuskDesk`（仿冒 `RustDesk`）、ChatGPT Custom GPTs、`Google Chrome` / `Mozilla Firefox` / `Brave` 浏览器缓存；恶意家族与工具 `DuskDesk`（`Node.exe` SHA-256 `e921fe5307e29bf6fd00000dd594356affd3a7b044e52720c7f10decbdc305b9`、`LimeMint.js`、`launch.js`、`UmberOceanTan.dat`）、`Matanbuchus 3.0` + `AstarionRAT`、`Potemkin` + `RMMProject` + `EtherRAT`、`CertEnrollCtrl.exe` + `CertEnroll.dll`（DLL 侧加载）、`LockScreenContentServer.exe`（微软签名宿主，`de9d325af3156232c34916840210efb5706d6e6a5eba1827c8240e4f71c09fa2`）+ `dui70.dll`（`ed37c12fc4beea98722f6f308cec45e6440c3089e1a002c837bed147fbeb0c52`）+ `1.bat`（`4155a4c7e857d9b613e14cf00e148037859cf627cf4004f5a4257f2cd29de2cb`）；基础设施与 C2：`vvestalw.ghost[.]io`、`moziw[.]com/vvestalw/`、`westlaw-signon[.]com`、`apirequestaccess[.]com`（`151.240.151[.]76`）、`167.148.201[.]104:3861`、`23.227.199[.]41`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：广告投毒、误植域名与被入侵合法站引流

* **行为序列与强迫交互**：
  1. **误植域名与付费广告**：法律检索用户在 Bing 搜索 `"Westlaw"` 并点击付费广告后，经 `vvestalw.ghost[.]io` 与 `moziw[.]com` 多重跳转落入高仿 `westlaw-signon[.]com` 钓鱼页面。
  2. **SEO 投毒**：攻击者针对 `LinkedIn` 及房地产检索词投放赞助搜索广告，直接将流量导向虚假落地页。
  3. **被入侵商业站点（牙科诊所案例）**：Huntress 研究员 John Hammond 发现遭入侵的合法牙科诊所网页在首屏展示高保真 Cookie 隐私控制弹窗 `"Manage Consent"`，并在页面加载同时悄悄将 17,635 字节载荷写入访客浏览器缓存。
* **真实诱骗原话 / 界面文案**：

> **【假法律平台网页标题与 Cookie 同意弹窗文案】**
> * `"Westlaw - Legal Research Platforms | Thomson Reuters"`（Westlaw——法律研究平台 | 汤森路透）
> * `"Manage Consent"`（管理隐私同意）
> * `"Accept"`（接受）

#### 阶段 2：点击劫持弹出假 Cloudflare 人机校验与跨端引导

* **行为序列与强迫交互**：
  1. 在被入侵牙科诊所网页中，无论访客点击 `"Accept"` 还是点击页面任意位置，界面立即无缝弹出高仿 Cloudflare `"Verify that you are human"` Turnstile 验证框（SEO 投毒落地页亦直接呈现该验证框）。
  2. 勾选验证框后，页面静默将恶意命令写入系统剪贴板并展示 ClickFix 粘贴执行步骤；针对浏览器缓存投递链，网页先识别访客浏览器类型（Firefox、Chrome 或 Brave），再动态提供仅匹配对应浏览器缓存目录的检索执行指令。
* **真实诱骗原话 / 界面文案**：

> **【假 Cloudflare Turnstile 人机验证弹窗文案】**
> * `"Verify that you are human"`（验证您是人类）
>
> **【原文转述话术】**
> * 勾选人机验证复选框后，网页弹出引导弹窗指示用户打开本地终端或运行对话框粘贴剪贴板中的命令以完成“人工验证”。

#### 阶段 3：终端伪造进度反馈与多形态隐蔽投递

* **行为序列与强迫交互**：
  1. **终端伪造交互反馈**：复制执行的脚本不再悄无声息，而是在终端输出彩色假校验信息，或在下载失败时显示提示诱导用户重试；被入侵诊所站点下发的 PowerShell 更直接在本地弹出包含多项“安全检查”和变绿动画进度条的仿冒 Cloudflare 安全挑战窗口以稳住受害者。
  2. **三类演进投递机制**：（a）借 ChatGPT Custom GPT 诱导下载 MSI，或投递伪装为 RMM 工具的 Node.js RAT `DuskDesk`（落地于 AppData 并连接 `167.148.201[.]104:3861`）；（b）**图像隐写链**：借助微软签名程序 `LockScreenContentServer.exe` 侧加载恶意 `dui70.dll`，利用多阶段 PowerShell 从看似正常的 PNG 图片像素中抽取并重构完整可执行二进制；（c）**浏览器缓存链**：本地命令从对应浏览器缓存遍历提取预置的 17,635 字节文件，拷贝至临时目录执行以拉起多阶段载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意 PowerShell 在用户终端或弹窗中渲染仿冒 Cloudflare 安全挑战的多步骤检查项与实时进度反馈，若末端的载荷存在性检查失败则输出错误提示，诱使受害者重新执行下载流程。

#### 阶段 4：权限持久化、域内侦察与域控横向移动

* **行为序列与强迫交互**：
  1. 多起案例显示 ClickFix 已从单纯窃密升级为内网入侵突破口：2 月事件加载 `Matanbuchus 3.0` 与 `AstarionRAT` 后借 `PsExec` 跳往 Windows Server 与 2 台域控制器；5 月事件通过 `Potemkin`、`RMMProject` 与 `EtherRAT` 经 `SMBExec` 感染 11 台主机。
  2. 9 月初事件（源自假 Westlaw 站）不依赖专用木马，直接提取 `cf_verify.zip` 并利用 `CertEnrollCtrl.exe` 侧加载 `CertEnroll.dll` 建立持久启动项与计划任务，随后调用系统原生工具（`nltest.exe`、`net.exe`、`whoami.exe`、`findstr.exe`）完成 AD 域信任与域管理员枚举，搭建指向 `23.227.199[.]41` 的反向 SSH 隧道，并经 `WinRM` 横向登陆主域控制器创建新管理员账户及第二条反向 SSH 隧道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层交互伪装链演进**：前端结合合法网站被篡改的隐私同意弹窗与高仿 Turnstile 验证框大幅降低戒心，后端则通过伪造彩色终端提示与图形化进度窗口掩盖后台真实载荷拉取过程。
* **浏览器缓存预埋与 PNG 像素隐写**：浏览器缓存链在首次加载网页即完成荷载落盘，避开命令行直接外网下载可疑文件的传统告警；图像隐写链则进一步将单纯隐藏 shellcode 演进为从 PNG 像素数据重构完整恶意可执行体并配合微软原生签名组件侧加载执行。
* **轻量级原生内网横向架构**：后期控制从重型 RAT 逐步转向依赖标准系统管理协议（WinRM、计划任务、内置 AD 枚举工具及反向 SSH 隧道），显著压缩内网驻留特征。
* **防御与检测要点**：持续开展防 ClickFix 培训（明确任何正规人机验证均不要求向运行框或终端粘贴命令）；对用户可写目录实施应用白名单管控、限制脚本执行并控制运行框访问权限；重点监控浏览器进程派生命令行/PowerShell、编码参数、异常自启项及非预期 SSH 出站连接等连贯行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Beyond the clipboard: The evolving tradecraft of ClickFix - Huntress](https://www.huntress.com/blog/the-evolving-tradecraft-of-clickfix)
