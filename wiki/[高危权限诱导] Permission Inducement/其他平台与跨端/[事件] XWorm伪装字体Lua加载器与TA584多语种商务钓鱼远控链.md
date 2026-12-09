# [事件] XWorm伪装字体Lua加载器与TA584多语种商务钓鱼远控链

* **攻击类型**：高危权限诱导 · 多语种商务钓鱼与 ClickFix / 伪装字体加载器远控投放（初始访问 / 防御规避 / 命令与控制）
* **活跃时间与地区**：2024 年中期至 2026 年 7 月持续演进（TA584 自 2020 年 11 月起活跃，2025 年 3—12 月月度行动量增长超三倍，单波次覆盖数百家机构、发送数千至近 20 万封邮件；伪装 `.ttf` 的 Lua 加载器波次自 2025 年 10 月起演进并于 2026 年 3 月下旬起全球大规模扩散）· 北美、英国、爱尔兰、德国、澳大利亚及全球企业 Windows 终端
* **涉事软件与样本**：威胁组织 `TA584`（与 `Storm-0900` 重叠）；仿冒机构涵盖医疗、政府监管（如 HSE、OSHA、Medicare、Companies House）、招聘（Michael Page、Addeco）及商业支付服务（BBB、PayPal、OneDrive 等）；涉事恶意家族包括 `XWorm`（`P0WER` 配置）、`Tsundere Bot`（Node.js 后门/加载器），以及伪装 `.ttf` 字体加载链投放的 `XWorm`、Remcos、Agent Tesla 与 `Best Private LOGGER`（Snake Keylogger 变体）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多语种定向商务钓鱼与动态引流

* **行为序列与强迫交互**：
  1. **TA584 轮换式钓鱼波次（Proofpoint 披露）**：利用被控高龄个人邮箱或劫持的第三方邮件服务（如 SendGrid、Amazon SES），按区域切换语言与本地品牌发送债务催收、发票付款、税务申报、医疗检查结果、招聘及商事投诉（如 BBB、HSE）邮件；2025 年 12 月波次甚至在邮件中嵌入印有受害者真实姓名与地址的伪造实体信件照片以提升可信度。
  2. **TTF 陷阱商务诱饵（FortiGuard Labs 披露）**：自 2026 年 3 月下旬起，攻击者冒充知名企业以商务合作或付款催办为由，发送附带恶意压缩包或下载链接的紧急钓鱼邮件。
  3. **多层跳转与地理/IP 过滤**：TA584 为每名目标生成唯一链接，经被控域名、AWS S3 或 `404 TDS` / `Keitaro TDS` 等流量分发系统多层跳转，通过地理围栏与 IP 过滤后才呈现与邮件主题一致的落地页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼邮件围绕未结款项、商务合作、商事投诉、医疗/监管核查（如 HSE 信息补报）或招聘通知制造紧迫感，要求收件人点击专属链接查看文档、核对交易或提交所需资料（两份一手报告以脱敏截图呈现，未转写完整逐字文本）。

![阶段 1 实景（报告原图）：Proofpoint 统计的 2025 年 3 月至 12 月 TA584 月度钓鱼行动次数趋势图（由 3 月 5 起增至 11—12 月各 20 起）](../../assets/report_screenshots/p1_perm/www-proofpoint-com-5742cc1315_9b3b7626.png)

#### 阶段 2：假验证与双路径端侧执行诱导

* **行为序列与强迫交互**：
  1. **路径 A（TA584 早期倒计时下载 → 2025 年 7 月起转向 ClickFix）**：早期落地页在右上角设置倒计时并回显受害者姓名，完成 CAPTCHA 后诱导下载压缩的脚本或快捷方式（`.lnk`）；2025 年 7 月下旬起改用滑块验证触发 **ClickFix** 假故障/验证页面，诱导用户在终端手动复制并运行远程 PowerShell 命令，同源 IP 拉取载荷后页面自动跳转至正常站点（如 `docusign[.]com`）掩饰。
  2. **路径 B（TTF 陷阱压缩包触发）**：受害者解压并运行商务附件内高度混淆的 JScript 脚本；脚本自检环境后复制至 `%PUBLIC%\Libraries` 并借助计划任务持久化，继而释放 LuaJIT（或 AutoIt）解释器及伪装成 TrueType 字体（`.ttf`）的恶意加载脚本并执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * TA584 落地页通过倒计时、滑块 CAPTCHA 与 ClickFix 假错误提示对话框，引导用户按页面分步指引将伪装修复/验证指令复制粘贴至本机运行（报告以界面截图展示，未逐字录出）。

