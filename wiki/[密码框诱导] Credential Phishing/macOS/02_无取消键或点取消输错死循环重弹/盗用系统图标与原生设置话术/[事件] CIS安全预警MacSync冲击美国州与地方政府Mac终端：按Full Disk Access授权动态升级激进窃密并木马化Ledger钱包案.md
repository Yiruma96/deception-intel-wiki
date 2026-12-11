# [事件] CIS安全预警MacSync冲击美国州与地方政府Mac终端：按Full Disk Access授权动态升级激进窃密并木马化Ledger钱包案

* **攻击类型**：macOS 信息窃取木马（MaaS / Loader-as-a-Service）结合 SEO 投毒与 ClickFix 伪造人机验证社工诱导、假冒系统偏好设置密码死循环弹窗、Full Disk Access 权限感知自适应采集及 Ledger 硬件钱包伴侣应用木马化持久化
* **活跃时间与地区**：2026 年 2 月启动第三波次演进活动，2026 年 4 月前后由 CIS CTI 基于 MS-ISAC 成员确认感染样本并结合 Sophos X-Ops、CloudSEK、Hive Pro、Imperva 追踪披露 · 美国州、地方、部落与领地政府机构（SLTT）macOS 用户 · 定量指标：CIS 恶意域名拦截与报告服务（MDBR）截至报告发布时已拦截逾 **250 万次**与 MacSync Stealer 活动相关的 DNS 请求；MS-ISAC 情报共享计划已分发逾 **1,000 条** IOC；窃密目标覆盖 **13 款** Chromium 内核浏览器、**4 款** Gecko 内核浏览器、逾 **80 款**浏览器加密钱包扩展及逾 **20 款**桌面钱包应用
* **涉事软件与样本**：
  * 恶意家族：MacSync Stealer（MaaS 窃密平台；第三波次由原生 Mach-O 演进为多阶段 Shell 加载器 + `osascript` 全内存执行 AppleScript 的 LaaS 架构）
  * 伪装诱饵与仿冒界面：搜索引擎投毒「免费电子书下载」页、ClickFix 伪造人机安全验证弹窗、假冒 macOS 系统偏好设置风格密码输入框、被篡改替换的本地 Ledger 硬件钱包桌面客户端
  * 涉案域名与 C2 基础设施：
    * ClickFix 恶意落地页（附属构建标签 `s3`）：`hxxp://filegrowthlabs[.]com/s3/?c=AA-0uWlVgQUAHYwCAFVTOQASAAAAAACP`
    * 第一阶段 Zsh 引导端点（冒充儿科医疗诊所域名，附 64 位十六进制受害者关联与防沙箱认证令牌）：`hxxp://mansfieldpediatrics[.]com/curl/b2955c54eb0c047463993b379e015e737aabed37b456aeb0957cf84cdb0ed1f0`
    * 同活动轮换 C2 域名：`houstongaragedoorinstallers[.]com`
    * 跨域名共享硬编码 C2 认证 API Key：`5190ef1733183a0dc63fb623357f56d6`
    * Ledger 后门独立外传端点：与主 C2 基础设施完全分离的另一个攻击者控制端点
  * 端侧路径与产物：Zsh 加载器脚本、动态生成 Stage 2 AppleScript（经 `osascript` 内存执行）、暂存目录 `/tmp/sync[7-digit-random]/`、回传归档 `/tmp/osalogging.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO 投毒引流与 ClickFix 伪造安全验证诱导终端粘贴执行

* **行为序列与强迫交互**：
  1. 受害者（美国 SLTT 政府机构 macOS 终端用户）在搜索“免费电子书下载（free e-Book download）”时点击被 SEO 投毒抬升排名的恶意结果，被重定向至搭载 `s3` 附属构建标签的伪装验证页面 `hxxp://filegrowthlabs[.]com/s3/?c=AA-0uWlVgQUAHYwCAFVTOQASAAAAAACP`。
  2. 页面伪造三步式“安全验证”进度界面（第一步 `Human check` 显示绿色勾选，当前停留在第二步 `Install helper`，第三步为 `Get file`），以需要运行安装助手方可下载电子书为由，分步指令用户按 `⌘ Space` 打开 `Terminal` 并按 `Return`，随后复制页面内提供的 Base64 编码命令粘贴进终端运行（避开常规浏览器下载触发的 Gatekeeper 拦截）。
  3. 页面同时提前在步骤 3 引导用户“在 macOS 弹窗提示时授予系统权限”，为后续端内权限欺骗铺垫心理预期。
* **真实诱骗原话 / 界面文案**：

