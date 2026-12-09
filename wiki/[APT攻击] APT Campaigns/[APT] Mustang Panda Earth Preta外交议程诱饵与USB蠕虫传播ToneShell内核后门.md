# [APT] Mustang Panda Earth Preta外交议程诱饵与USB蠕虫传播ToneShell内核后门

* **攻击类型**：APT 定向网络间谍攻击（仿冒官方外交会议议程鱼叉式钓鱼、合法程序 DLL 侧加载、`ToneDisk` USB 蠕虫横向传播、已泄露数字证书签名微过滤内核 Rootkit 保护及 `ToneShell` 内存后门注入）
* **活跃时间与地区**：2024 年 9 月通过 NameCheap 注册本轮 `ToneShell` C2 域名；2025 年 2 月起疑似启动新一轮攻击，2025 年中在亚洲发现恶意内核驱动文件（主要针对东南亚与东亚政府机构，其中**缅甸与泰国**受针对最为严重）；同时在 2025 年全年持续针对欧洲外交机构（被 CERT-EU 列为 Union entities 的高暴露风险威胁组织 `High exposure`）；2025 年 12 月卡巴斯基公开披露内核驱动与 `ToneShell` 细节，2026 年 4 月 8 日发布 CERT-EU 2025 年度威胁态势报告
* **涉事软件与样本**：
  * **威胁组织**：Mustang Panda（又称 HoneyMyte、Bronze President、Earth Preta）
  * **涉案载荷与工具**：`ToneShell` 后门、`PlugX`、`ToneDisk` USB 蠕虫；恶意内核微过滤驱动（`ProjectConfiguration.sys`、`AppvVStram_.sys`，注册服务键名 `ProjectConfiguration`）
  * **诱饵主题与签名证书**：仿冒“欧盟委员会官方会议议程”（official European Commission meeting agenda）的诱饵文档；内核驱动使用失窃或泄露的 `Guangzhou Kingteller Technology Co., Ltd.` 数字证书签名（证书序列号 `08 01 CC 11 EB 4D 1D 33 1E 3D 54 0C 55 A4 9F 7F`，有效期为 2012 年 8 月至 2015 年）
  * **C2 域名**：`avocadomechanism[.]com`、`potherbreference[.]com`（均于 2024 年 9 月经 NameCheap 注册）
  * **样本哈希（MD5）**：
    * `36f121046192b7cac3e4bec491e8f1b5`（`AppvVStram_.sys`）
    * `fe091e41ba6450bcf6a61a2023fe6c83`（`AppvVStram_.sys`）
    * `abe44ad128f765c14d895ee1c8bad777`（`ProjectConfiguration.sys`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒欧盟外交会议议程钓鱼与 USB 蠕虫渗透）

* **行为序列与强迫交互**：
  1. **欧洲外交机构定向鱼叉投递**：2025 年全年，Mustang Panda 持续向欧洲外交机构发送定向鱼叉式钓鱼邮件，在其中一次行动中投递伪装成欧盟委员会官方会议议程的诱饵文档，诱使外交人员打开启动感染链。
  2. **东南亚/东亚目标前期感染与复利用**：在东南亚及东亚地区（尤以缅甸和泰国政府机构为重），绝大多数受害主机此前已感染 `ToneDisk` USB 蠕虫、`PlugX` 或早期版本的 `ToneShell`；卡巴斯基研判攻击者大概率借助已沦陷主机部署了 2025 年新版内核级驱动载体。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（欧洲外交钓鱼诱饵主题）】**
> * 攻击者投放一份伪装成欧盟委员会官方会议议程（official European Commission meeting agenda）的诱饵文档，并配合 DLL 侧加载方法诱使目标启动感染链。

#### 阶段 2：诱导运行与白加黑 DLL 侧加载启动

* **行为序列与强迫交互**：
  1. **打开伪装会议议程文档**：欧洲外交机构收件人在邮件界面查看到欧盟委员会会议议程主题后点击打开诱饵，或目标主机接入携带 `ToneDisk` USB 蠕虫的可移动介质并触发执行。
  2. **DLL 侧加载进入内网**：攻击者以动态链接库侧加载（DLL side-loading）为核心执行手法，借助合法白程序加载恶意 DLL，依次释放或维持 `PlugX` 与早期 `ToneShell` 驻留通道，为后续部署内核驱动提供落脚点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造过期签名加载内核驱动 Rootkit 与致盲安全防护

* **行为序列与强迫交互**：
  1. **安装签名微过滤驱动**：攻击者在已渗透主机上落地使用泄露/失窃商业证书（`Guangzhou Kingteller Technology Co., Ltd.`）签名的内核驱动 `ProjectConfiguration.sys`（或 `AppvVStram_.sys`），创建同名服务注册表项并调用 `FltRegisterFilter` 注册为文件系统微过滤驱动。
  2. **拦截文件与注册表访问并禁用 Defender 驱动**：驱动通过文件回调与注册表回调拒绝任何针对自身驱动文件及 `ProjectConfiguration` 注册表键的重命名、删除或打开操作；同时故意将微软 Defender 核心微过滤驱动 `WdFilter` 在注册表中的 Altitude 数值篡改为 `0`，使其无法加载进 I/O 栈，并选择高于杀软标准区间（`320000–329999`）的 `330024.%l` 抢先拦截文件操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内核提权注入 `svchost` 并发起伪 TLS 1.3 反向 Shell 窃密

