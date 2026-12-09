# [sample] ClickFix_MuddyWater_2026May_ChainShellTsundereBot_JS_bedb882c（强混淆 Node.js WebSocket 远控脚本载荷 sysuu2etiprun.js：链上接口寻址与主机指纹回传剖析）

* **攻击类型**：恶意脚本载荷投递（强混淆 Node.js 远程控制执行器 · 关联 ClickFix 与鱼叉投递链）
* **活跃时间与地区**：2026-05-10 首次捕获（MalwareBazaar，同日另捕获 901.7 KB 同源变体 `VfZUSQi6oerKau.js`） · 情报归因指向中东、欧洲与非洲目标；原档案未披露具体感染量与涉案金额
* **涉事软件与样本**：
  * **交付文件与运行环境**：`sysuu2etiprun.js`（`207,122` 字节，Node.js 脚本，依赖 `ws`、`ethers`、`crypto`、`os`、`child_process` 模块；并行变体 `VfZUSQi6oerKau.js`，SHA-256 `c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d`）
  * **恶意家族与情报归属**：`MuddyWater-ChainShell`（外部情报归属 `MuddyWater / Mango Sandstorm` 与 `ChainShell / TsundereBot`；关联母事件：`[APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具.md`）
  * **通信与寻址组件**：`SecureWebSocketClient` 类；经 `ethers` 只读合约接口查询并投票选定 WebSocket 控制端地址（具体合约、RPC 与 URL 经十六进制字符串表混淆隐藏）
  * **SHA-256**：`bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f`（原始压缩归档 SHA-256：`c2d3b7a0c59457613dc899cf5d44a442e78ba5c8f1fbb14a372f3a31a1bc2b86`）
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/MuddyWater-ChainShell_bedb882c6e2c_bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/MuddyWater-ChainShell_bedb882c6e2cf896.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置投递入场与反分析自校验初始化

* **行为序列与强迫交互**：
  1. 依据关联母事件情报，该类混淆脚本通过鱼叉邮件或前置 ClickFix 命令诱骗链落盘执行（本 `207,122` 字节 `.js` 实样本身不含前端 HTML 诱饵、剪贴板覆写或社工弹窗）。
  2. 脚本入口执行 IIFE 字符串数组旋转校验与正则自检，并在异常捕获分支静默忽略错误后实例化 `SecureWebSocketClient`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本为纯后台混淆执行载荷）。

#### 阶段 2：区域语言排除校验与主机指纹采集

* **行为序列与强迫交互**：
  1. `SecureWebSocketClient` 在建立外部通信前执行系统区域检查，若匹配内置排除语言代码（含 `hy`、`az`、`be`、`kk`、`ky`、`ru`、`tg`、`uk`、`uz` 等）则直接退出进程。
  2. 校验通过后综合调用 `os` 与隐藏窗口 `execSync` 采集主机名、用户名、硬件配置、MAC 地址、Windows 版本、卷序列号（`Volume Serial Number`）、BIOS/UUID 及注册表 `MachineGuid`，经 `crypto` 派生 UUID 格式 `userId`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：链上智能合约寻址与加密 WebSocket 上线

* **行为序列与强迫交互**：
  1. 脚本利用 `ethers` 实例化多路节点提供者与合约对象，查询并按出现频次投票选出候选 WebSocket 控制地址（全数失败时延时重试）。
  2. 建立 `WebSocket` 长连接后将 `userId` 与 `systemData` 加密上报，并维持心跳定时器与断线重连。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密指令动态执行与静态实测边界

* **行为序列与强迫交互**：
  1. 收到服务端加密消息后解密解析 JSON，注入包含 `require` 与 `global.serverSend` 的运行上下文，借助 `new Function` 动态执行指令并回传结果。
  2. 静态边界：母事件情报归因该行动用于部署合法 RMM 工具或交互式 Shell，但本地 `207,122` 字节混淆 JS 未以明文暴露智能合约地址、C2 URL 或 RMM 安装逻辑，具体后渗透动作依赖运行时解混淆与链上寻址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层字符串加密与控制流平坦化**：文件带 UTF-8 BOM 头，采用 `obfuscator.io` 典型 IIFE 架构将核心标识转义存放于数组 `e()`，配合偏移包装函数 `f`/`g`、正则自校验与 `try/catch` 异常吞没对抗静态分析。
* **链上弹性寻址与内存执行架构**：依托 `ethers` 读取链上合约配置动态解析 WebSocket 控制端，并结合 `crypto` 通道加密与 `new Function` 实现无明文 URL 的内存指令派发。
* **防御缓解要点**：在静态层识别超大体积强混淆 JS 载荷与非常规外部 RPC/WebSocket 依赖组合，在终端行为层阻断脚本运行时查询系统 `MachineGuid`、卷序列号并派生可疑远控子进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地 JS 实样的静态逆向档案；关联母事件见同目录 `[APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f`）：[bazaar.abuse.ch/sample/bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f/](https://bazaar.abuse.ch/sample/bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f/)
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/MuddyWater-ChainShell_bedb882c6e2c_bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/MuddyWater-ChainShell_bedb882c6e2cf896.js`
