# [APT] BlueNoroff组织利用投资招聘话术诱导加密企业工程师运行ObjCShellz远程终端载荷案

* **攻击类型**：APT 社交工程诱骗与 macOS 后期远控载荷执行（冒充风险投资人或猎头开展合作/求职接触，配合多阶段投递诱导运行临时签名 Objective-C 远程 Shell 木马 `ObjCShellz`）
* **活跃时间与地区**：仿冒域名注册于 2023 年 5 月 31 日；2023 年 9 月至 10 月在 VirusTotal 出现来自日本与美国的样本提交；Jamf Threat Labs 于 2023 年 11 月 6 日公开披露 · 重点面向日本、美国及全球加密货币交易所、风险投资机构与银行从业者 · Jamf 分析时该样本在 VirusTotal 的检出率为 0
* **涉事软件与样本**：
  * **威胁组织与关联行动**：朝鲜 **BlueNoroff**（属 `RustBucket` 战役体系）
  * **恶意家族与载荷**：`ObjCShellz`（独立 Mach-O Universal Binary，Objective-C 编写，内部核心类及标识为 `ProcessRequest`，采用 ad-hoc 临时签名，不以 `.app` Bundle 形态运行；Jamf 报告未在文本中公布其 SHA-256 哈希字符串）
  * **仿冒与 C2 基础设施**：
    * 仿冒加密交易所域名：`swissborg[.]blog`（注册于 2023 年 5 月 31 日，仿冒合法加密货币交易所 `swissborg.com` 及其官方博客 `swissborg.com/blog`）
    * 硬编码拆分拼接 C2 URL：`hXXp://swissborg.blog/zxcv/bnm`
    * 解析 IP：`104.168.214[.]151`（此前亦关联同一攻击者的其他恶意软件；Jamf 尝试通信后该 C2 服务端随即下线）
  * **系统接口与网络特征**：`NSProcessInfo`（`operatingSystemVersionString`）、`NSMutableURLRequest`、`NSURLSession`、`system()`（`sh -c`）、`NSLog`、`NSTimer`（`startTimer`）、`NSRunLoop`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充投资人或猎头开展社工接触与信任铺垫

* **行为序列与强迫交互**：
  1. BlueNoroff 将加密货币交易所、风险投资公司及银行作为主要财务攻击目标。
  2. 在 `RustBucket` 关联行动中，攻击者以风险投资人或高级猎头的身份主动联系目标企业工程师或从业者（据 2023 年 9 月至 10 月的 VirusTotal 提交来源覆盖日本与美国）。
  3. 攻击者通过表达商业合作意向或提供高价值职业/项目利益机会，与目标建立多轮信任关系，为后续投递文件与运行测试工具铺路。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者冒充投资人或猎头主动接触目标，声称有意向与其开展合作或向其提供对其有利的机会，借此推进社工诱导（Jamf 原文："In this campaign, the actor reaches out to a target claiming to be interested in partnering with or offering them something beneficial under the guise of an investor or head hunter."）。

*(注：报告所配封面头图经核查为纯装饰性博客插画，非真实诱骗对话或程序界面截图，故不作内嵌。)*

#### 阶段 2：多阶段投递并诱导执行独立 ad-hoc 签名载荷 `ObjCShellz`

* **行为序列与强迫交互**：
  1. Jamf Threat Labs 研判该 `ObjCShellz` 样本（`ProcessRequest`）属于基于社交工程投递的多阶段攻击链路中的后期载荷（later-stage payload），用于在系统已被突破后由操作员手动下发命令。
  2. 该载荷以独立可执行文件形态（未打包进 `.app` Bundle 目录）部署于受害 macOS 主机，并采用 ad-hoc 临时签名与通用架构（Universal Binary）构建，在分析时保持 VirusTotal 零检出状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗或操作引导原话（Jamf 报告注明初始入侵载体尚未完全公开披露，判定系此前 BlueNoroff 社工投毒链条的后期执行阶段）。