* **行为序列与强迫交互**：
  1. **定位高权限进程注入第一段 Shellcode**：内核驱动遍历 PID 查找以 `SeLocalSystemSid` 运行的高权限系统进程，附加线程并分配内存注入嵌于驱动 `.data` 节中的第一段用户态 Shellcode；该 Shellcode 负责拉起一个新的 `svchost` 进程并将其 PID 写入临时文件。
  2. **进程句柄保护与注入 `ToneShell`**：内核驱动读取该 `svchost` PID 并将其加入最多支持 32 个槽位的受保护进程列表（借助 `ObRegisterCallbacks` 将外部访问的 `DesiredAccess` 清零），随后将第二段载荷——新版 `ToneShell` 后门注入该 `svchost` 进程。
  3. **建立伪装 TLS 1.3 的 TCP 443 C2 通道**：`ToneShell` 检查或生成本地主机标识文件 `C:\ProgramData\MicrosoftOneDrive.tlb`，在原始 TCP 443 端口向 `avocadomechanism[.]com` 或 `potherbreference[.]com` 发送以伪造 TLS 1.3 记录头（`0x17 0x03 0x04`）封装的滚动异或加密流量，向攻击者提供管道远程 Shell 及文件上传/下载远控能力；待任务结束信号触发后，驱动将 `svchost` 移出保护列表并在等待 10 秒后尝试终止该进程以清理痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **内核微过滤驱动（`ProjectConfiguration.sys`）四大对抗机制**：
   * **动态 API 哈希解析**：调用 `ZwQuerySystemInformation(SYSTEM_MODULE_INFORMATION)` 获取 `ntoskrnl.exe` 与 `fltmgr.sys` 的 `ImageBaseAddress`，再按两套预设种子值的哈希算法动态解析所需内核 API 地址。
   * **驱动文件防删改**：在 `FltRegisterFilter` 预操作回调中拦截 `IRP_MJ_SET_INFORMATION`，针对 `FileRenameInformation`、`FileDispositionInformation`、`FileRenameInformationBypassAccessCheck`、`FileDispositionInformationEx`、`FileRenameInformationEx` 与 `FileRenameInformationExBypassAccessCheck` 等操作校验目标是否关联驱动自身，若是则置 `IOStatus = STATUS_ACCESS_DENIED`。
   * **注册表防篡改与 `WdFilter` 致盲**：通过 `CmRegisterCallbackEx` 枚举尝试 `330024.%l`（`%l` 为 `0` 至 `10,000`，遇 `STATUS_FLT_INSTANCE_ALTITUDE_COLLISION` 递增重试），拦截针对 `ProjectConfiguration`、`ProjectConfiguration\Instances`、`ProjectConfiguration Instance` 的 `RegNtPreCreateKey` / `RegNtPreOpenKey` / `RegNtPreCreateKeyEx` / `RegNtPreOpenKeyEx` 并返回 `0xC0000022 (STATUS_ACCESS_DENIED)`；同时定位 Microsoft Defender `WdFilter` 的注册表 Altitude 值将其改写为 `0`。
   * **用户态进程防访问与生命周期清理**：通过 `ObRegisterCallbacks` 挂钩 `OB_OPERATION_HANDLE_CREATE` 与 `OB_OPERATION_HANDLE_DUPLICATE`，若目标 PID 在受保护列表中则把 `OperationInformation->DesiredAccess` 置为 `0`；另注册 `PsSetCreateProcessNotifyRoutine` 在进程退出时清除对应的受保护 PPID。
2. **双阶段内核向用户态注入流程**：
   * 两个用户态 Shellcode 均以随机事件名、随机文件名和随机填充字节定制后，附着 `SeLocalSystemSid` 进程创建命名事件、分配内存并启动新线程执行，全程无用户态载荷落地可执行文件。
3. **新版 `ToneShell` 宿主标识与伪 TLS 1.3 协议栈**：
   * **主机标识机制**：不再沿用早期版本的 `CoCreateGuid` 生成 16 字节 GUID，而是读取 `C:\ProgramData\MicrosoftOneDrive.tlb` 中的 4 字节标记；若缺失或无效，则依据计算机名、Tick Count 与 PRNG 派生 4 字节伪随机 ID 写入该文件。
   * **通信报文格式（TCP 443）**：`Header (3 bytes: 0x17 0x03 0x04)` + `Size (2 bytes: Payload length)` + `Payload (滚动 XOR 密钥加密)`。
   * **远控指令集**：`0x1`（创建临时文件接收数据）、`0x2 / 0x3`（下载文件）、`0x4`（取消下载）、`0x7`（通过管道建立远程 Shell）、`0x8`（接收操作员命令）、`0x9`（终止 Shell）、`0xA / 0xB`（上传文件）、`0xC`（取消上传）、`0xD`（关闭连接）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: HoneyMyte Kernel-Mode Rootkit & ToneShell](https://securelist.com/honeymyte-kernel-mode-rootkit/118590)
  * [CERT-EU: Threat Landscape Report 2025 (PDF)](https://www.cert.europa.eu/publications/threat-intelligence/tlr2025/pdf)
