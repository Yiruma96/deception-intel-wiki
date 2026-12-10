# [事件] Darktrace披露macOS AppleScript滥用钓鱼行动（2026-02）：社工诱导TCC绕过失败、LaunchAgents持久化与隐藏Node.js模块化加载链

* **攻击类型**：高危权限诱导（伪装文档 AppleScript 社工交互绕过 Gatekeeper、AppKit 假系统密码框窃密、TCC 隐私授权数据库篡改尝试与隐藏 Node.js 持久化远控）
* **活跃时间与地区**：2026 年 2 月 5 日由 Darktrace 披露 · 面向全球 macOS 用户（披露样本包含针对日本投资人语境的 `Investor Profile (Japan-based) - Shiro Arai.pdf.scpt`）
* **涉事软件与样本**：
  * **钓鱼诱饵 `.scpt` 样本（文件名及 MD5 哈希）**：
    * `Confirmation_Token_Vesting.docx.scpt`（MD5：`d3539d71a12fe640f3af8d6fb4c680fd`）
    * `EDD_Questionnaire_Individual_Blank_Form.docx.scpt`（MD5：`94b7392133935d2034b8169b9ce50764`）
    * `Investor Profile (Japan-based) - Shiro Arai.pdf.scpt`（MD5：`319d905b83bf9856b84340493c828a0c`）
  * **滥用 macOS 系统组件与运行时**：`AppleScript`（`Script Editor` / `osascript`）、`AppKit` 框架、`Finder`、`Terminal`、`bash`、`dscl`、`codesign`、`csreq`、`killall`（针对 `tccd` 守护进程）、`TCC` 隐私数据库（`com.apple.TCC` / `tcc.db`）、`LaunchAgents`（`~/Library/LaunchAgents`）、打包 `Node.js` 二进制文件
  * **C2 与载荷分发基础设施**：IP `88.119.171[.]59`；主控域名 `sevrrhst[.]com`（`https://sevrrhst[.]com/css/controller.php?req=contact&ac=<user>&qd=<pass>`、`/controller.php?req=instd`、`/controller.php?req=tell`、`/controller.php?req=skip`、`https://sevrrhst[.]com/inc/register.php?req=init`、`https://sevrrhst[.]com/inc/register.php?req=next`）、`https://stomcs[.]com/inc/register.php?req=next`、`https://techcross-es[.]com`
  * **本地隐藏落盘路径与组件**：`~/.ex.scpt`（临时二阶段 AppleScript，执行后即删除）、`~/.nodes`（含 Node 归档、Node.js 二进制与 `index.js`）、`~/Library/com.apple.commonjs`（含 `package.json`、`default.js`、`addon.js` 与最终静默后台二进制 `node_addon`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装商业文档的钓鱼邮件投递与双扩展名 `.scpt` 下载

* **行为序列与强迫交互**：
  1. **针对性商务/法务/投资文档伪装**：攻击者发送钓鱼邮件，引导 macOS 受害者下载以 `.docx` 或 `.pdf` 为视觉掩护的 AppleScript 脚本文件（如代币归属确认书 `Confirmation_Token_Vesting.docx.scpt`、个人尽职调查问卷 `EDD_Questionnaire_Individual_Blank_Form.docx.scpt` 以及日本投资人档案 `Investor Profile (Japan-based) - Shiro Arai.pdf.scpt`）。
  2. **规避 Gatekeeper 与 SIP 静态拦截**：由于现代 macOS 的系统完整性保护（SIP）与 Gatekeeper 对未签名可执行 Mach-O 二进制拦截严格，攻击者放弃漏洞利用，改以纯脚本 `.scpt` 借助社会工程学诱导受害者主动交互运行。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼附件伪装文档文件名（实测样本）】**
> * `Confirmation_Token_Vesting.docx.scpt`
> * `EDD_Questionnaire_Individual_Blank_Form.docx.scpt`
> * `Investor Profile (Japan-based) - Shiro Arai.pdf.scpt`

#### 阶段 2：借口“兼容性问题”诱骗手动运行脚本与空行掩藏 `curl` 自举