#### 阶段 3：无文件内存加载与深度对抗驻留

* **行为序列与强迫交互**：
  1. **XWorm `P0WER` 链**：远程脚本绕过 AMSI 扫描并在内存中反射加载自定义 .NET 加载器，以进程镂空（Process Hollowing）方式将 `XWorm` 注入受信任系统进程 `RegSvcs.exe` 运行，同时清空剪贴板抹除 ClickFix 命令痕迹，并下载 `SharpHide` 模块利用空字节隐藏启动注册表项，实现开机动态拉取远程脚本的无文件驻留。
  2. **Tsundere Bot 链**：远程脚本拉取安装 Node.js 环境并解密内置加载脚本与后门主体，若检测到 CIS 地区系统语言则退出；随后通过以太坊智能合约（EtherHiding 机制）共识获取 C2 地址并建立 WebSocket 通信。
  3. **伪装 `.ttf` Lua / AutoIt 加载链**：LuaJIT 解释器读取实为 Lua 脚本的 `.ttf` 文件，经多层解码、诱饵内存干扰与壳体特征擦除后，在内存中加载 Donut 包装载荷（2026 年 6 月变体升级为分页加密配合异常处理按需解密执行）；同类 AutoIt 变体则挂起系统合法进程（如 `colorcpl.exe`）完成内存注入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远程控制、凭据收割与后续勒索风险

* **行为序列与强迫交互**：
  1. `XWorm`、Remcos、Agent Tesla 及 `Best Private LOGGER` 等远控与窃密载荷在内存激活后，向攻击者提供完整远程管理控制权，持续收集主机指纹、窃取账户与敏感凭据并按需拉取次级插件。
  2. `Tsundere Bot` 上报主机配置并支持任意 JavaScript 任务下发及 SOCKS5 代理转发；Proofpoint 高置信度评估 TA584 作为初始访问代理（IAB），其感染链极易进一步演变为勒索软件攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本层抗分析与伪装架构**：初始 JScript 综合采用字符串数组映射、控制流平坦化、分隔符拆分拼接与防篡改校验对抗人工与自动化分析；次级加载器将真实脚本伪装为 `.ttf` 字体扩展名并依托轻量级 LuaJIT（FFI 调用原生系统 API）或 AutoIt 解释器运行，大幅压低静态检出率。
* **内存态隐蔽与持久化对抗**：载荷普遍采用无文件内存执行范式（AMSI 绕过 + 合法系统进程镂空、Donut 反射加载 + 头部特征遮蔽、分页加密 + 向量异常处理按需执行及诱饵内存混淆），并结合注册表隐藏键或区块链智能合约（EtherHiding）提高清除与阻断难度。
* **端侧防御抽象要点**：仅依赖静态哈希或邮件内容特征难以应对高周转行动；需通过组策略限制非必要用户的 PowerShell 与 `Win+R` 运行权限，启用应用控制（AppLocker / WDAC）阻断用户可写目录启动 `node.exe` 或异常解释器，对文档附件实施内容无害化（CDR），并监控异常 WebSocket 与公共区块链 RPC 外联流量。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Can't Stop, Won't Stop — TA584 Innovates Initial Access Delivering XWorm (2026)](https://www.proofpoint.com/us/blog/threat-insight/cant-stop-wont-stop-ta584-innovates-initial-access)
  * [FortiGuard Labs: The TTF Trap — A Global Campaign of a Low-Detection Lua Loader (2026-03)](https://www.fortinet.com/blog/threat-research/the-ttf-trap-a-global-campaign-of-a-low-detection-lua-loader)
