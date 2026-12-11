# [事件] Jamf披露FlexibleFerret假求职测评macOS行动（2025-11）：摄像头受阻ClickFix脚本与MediaPatcher仿Chrome授权及假密码框窃密

* **攻击类型**：虚假招聘社会工程学行动（ClickFix 终端命令诱导 + 仿浏览器双重弹窗窃密 + 多阶段 macOS 远控后门）
* **活跃时间与地区**：2025年初家族首次披露，2025年10月16日至11月12日（VirusTotal 样本观测时间窗）持续活跃，2025年11月25日 Jamf Threat Labs 公开剖析；面向全球求职者（特别是加密货币与运营管理岗位人群），归因朝鲜关联的 **Contagious Interview** 行动；原文未披露具体受害人数或损失金额，披露捕获 6 个低检出率（0/63 至 4/63）前端 JavaScript 投递文件。
* **涉事软件与样本**：
  * **恶意家族与伪装应用**：`FlexibleFerret`（包含 Golang 后门项目 `CDrivers`）；临时签名（ad-hoc signed）伪装应用 `MediaPatcher.app`。
  * **钓鱼域名与测评链接**：`evaluza[.]com`、`proficiencycert[.]com`（如 `proficiencycert[.]com/apply/o5s3x9e7i4w1mwie3h6j3ygf`）。
  * **分发、落地与持久化路径**：`/var/tmp/macpatch.sh`（亦见 `cdrivMac.sh`）、`/var/tmp/CDrivers.zip`、`/var/tmp/CDrivers/drivfixer.sh`、`driv.go`、`~/Library/LaunchAgents/com.driver9990as7tpatch.plist`。
  * **载荷下载、外泄接口与 C2**：`hxxps://app.zynoracreative.com/updrv8/drvMac-as7t.patch`（含 `drv-Arm64.patch` / `drv-Intel.patch` 分支）；借助合法 Dropbox API `content.dropboxapi.com/2/files/upload` 外传凭据并查询 `api.ipify.org`；后门硬编码 C2 `hxxp://95.169.180.140:8080`。
  * **前端 JS 样本标识（截图中可见前缀）**：`index-DvemzG7B.js`（`fa0022f19c01c56beffe1447e6d62358e770...`）、`index-CPFNppBY.js`（`7c1e5f1fadd194555a77f13105b988c0f299...`）、`index-jhjOaU1A.js`（`0267702a659b7e6b8ae0ce994ad3e6d42674...`）、`index-CqbJD9nH.js`（`14a56d6381c1ee8e0561da1fbdb895e6ba70...`）、`index-DpCp5Yx2.js`（`8cacecc1d0da29a5928f73d5b1c1301c6e78...`）、`index-CS88-QE_.js`（`d9ee3e3af1c57022ba1e843d78ec2b4fb6cb...`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：LinkedIn 引流与定向招聘测评伪装

* **行为序列与强迫交互**：
  1. 攻击者在 LinkedIn 接触求职者并引导访问虚假测评网站（如 `evaluza[.]com` 与 `proficiencycert[.]com`），某 LinkedIn 用户曾公开披露遭同一域名要求录制自我介绍视频及提供个人资料的经历。
  2. 网页前端脚本内置大量职位与公司信息目录，根据专属申请链接动态渲染对应岗位职责与限时测评界面，制造专业招聘假象。
* **真实诱骗原话 / 界面文案**：

> **【招聘测评页面标题】**
> * `"Blockchain Capital Operations Manager Hiring Assessment"`（区块链资本运营经理招聘测评）
>
> **【原文转述话术】**
> * 页面提示应聘者启动限时在线测评并列出具体岗位职责，随后要求在测评门户上录制自我介绍视频并提交个人资料。

![阶段 1 实景（报告原图）：VirusTotal 检索到的 6 个低检出率前端诱骗投递 JavaScript 样本](../../../../assets/report_screenshots/p1_perm/www-jamf-com-d52fd777df_9174c968.png)

#### 阶段 2：摄像头权限受阻伪故障与终端修复命令诱导

* **行为序列与强迫交互**：
  1. 进入视频录制环节后，页面故意触发错误提示，谎称浏览器摄像头或麦克风访问权限遭到系统阻断。
  2. 网页随即将一段拼接生成的终端 `curl` 下载命令包装成必要修复方案，诱导用户在 macOS 终端直接粘贴执行，进而绕过 Gatekeeper 检查并在 `/var/tmp/macpatch.sh` 后台运行脚本。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页声称摄像头或麦克风访问权限被阻止（blocked），并将提供的 macOS 终端 `curl` 指令说成恢复音视频授权所必需的操作。

#### 阶段 3：环境适配持久化与仿 Chrome 双重弹窗诱骗

* **行为序列与强迫交互**：
  1. 二阶段脚本检测主机处理器架构（`arm64` 或 Intel），拉取对应载荷解压至 `/var/tmp/CDrivers`，并写入登录项配置（`~/Library/LaunchAgents/com.driver9990as7tpatch.plist`）建立持久化。
  2. 随即启动包内临时签名的 `MediaPatcher.app`，先弹出仿 Chrome 风格的摄像头访问请求框迎合前序“修复摄像头”预期，再紧接着弹出仿 Chrome 样式的系统密码框套取用户口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱饵应用依次呈现仿 Chrome 摄像头访问请求框与仿 Chrome 密码输入提示框，利用上下文连续性欺骗用户输入密码。

#### 阶段 4：合法云盘 API 外泄凭据与 Go 后门远控驻留

* **行为序列与强迫交互**：
  1. 捕获到的用户密码连同通过 `api.ipify.org` 获取的公网 IP，经由合法 Dropbox 文件上传接口（`content.dropboxapi.com/2/files/upload`）外传至攻击者账户。
  2. 后台同时通过内置 Go 运行时执行 `driv.go` 后门，生成主机标识文件 `.host` 并连接硬编码 C2（`95.169.180.140:8080`）进入指令循环，支持信息采集、文件收发、系统命令执行以及 Chrome 扩展与登录凭据库窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本分段拼接与接口隐蔽**：前端利用多变量动态组装目标下载指令，诱骗应用内部亦通过短字符串碎片拼接还原 `content.dropboxapi.com` 上传地址，以规避静态关键字检测并借正常云存储通道混入业务流量。
* **自带运行时执行与异常恢复**：通过随包携带的 Go 运行时直接解释执行 `driv.go`（主循环 `StartFirst5179Iter` 封装有 `recover()` 容错休眠机制），将主机探测、文件传输、OS 命令与浏览器数据窃取封装为四字符指令协议运行。
* **核心战术归类与防御要点**：整体行为对应 **Initial Access / Execution（社工诱导与脚本执行）**、**Credential Access（仿浏览器弹窗凭据窃取）** 与 **Persistence / Command and Control（持久化与远控通信）**；企业与个人应严禁在终端运行任何在线面试网站给出的排障命令，并重点监控临时签名应用伪造系统/浏览器授权框及调用公网云盘上传接口的异常行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FlexibleFerret: macOS Malware Deploys in Fake Job Scams - Jamf](https://www.jamf.com/blog/flexibleferret-malware-continues-to-adapt)