* **行为序列与强迫交互**：
  1. **界面诱导手动点击运行**：受害者打开 `.scpt` 文件时，由于 AppleScript 无法脱离用户交互自动运行，界面弹出提示告知因“兼容性问题（compatibility issues）”需手动运行脚本以正常查看文档内容。
  2. **大量空行视觉隐藏恶意代码**：脚本顶部放置诱骗性头部说明与大段空白行，将真正的恶意代码深埋于文件末尾（假定普通用户不会向下滚动到脚本底部）。
  3. **静默探测环境并拉取 `~/.ex.scpt`**：用户触发运行后，末尾代码向 `sevrrhst[.]com` 发送静默 `curl` 请求，上报受害机的 macOS 版本、CPU 类型与系统语言，随后将返回的二阶段 AppleScript 写入隐藏文件 `~/.ex.scpt` 并立即执行，执行完毕后随即将 `~/.ex.scpt` 删除以毁迹。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 受害者打开伪装成 `.docx` 的 AppleScript 文件后，界面头部展示提示信息，以存在“兼容性问题”（`"compatibility issues"`）为由指示用户点击运行该脚本。

#### 阶段 3：`AppKit` 假密码框校验窃密与针对 `TCC` 隐私授权的篡改企图

* **行为序列与强迫交互**：
  1. **调用 `AppKit` 弹出伪造系统登录认证框**：二阶段脚本 `~/.ex.scpt` 加载 macOS `AppKit` 框架绘制仿真系统对话框，诱导受害者输入当前系统的用户名与密码，并在后台显示虚假进度条以模拟系统处理过程。
  2. **本地 `dscl` 真伪核验与窗口震动逼迫重输**：脚本通过 `dscl /Search -authonly <username> <password>` 实时校验输入的凭据；若校验失败，对话框会模仿原生系统密码框产生震动（shake）动画提示密码错误并要求重新输入，直至获取到真实系统密码后，将其以 Base64 编码外传至 `https://sevrrhst[.]com/css/controller.php?req=contact&ac=<user>&qd=<pass>`。
  3. **尝试借 `Finder` 重命名与代码签名克隆劫持 `TCC` 权限**：脚本内建 `getCSReq()` 函数，遍历 **Finder**、**Terminal**、**Script Editor**、**osascript** 与 **bash** 等苹果原生受信任二进制文件，通过 `codesign -d --requirements` 与 `csreq` 提取其指定代码签名要求并转换为十六进制；随后尝试调用受信任系统组件 `Finder` 将 `TCC` 目录重命名为 `com.appled.tcc`，并用 `killall` 强杀 `tccd` 守护进程以释放数据库锁，向 `tcc.db` 注入伪造的授权记录（目标涵盖**完全磁盘访问权限 Full Disk Access、屏幕录制 Screen Recording、辅助功能 Accessibility、摄像头 Camera、Apple Events 与输入监控 Input Monitoring**），再将目录改回 `com.apple.TCC`，企图让后续通过这些苹果原生二进制执行的恶意动作直接继承高危隐私权限。
  4. **现代 macOS 安全机制阻断结果**：Darktrace 指出，由于新版 macOS 已将权限校验深度收拢至 `tccd` 守护进程并加强了 `tcc.db` 重载完整性验证，且 MDM 纳管设备的配置描述文件会直接覆盖本地 TCC，该篡改路径仅可能在旧版本系统上得逞，在现代及 MDM 环境中已大概率失败。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 加载 `AppKit` 弹出的伪造系统对话框向用户索要系统用户名与密码，并伴随虚假进度条展示；一旦本地 `dscl` 校验失败，窗口随即震动以模仿原生密码错误反馈，迫使用户输入真实登录密码。

#### 阶段 4：`~/.nodes` 模块化 Node.js 部署、`LaunchAgents` 持久化与无文件载荷循环