> **【ClickFix 伪造安全验证页界面文案（来自报告原图 Figure 1）】**
> * 顶部标题：`"Security Verification Required — Complete verification to access your download"`（直译：“需要安全验证 — 完成验证以访问您的下载”）
> * 状态提示框：`"Installation Required — Run the installer to access your ebook download"`（直译：“需要安装 — 运行安装程序以访问您的电子书下载”）
> * 步骤 1：`"Open Terminal: Press ⌘ Space → type Terminal → Return"`（直译：“打开终端：按 ⌘ Space → 输入 Terminal → 按回车”）
> * 步骤 2：`"Run the installer command: Paste the command below into Terminal and press Return"`（直译：“运行安装程序命令：将下方命令粘贴到终端并按回车”）
> * 命令复制区：`echo 'SGVsbG8gV29ybGQ...' |base64 -D|zsh`
> * 步骤 3：`"Grant access when prompted: Allow system permissions when macOS prompts you"`（直译：“出现提示时授予访问权限：在 macOS 提示时允许系统权限”）
> * 底部声明与按钮：`"Installs automatically after command is run."` / `"Continue →"`（直译：“运行命令后自动安装。” / “继续 →”）
>
> **【终端解码后打印的伪装进度提示】**
> * `"Installing package please wait..."`（直译：“正在安装软件包，请稍候...”）

![阶段 1 实景（报告原图）：伪装为电子书下载安全验证的 ClickFix 页面（Figure 1），引导用户打开 macOS Terminal 粘贴 Base64 管道命令并在系统提示时授权](../../../../assets/report_screenshots/p1_perm/www-cisecurity-org-1837e9105f_39cbe8ba.png)

#### 阶段 2：Zsh 后台脱离、API Key 鉴权拉取动态 AppleScript 并强杀终端

