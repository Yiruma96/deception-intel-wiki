# [事件] macOS钓鱼木马操控Finder与AppleScript为系统原生终端及脚本编辑器伪造全盘访问与录屏等六类TCC授权案

* **攻击类型**：高危权限诱导 · AppleScript 钓鱼诱饵与 TCC 权限借壳继承滥用（假系统密码弹窗窃密 + 企图为苹果原生工具伪造六类 TCC 授权 + 模块化 Node.js 持久化加载器）
* **活跃时间与地区**：2026 年 2 月 5 日由 Darktrace 威胁研究团队披露 · 全球企业与个人 macOS 终端（含面向日本投资人等定向文档诱饵）
* **涉事软件与样本**：
  * **双扩展名 AppleScript 诱饵样本（MD5）**：`Confirmation_Token_Vesting.docx.scpt`（`d3539d71a12fe640f3af8d6fb4c680fd`）、`EDD_Questionnaire_Individual_Blank_Form.docx.scpt`（`94b7392133935d2034b8169b9ce50764`）、`Investor Profile (Japan-based) - Shiro Arai.pdf.scpt`（`319d905b83bf9856b84340493c828a0c`）
  * **涉案 C2 与基础设施**：`88.119.171[.]59`、`sevrrhst[.]com`、`stomcs[.]com`、`techcross-es[.]com`
  * **借壳利用的苹果原生签名工具**：`Finder`、`Terminal`、`Script Editor`、`osascript`、`bash`
  * **本地驻留路径与组件**：临时脚本 `~/.ex.scpt`、隐藏目录 `~/.nodes`、持久化目录 `~/Library/com.apple.commonjs`（含 `package.json`、`default.js`、`addon.js`、`node_addon`）及用户级 `LaunchAgents` 配置；目标涵盖完全磁盘访问（Full Disk Access）、屏幕录制（Screen Recording）、辅助功能（Accessibility）、摄像头（Camera）、Apple Events 与输入监控（Input Monitoring）六类 TCC 隐私权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双扩展名文档钓鱼与 AppleScript 手动触发诱导

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼邮件投递伪装为 Word 或 PDF 商业/投资文档的双扩展名 AppleScript 文件（如 `Confirmation_Token_Vesting.docx.scpt`、`EDD_Questionnaire_Individual_Blank_Form.docx.scpt`、`Investor Profile (Japan-based) - Shiro Arai.pdf.scpt`），绕过对传统漏洞利用的依赖。
  2. 由于 macOS 不会自动静默执行 `.scpt` 脚本，攻击者在文件顶部展示诱导提示引导用户主动点击运行，同时在正文中插入大量空行将恶意逻辑隐藏至文件底部以规避肉眼察觉。
  3. 用户触发执行后，首阶段脚本静默向 `sevrrhst[.]com` 回传受害主机的 macOS 版本、CPU 架构与系统语言，随后拉取二阶段脚本写入隐藏文件 `~/.ex.scpt`，执行完毕后立即删除以清除痕迹。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Darktrace 报告指出，受害者打开 `.scpt` 文件后，脚本头部会以存在 `"compatibility issues"`（「兼容性问题」）为由弹出提示，诱导用户手动执行该脚本。

#### 阶段 2：调用原生 `AppKit` 绘制假系统密码框窃取登录凭据

* **行为序列与强迫交互**：
  1. 二阶段 AppleScript 加载 macOS 原生 `AppKit` 框架，在屏幕上渲染高度仿真的系统身份认证弹窗，要求用户输入系统用户名与登录密码，并同步展示伪造进度条增强可信度。
  2. 脚本在后台通过本机目录服务对用户输入的凭据执行有效性校验；若密码错误，对话框会模拟 macOS 原生密码框执行窗口抖动动画提示重试，直至捕获正确口令后以 Base64 编码回传至远端服务器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Darktrace 报告指出，二阶段脚本通过 `AppKit` 弹窗冒充系统验证框索取系统用户名与密码，并在口令校验失败时以窗口抖动方式逼迫用户重新输入正确密码。