#### 阶段 3：字符串拼接拼装仿冒加密平台 C2 并发送版本指纹信标

* **行为序列与强迫交互**：
  1. 程序启动后，`main` 函数初始化 `ProcessRequest` 类实例，调用 `startTimer` 建立循环定时器，并借助 `NSRunLoop` 保持主线程持续驻留。
  2. 为规避静态字符串特征检测，样本在代码内部将 C2 URL 拆分为两段独立字符串，于运行时动态拼接出完整目标路径 `hXXp://swissborg.blog/zxcv/bnm`——其域名刻意仿冒瑞士合法加密交易所 `swissborg.com` 的博客路径 `swissborg.com/blog`，使外连流量混入正常行业访问活动。
  3. 定时器周期性触发 `sendRequest` 方法：调用 Objective-C `NSProcessInfo` 的 `operatingSystemVersionString` 属性获取宿主机 macOS 版本，构造 `NSMutableURLRequest` 并通过 `NSURLSession` 发送包含 JSON 载荷 `{"sdf":"wsx","info":"operatingSystemVersionString"}` 的 HTTP `POST` 心跳请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为无界面后台信标与域名混肴行为）。

#### 阶段 4：接收 C2 响应并调用 `system()`（`sh -c`）实施远程交互式命令控制

* **行为序列与强迫交互**：
  1. 一旦仿冒 C2 域名返回指令响应，回调函数 `[ProcessRequest sendRequest]_block_invoke` 随即作为命令执行器触发。
  2. 回调内直接调用 C 标准库函数 `system()`，在底层拉起 `sh -c` 执行攻击者下发的任意 Shell 指令，实现简洁但功能完整的交互式远程终端控制。
  3. 样本反常地通过 `NSLog` 将等待执行的服务端响应及命令执行成功/失败结果写入系统日志，并在定时器驱动下持续循环等待下一轮指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制形态与静态逃逸特征**：
  * **文件结构**：独立 Objective-C Mach-O Universal Binary，带有 ad-hoc 临时签名，标识为 `ProcessRequest`，不附带标准 `.app` 目录与 `Info.plist`。
  * **C2 字符串拆分混肴**：将 `hXXp://swissborg.blog/zxcv/bnm` 拆分为两个独立字符串并于运行时拼接，规避静态规则匹配。
* **核心类方法与调用链**：
  * `main`：实例化 `ProcessRequest`，调用 `startTimer` 启动周期性 `NSTimer`，以 `NSRunLoop` 维持主事件循环常驻。
  * `[ProcessRequest sendRequest]`：调用 `NSProcessInfo` 获取 `operatingSystemVersionString`，构建 `NSMutableURLRequest` 经 `NSURLSession` 发起 `POST` 请求。
  * `[ProcessRequest sendRequest]_block_invoke`：解析 C2 返回内容并调用 `system()`（隐式执行 `sh -c`），同时以 `NSLog` 记录待执行指令及执行结果。
* **网络请求与 `User-Agent` 指纹特征**：
  * **POST JSON 载荷格式**：
    ```json
    {"sdf":"wsx","info":"operatingSystemVersionString"}
    ```
    其中 `"info"` 字段值在运行时替换为 `processInfo.operatingSystemVersionString` 实际返回值。
  * **`NSURLSession` 自动生成 `User-Agent` 构成**：
    * `AppName`：正常取自 `Info.plist` 的 `CFBundleName`，因本样本以独立二进制而非 `.app` Bundle 运行，该值自动回退为可执行文件名；
    * `AppVersion`：正常取自 `Info.plist` 的 `CFBundleShortVersionString`，缺省时自动填充为 `unknown version`；
    * 后接 `CFNetworkVersion` 与 `DarwinVersion`（Darwin / XNU 内核版本）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlueNoroff strikes again with new macOS malware - Jamf Threat Labs](https://www.jamf.com/blog/bluenoroff-strikes-again-with-new-macos-malware)