* **行为序列与强迫交互**：
  1. 解码命令在终端输出 `"Installing package please wait..."` 掩护的同时，静默执行 `curl` 从 `hxxp://mansfieldpediatrics[.]com/curl/b2955c54eb0c047463993b379e015e737aabed37b456aeb0957cf84cdb0ed1f0` 拉取一阶段 Zsh 脚本并直接管道送入 `zsh` 立即执行。
  2. Zsh 脚本立刻脱离当前 Terminal 进程转入后台静默运行，使用硬编码 API Key（`5190ef1733183a0dc63fb623357f56d6`）与 64 位十六进制认证令牌向 C2 鉴权（若此前已取得系统密码，脚本还会上报密码以便 C2 按单机定制二阶段载荷），随后下载由 C2 动态生成（内嵌硬编码受害者 IP 地址等元数据）的 Stage 2 AppleScript。
  3. 载荷直接喂入苹果原生签名可执行文件 `osascript` 实现纯内存执行，随即强行终止 `Terminal` 应用以隐藏交互痕迹，识别当前用户名并在临时目录下建立随机 7 位数字命名的暂存目录 `/tmp/sync[7-digit-random]/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术（终端持续显示阶段 1 解码回显 `"Installing package please wait..."` 直至被强杀）。

#### 阶段 3：假冒系统偏好设置密码死循环弹窗与 Full Disk Access 自适应权限探测

* **行为序列与强迫交互**：
  1. AppleScript 探测当前 macOS 账户是否设置了密码：若无密码则免交互直接推进；若需要密码以解密 Keychain 条目和访问受保护数据，载荷调用合法 macOS 系统图标弹出仿冒「系统偏好设置」风格的认证输入框。
  2. 该伪造对话框**剥离了取消按钮且无限循环**，直到受害者输入正确的账户开机密码为止。
  3. 在进入本地文件收集时，载荷实时检测当前执行上下文在受害主机上实际获得的权限级别：一旦确认已具备 **`Full Disk Access`（完全磁盘访问）** 权限，即自动切换至更激进的深度全盘采集策略。
* **真实诱骗原话 / 界面文案**：

> **【假冒 macOS 系统偏好设置密码认证死循环弹窗】**
> * `"Required Application Helper. Please enter password for continue."`（直译：“必需的应用程序助手。请输入密码以继续。”）

#### 阶段 4：九大模块全面收割、虚假兼容性报错掩护与分片回传

* **行为序列与强迫交互**：
  1. **浏览器凭据与钱包扩展双轮收割**：第一轮同时遍历 13 款 Chromium 内核浏览器与 4 款 Gecko 内核浏览器的各配置文件，复制 `Cookies`、`Login Data`、`Web Data`、`Local Extension Settings` 与 `IndexedDB` 目录；第二轮专门针对相同配置文件中的逾 80 款加密货币钱包扩展 ID，独立提取 `Local Extension Settings` 与 `IndexedDB`。
  2. **系统凭证、云密钥与通信数据**：收割 macOS Keychain 数据库、SSH 私钥、AWS 凭据、Kubernetes 配置文件及其他云服务商密钥、Shell 历史文件（暴露内网 SSH 连接指令、内联 API Token、数据库连接串与云 CLI 命令，构成企业内网横向移动风险）、完整 `Telegram Desktop` 本地数据目录（可免密与绕过 2FA 接管账号）、Safari 数据（Cookie、自动填充值、浏览历史）、Apple Notes 数据库以及 Desktop、Documents、Downloads 目录下敏感扩展名文件（已获 Full Disk Access 时采用更激进采集方式），并将系统概况、用户名、密码及 C2 写入的受害者 IP 汇入信息文件。
  3. **桌面钱包采集与分片外传**：提取逾 20 款桌面加密钱包应用存储数据与凭据，并将全部战果打包生成 `/tmp/osalogging.zip`。
  4. 采集完成后，载荷向受害者弹出虚假的系统不支持报错文案掩饰异常活动；后台 Zsh 脚本将 `/tmp/osalogging.zip` 按 10 MB 分段通过 `HTTP PUT` 上传至 C2（采用递增退避策略最多重试 8 次），确认回传成功后彻底清理本地作案痕迹。
* **真实诱骗原话 / 界面文案**：

> **【数据采集完成后的虚假不兼容掩护弹窗（CloudSEK 披露）】**
> * `"Your Mac does not support this application. Try reinstalling or downloading the version for your system"`（直译：“您的 Mac 不支持此应用程序。请尝试重新安装或下载适用于您系统的版本”）

#### 阶段 5：Ledger 硬件钱包伴侣软件木马化替换与持久助记词窃取

* **行为序列与强迫交互**：
  1. 载荷从 C2 下载恶意修改后的 Ledger 硬件钱包应用核心文件，直接覆盖替换受害者 Mac 上已安装的合法 Ledger 客户端核心文件。
  2. 被植入后门的 Ledger 应用在 MacSync Stealer 主体被清除后仍长期持久化驻留；此后每当受害者重新打开受感染的 Ledger 应用并输入恢复助记词（seed phrases）时，后门代码均会静默捕获助记词并直接回传至**与主 C2 基础设施完全独立的另一攻击者控制端点**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（受害者在看似正常的本地 Ledger 客户端内完成助记词输入）。

---

### 真实样本静态逆向与代码对抗特征

* **Loader-as-a-Service（LaaS）两阶段内存加载架构**：
  * 引导阶段通过 `echo '...' |base64 -D|zsh` 绕过浏览器下载隔离（Gatekeeper），终端打印 `"Installing package please wait..."` 同时执行 `curl ... | zsh`。
  * `/curl/<64位hex令牌>` 端点兼作受害者关联 ID 与沙箱执行限制门控；URL 路径 `/s3/` 与样本自识别元数据中的构建标签 `s3` 一一对应。
  * C2 鉴权采用跨域名复用的硬编码 API Key `5190ef1733183a0dc63fb623357f56d6`（已在 `mansfieldpediatrics[.]com` 与 `houstongaragedoorinstallers[.]com` 两个轮换域名样本中确认一致）。
* **per-victim 动态生成与原生二进制借壳免杀**：
  * Stage 2 AppleScript 由 C2 按受害者动态注入硬编码受害者 IP 地址（并可根据预上传的系统密码预配置载荷），直接管道送入苹果官方签名的 `/usr/bin/osascript` 全内存执行，避免落地恶意 Mach-O 二进制。
* **本地暂存、分块外传与九模块分级采集**：
  * 强杀 `Terminal` 后创建 `/tmp/sync[7-digit-random]/` 与 `/tmp/osalogging.zip`；外传采用 `HTTP PUT` 按 10 MB 分块、递增退避最多 8 次重试，完成后清理痕迹。
  * 包含 9 个独立采集模块，且依据是否持有 `Full Disk Access` 动态切换文件搜刮烈度；针对浏览器的通用凭据窃取与 80+ 钱包扩展提取实现为两趟独立扫描逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MacSync Stealer Campaign Impacting U.S. SLTT macOS Users: Full Disk Access Adaptive Harvesting & Ledger Trojanization - CIS Security](https://www.cisecurity.org/insights/blog/macsync-stealer-campaign-impacting-us-sltt-macos-users)