#### 阶段 3：借可信系统工具尝试篡改 TCC 并伪造六类隐私授权

* **行为序列与强迫交互**：
  1. 为避免陌生恶意程序名直接触发 TCC 权限弹窗引起警觉，载荷并未向自身申请任何隐私权限，而是转而针对 `Finder`、`Terminal`、`Script Editor`、`osascript` 与 `bash` 等苹果官方签名程序收集代码签名信任要求。
  2. 脚本随后企图借助受信组件 `Finder` 临时重命名系统 TCC 目录（改为 `com.appled.tcc`）并终止 `tccd` 守护进程以释放数据库锁定，向 TCC 数据库写入伪造记录后再将目录还原，借此为上述苹果原生解释器批量预置完全磁盘访问、屏幕录制、辅助功能、摄像头、Apple Events 与输入监控六类持久化权限。
  3. Darktrace 同时明确指出，新版 macOS 已将核心授权与完整性校验强化至 `tccd` 守护进程内部，且受 MDM 策略覆盖，该篡改手法在最新系统与 MDM 纳管终端上大概率失效，但在未及时更新且未纳管的旧版 macOS 上仍存在借壳继承特权的实测风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐藏目录部署 Node.js 模块化加载器与持久化远控

* **行为序列与强迫交互**：
  1. 载荷从 `sevrrhst[.]com` 拉取并解码多阶段脚本，在用户主目录下创建隐藏目录 `~/.nodes`，按本机 CPU 架构下载打包的 Node.js 运行时与画像脚本 `index.js`，收集系统平台、版本、CPU、内存、磁盘、网卡及运行进程清单以 JSON 格式注册至远端服务器。
  2. 随后脚本根据远端下发的持久化逻辑在 `~/Library/com.apple.commonjs` 部署 `package.json`、`default.js` 与 Node 依赖，并写入用户级 `LaunchAgents` 配置实现开机自启；`default.js` 作为常驻轮询引擎定期回传日志并动态拉取 `addon.js` 与最终二进制 `node_addon` 静默运行。
  3. 一旦前序 TCC 伪造在目标环境成功，由受信任系统解释器链条拉起的后续载荷即可在不弹出任何隐私确认框的情况下直接调用截屏、摄像头与敏感文件读取能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高层攻击战术归类**：该行动的核心行为集中于三大高层安全范畴——**初始访问（钓鱼诱饵与社工触发）**、**防御规避与信任控制滥用（借壳苹果原生二进制继承 TCC 权限及多级 Base64 编码隐藏）**、以及**持久化与后续载荷控制（用户级 `LaunchAgents` 托管模块化 Node.js 运行时）**。
* **关键架构对抗机制**：
  * **视觉隐蔽与交互仿真**：首阶段 `.scpt` 通过大量空行把真实网络请求推离默认可视区域；二阶段直接调用原生 `AppKit` 控件并叠加本地目录服务口令真伪校验与错误抖动反馈，大幅提高假密码弹窗的欺骗成功率。
  * **TCC 信任对象提取与借壳思路**：样本通过内部函数 `getCSReq()` 获取系统签名二进制的指定代码要求并编译为信任标识，尝试借 `Finder` 改名目录并重置 `tccd` 注入六类 TCC 授权，意图规避直接向未知应用弹窗申请权限的审查。
  * **模块化远控驻留与防御边界**：攻击者将 Node.js 运行时与分阶段脚本拆分落地于 `~/.nodes` 与 `~/Library/com.apple.commonjs`，借助 `LaunchAgents` 维持动态更新；防御侧应保持 macOS 版本更新与 MDM 策略管控以发挥 `tccd` 完整性校验屏障，并重点监测 `Terminal`、`osascript`、`Script Editor` 与 `bash` 从隐藏点目录拉起未签名载荷的异常进程血缘。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AppleScript Abuse: Unpacking a macOS Phishing Campaign Inheriting TCC via Trusted Apple Binaries - Darktrace](https://www.darktrace.com/es/blog/applescript-abuse-unpacking-a-macos-phishing-campaign)
