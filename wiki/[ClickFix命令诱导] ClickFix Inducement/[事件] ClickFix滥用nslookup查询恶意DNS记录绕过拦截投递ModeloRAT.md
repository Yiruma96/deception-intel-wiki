# [事件] ClickFix滥用nslookup查询恶意DNS记录绕过拦截投递ModeloRAT

* **攻击类型**：ClickFix 命令诱导（伪造人机验证 / 假故障排查指引 + `nslookup` DNS 隧道载荷投递）
* **活跃时间与地区**：2026 年 2 月（Malwarebytes 披露，援引微软示例） · 全球 Windows 与 macOS 终端（以欧美 Windows 企业与个人终端为主） · 报告未披露具体感染数量与涉案金额
* **涉事软件与样本**：滥用系统内置网络诊断工具 `nslookup` 配合 `cmd` 及 `^` 字符混淆；恶意外联测试示例 IP `84.21.189.20`；后续载荷包含外部 ZIP 压缩包、Python 侦察脚本、Visual Basic 脚本（VBS）及基于 Python 的远控木马 **ModeloRAT**

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装诱饵页引流

* **行为序列与强迫交互**：
  1. 受害者访问呈现异常诱饵的网页，攻击者沿用经典 ClickFix 社工场景，包括假人机验证（fake CAPTCHA）、虚构的系统故障修复或更新提示、制造浏览器崩溃，以及配套操作指导视频。
  2. 页面通过紧迫感（如倒计时、在线人数计数或紧迫提示）促使受害者跳过独立核查，按指引复制页面静默写入剪贴板的指令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页声称需完成人机验证以证明“你不是机器人”（prove you’re not a bot），或提示存在虚构的系统故障、软件更新及浏览器异常，引导用户按看似无害的复制粘贴排障指引执行命令。

#### 阶段 2：规避常规脚本拦截的 `nslookup` 粘贴执行

* **行为序列与强迫交互**：
  1. 针对安全软件对传统 `mshta` 与 `PowerShell` 启动指令拦截率持续升高的问题，攻击者将初始命令行替换为系统内建 DNS 查询工具 `nslookup`（如借助 `cmd /c` 调用 `nslookup` 或通过插入 `^` 转义符对命令和域名进行字符级混淆）。
  2. 页面诱导受害者打开 Windows“运行”对话框（Run dialog）或 macOS 终端，粘贴并执行剪贴板中的“排障/验证”命令，绕过浏览器沙箱限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面逐字引文。

![阶段 2 实景（报告原图）：微软提供的 Windows 运行框执行 ClickFix nslookup 命令及其 ^ 字符混淆变体示例](../assets/report_screenshots/p4_cf/www-malwarebytes-com-636922c0f1_41801126.png)

#### 阶段 3：受控 DNS 响应夹带恶意指令与多阶段解码

* **行为序列与强迫交互**：
  1. 被滥用的 `nslookup` 向攻击者预先配置的恶意 DNS 服务器发起解析请求。
  2. 恶意 DNS 服务器不再仅返回常规 IP 地址，而是在响应记录中夹带畸形构造的下一阶段指令或下载指针，并通过命令管道过滤提取该响应字段以触发后续下载动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：ZIP 载荷解包与 ModeloRAT 远控植入

* **行为序列与强迫交互**：
  1. 上述 DNS 夹带指令从外部服务器拉取 ZIP 压缩包并提取其中的恶意 Python 脚本。
  2. 该 Python 脚本在终端运行系统侦察与环境发现任务，随后释放并执行一个 Visual Basic 脚本（VBS）。
  3. 最终由 VBS 释放并启动基于 Python 的远程访问木马 **ModeloRAT**，使攻击者获得受感染 Windows 主机的交互式远控权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix added nslookup commands to its arsenal for downloading RATs - Malwarebytes](https://www.malwarebytes.com/blog/news/2026/02/clickfix-added-nslookup-commands-to-its-arsenal-for-downloading-rats)
