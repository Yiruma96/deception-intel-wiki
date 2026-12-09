# [事件] StealC V2 绕过Chrome v20应用绑定加密与规则化二阶投递窃密器

* **攻击类型**：C++ 信息窃密木马（Infostealer-as-a-Service）与规则驱动二阶投递
* **活跃时间与地区**：V1 始于 2023 年 1 月，StealC V2 于 2025 年 3 月推出并持续迭代（Zscaler ThreatLabz 于 2025 年 5 月 1 日发布深度分析） · 针对全球非独联体（non-CIS）地区 Windows 终端
* **涉事软件与样本**：恶意家族 `StealC V2`（追踪至 2.0.1、2.1.1、2.1.3、2.2.4 等多个版本，采用 `Themida` 加壳）；代表性关联样本 SHA-256 `0b921636568ee3e1f8ce71ff9c931da5675089ba796b65a6b212440425d63c8c`；关联 C2 `45.93.20.64/c090b39aa5004512.php`；分发常借助 `Amadey` / `MintsLoader` 及虚假验证码（ClickFix）诱饵；更新包组件含 `version.json` 与模板 `build.exe`（更新文件名如 `2.0.0.stealc_update`、`2.1.1.stealc_update`、`2.1.2.stealc_update`、`2.0.1.stealc_update`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加载器与虚假人机验证诱饵前置投递

* **行为序列与强迫交互**：
  1. 攻击者通过 ClickFix 虚假验证码页面、盗版软件捆绑或 `Amadey`、`MintsLoader` 等前置恶意加载器，诱导用户在 Windows 主机上落地并执行编译为 x64 架构的 StealC V2 载荷。
  2. 与早期 V1 不同，V2 采用无持久化设计与 Themida 加壳保护，不向系统写入常驻启动项以降低行为暴露风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字诱骗话术（提及借 ClickFix 假验证码及前置加载器实现终端投递）。

#### 阶段 2：过期校验、独联体排除与双层 RC4 解密初始化

* **行为序列与强迫交互**：
  1. StealC V2 启动后首先使用硬编码 RC4 密钥解密核心字符串、内置过期时间及 API 解析所需数据；若系统当前日期已超过预设有效期，进程立即自行终止。
  2. 随后样本校验主机上不存在重复运行实例，并检测操作系统语言——若属于独联体（CIS）国家语言则主动退出。
  3. 通过环境检查后，恶意程序执行第二阶段解混淆，解密 C2 主机地址、URL 路径以及 `kernel32.dll`、`crypt32.dll`、`nss3.dll`、`winhttp.dll` 等 14 个系统 DLL 中的动态 API。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程为端侧静默初始化）。

#### 阶段 3：绕过 Chrome v20 加密收割凭据、钱包与多屏截图

* **行为序列与强迫交互**：
  1. 样本向 C2 发送包含 `build` 标识与基于系统盘卷序列号生成的 32 位 UUIDv4 硬件指纹（`hwid`）的 `create` 注册请求，获取包含唯一 `access_token` 及任务开关的响应配置。
  2. 根据下发指令，StealC V2 支持绕过 Chrome v20 引入的应用绑定加密（App-Bound Encryption），直接搜刮受感染浏览器数据、加密货币钱包插件、Steam 与 Outlook 硬编码路径数据及指定通配文件；与 V1 依赖从 C2 拉取第三方窃密 DLL 不同，V2 将核心窃密逻辑内建并由服务端统一解密回传数据。
  3. 当配置标记 `take_screenshot` 启用时，木马还将捕获受害者支持多显示器的完整桌面屏幕截图一并打包，通过 `upload_file` 操作回传至 C2 面板（面板同步支持 Telegram 机器人实时告警）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：关键词规则触发二阶载荷投递与痕量自毁

* **行为序列与强迫交互**：
  1. 控制面板内置“标记（Marker）”与条件规则引擎：运营者可预设通配关键词（例如匹配窃取到的密码或 Cookie 文件中的 `coinbase.com` 等高价值目标），或依据主机地理位置、运行进程状态自动判定触发条件。
  2. 一旦命中目标规则，C2 在响应 `loader` 请求时下发二阶载荷地址，StealC V2 支持自动静默拉取并执行 EXE（最多重试 10 次）、MSI（`/passive` 静默参数安装，最多重试 10 次）或远程 PowerShell 脚本，并在完成任务且服务端开启 `self_delete` 标志后自删除清理痕迹、将来源 IP 加入当日封禁列表防止重复分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **版本演进与双密钥 RC4 通信**：自 2.1.1 版本起 StealC V2 启用标准 RC4 加密网络通信，至 2.2.4 版本进一步拆分为独立字符串解密密钥与网络传输密钥，网络下载接口亦从 `wininet.dll` 迁移至 `winhttp.dll`（当前仅支持 80 端口 HTTP 通信）；C2 响应报文内刻意插入 10 至 15 位随机小写十六进制键值对（如 `"8b31887be2030b7": "c689cbd9ecfa3cc"`），使同一密钥加密的每次报文密文各异，以此规避静态网络特征检测。
* **C2 状态机与隐蔽对抗**：通信协议精简为 `create`、`upload_file`、`done`、`loader` 四类 JSON 操作，并通过精细化 `opcode`（如 `success`、`blocked`、`error`、`error1`–`error5`、`code: "1000"`）处理异常或非加密探测请求；早期版本曾返回虚假 `404 Not Found` 页面以伪装正常 Web 服务，后续因易被安全研究人员反制指纹识别而修补。
* **面板集成构建与版本控制**：控台内置生成器将自定义 `build` 配置合并进预设 `build.exe` 模板（`RC4` 密钥与 C2 路径需由买卖双方在部署时绑定生成），面板升级包采用带 `version.json` 清单的 ZIP 归档（含 `version`、`admin_update`、`gate_update`、`db_update`、`changes` 字段）并强制版本递增校验以防降级。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [I StealC You: Tracking the Rapid Changes To StealC - Zscaler ThreatLabz](https://www.zscaler.com/jp/blogs/security-research/i-stealc-you-tracking-rapid-changes-stealc)