* **行为序列与强迫交互**：
  1. **分架构拉取隐藏 `~/.nodes` 运行时与侦察脚本**：恶意脚本向 C2 请求并执行一段 Base64 编码脚本，在用户主目录创建隐藏目录 `~/.nodes`，并依次请求 `sevrrhst[.]com` 的三个端点（`/controller.php?req=instd`、`/controller.php?req=tell`、`/controller.php?req=skip`）拉取 Node 归档、捆绑的 `Node.js` 二进制文件及加载脚本 `index.js`。
  2. **跨平台主机画像与 C2 注册**：`index.js` 识别操作系统平台（支持 macOS、Linux 或 Windows），采集 OS 版本、CPU 详情、内存使用情况、磁盘布局、网络接口及运行中进程列表，组装为 JSON 对象发送至 `https://sevrrhst[.]com/inc/register.php?req=init` 完成受害主机注册，并接收 Base64 编码的后续指令。
  3. **`com.apple.commonjs` 伪装目录与 `LaunchAgents` 持久化**：解码后的持久化 JS 在 `~/Library` 下新建伪装为苹果组件的 `com.apple.commonjs` 目录，复制 Node 依赖并从 C2 拉取 `package.json` 与 `default.js` 放入其中；同时向 `~/Library/LaunchAgents` 写入 `.plist` 启动项，确保每次用户登录自动调用 `node` 运行 `default.js` 并定向输出日志。
  4. **动态命令循环与最终静默后门 `node_addon`**：Base64 编码的 `default.js` 作为持久化命令循环，定期回传日志并轮询新载荷，进而下载 `addon.js`；`addon.js` 从 `https://sevrrhst[.]com/inc/register.php?req=next`（或 `stomcs[.]com`）拉取经 Base64 编码的最终二进制载荷，解码写入磁盘为 `node_addon` 并在后台静默执行（在 Darktrace 分析期间 C2 因未满足特定条件暂未下发该二进制；若前期 TCC 篡改在旧系统上成功，该最终载荷即可在不触发系统授权弹窗的前提下直接访问屏幕捕获与摄像头等受保护资源）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段话术（全程为 `~/.nodes`、`LaunchAgents` 与 `Node.js` 后台静默驻留执行）。

---

### 真实样本静态逆向与代码对抗特征

* **AppleScript 本地密码真伪核验与外泄接口（Darktrace 披露）**：
  ```bash
  dscl /Search -authonly <username> <password>
  ```
  验证通过后将用户名与密码进行 Base64 编码，通过 HTTP GET 回传至：
  ```text
  https://sevrrhst[.]com/css/controller.php?req=contact&ac=<user>&qd=<pass>
  ```
* **TCC 签名要求克隆与数据库目录重命名对抗逻辑（`getCSReq()` 函数）**：
  * 枚举目标受信任应用：**Finder**、**Terminal**、**Script Editor**、**osascript**、**bash**。
  * 调用 `codesign -d --requirements` 提取指定代码签名要求，经 `csreq` 编译为二进制信任对象并转为十六进制准备注入 `tcc.db`。
  * 借 `Finder` 将 `TCC` 目录重命名为 `com.appled.tcc` -> 执行 `killall tccd` 强制释放数据库锁 -> 写入伪造的 `service`、受信任二进制路径、`auth_value` 与 `csreq` -> 恢复目录名为 `com.apple.TCC`。
* **模块化 Node.js 隐藏加载链与持久化路径结构**：
  * 运行时与侦察目录：`~/.nodes`（含 Node 归档、捆绑 `Node.js` 可执行文件及 `index.js`）。
  * 伪装持久化目录：`~/Library/com.apple.commonjs/`（含 `package.json`、`default.js`、`addon.js`、`node_addon`）。
  * LaunchAgents 驻留：`~/Library/LaunchAgents/*.plist`（加载时自动启动 `node` 执行 `default.js` 并记录输出/错误日志）。
  * C2 交互端点序列：`/controller.php?req=instd`、`/controller.php?req=tell`、`/controller.php?req=skip` -> `/inc/register.php?req=init` -> `/inc/register.php?req=next`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AppleScript Abuse: Unpacking a macOS Phishing Campaign - Darktrace](https://www.darktrace.com/blog/applescript-abuse-unpacking-a-macos-phishing-campaign)
