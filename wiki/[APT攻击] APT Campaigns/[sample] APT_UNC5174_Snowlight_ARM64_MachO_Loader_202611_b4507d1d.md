# [sample] UNC5174 Snowlight（Apple Silicon ARM64 Mach-O 原生极简加载器实样）

* **攻击类型**：APT 轻量级远控加载器 · 面向 macOS Apple Silicon 架构的 33 KB 原生 ARM64 Mach-O 裸套接字 HTTP C2 加载器
* **活跃时间与地区**：2026-11-14（首次捕获/归档） · 面向 macOS 开发者及服务器运维边界环境投递 · 归属追踪编号 `UNC5174`（`Snowlight` 加载器家族，关联外部 `VShell` 跨平台后门投递活动） · 原文未披露具体受害机构数量与感染规模
* **涉事软件与样本**：实样文件名 `b4507d1dbf431ac6.bin`（34,627 字节，ARM64 Mach-O 可执行文件） · 自命名 Ad-hoc 签名 `ws_stager_darwin_arm64`（无 Apple Developer ID 证书与 entitlements） · 恶意家族 `Snowlight (UNC5174)` · 硬编码 C2 IP `45[.]192[.]213[.]11` · 临时落地与进程伪装路径 `/tmp/[.]X1-unix`、`/tmp/log_de[.]log`、`[kworker/0:2]` · SHA-256：`b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66`（归档包 SHA-256：`98752cb9099148e3a048575678732f52d8b1660753ba924756beda39f660c2fc`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Snowlight_(UNC5174)_b4507d1dbf43_b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Snowlight_(UNC5174)_b4507d1dbf431ac6.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借开发者或运维边界通道静默投递原生加载器

* **行为序列与强迫交互**：
  1. 攻击者面向运行 Apple Silicon 的 macOS 终端或开发/运维节点，通过前置社工投递物、恶意研发依赖或弱口令服务边界静默落地 34,627 字节的 `Snowlight` 一阶段加载器（`b4507d1dbf431ac6.bin`）。
  2. 二进制不含任何图形界面（UI）或诱导弹窗文本，在后台直接启动执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：底层 POSIX 套接字直连裸 IP 发起主机指纹探测

* **行为序列与强迫交互**：
  1. 加载器不调用高层的 `NSURLSession` 或 `libcurl` 网络框架，而是直接调用系统底层 `_socket` 与 `_connect` 原语连接硬编码 IPv4 地址 `45[.]192[.]213[.]11`。
  2. 进程按自定义请求模板 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1` 并伪造旧版 Windows Firefox 请求头（`Mozilla/5.0 (Windows NT 6.1; rv:48.0) Gecko/20100101 Firefox/48.0`），向服务端上报主机架构、主机名、类型与端口/进程等指纹参数，等待拉取二阶段远控载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏临时目录落盘并原地替换拉起二阶段远控

* **行为序列与强迫交互**：
  1. 结合同族 `UNC5174 Snowlight` 静态字符串与关联情报分析，加载器接收二阶段载荷（通常为 `VShell` 等远控后门）后，将其写入仿冒 Unix 套接字锁路径的隐蔽文件名 `/tmp/[.]X1-unix`（同时包含 `/tmp/log_de[.]log` 与伪装内核线程名 `[kworker/0:2]` 字符串）。
  2. 进程调用 `_chmod` 为隐藏载荷赋予可执行权限，并经 `_fork` 与 `_execvp` 拉起二阶段后门常驻运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制元数据与核心字符串（实样 `b4507d1d...bin`，34,627 字节）**：
  * 文件头魔数为 `cffaedfe`（64 位 Mach-O，ARM64 架构 `cputype=0x0100000c`），包含 `17` 个加载命令（`ncmds=17`）与 `28` 个符号（`sym_count=28`），采用 Ad-hoc 自签名（`signing_id=ws_stager_darwin_arm64`）。
  * 样本可打印字符串极精简，仅包含核心 C2 协议模板、伪装路径与基础 POSIX 符号：
```text
签名标识   : ws_stager_darwin_arm64 (ad-hoc, 无证书, 无 entitlements)
硬编码 C2  : 45[.]192[.]213[.]11
请求模板   : GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1
伪装路径   : /tmp/[.]X1-unix | ./.X1-unix | /tmp/log_de[.]log | [kworker/0:2]
底层符号   : _socket, _connect, _send, _recv, _chmod, _fork, _execvp, _gethostbyname, _inet_addr
```
* **静态对抗与分析边界特征**：
  * **极致精简的原生 ARM64 Stager 架构**：仅 33 KB 体积且仅依赖 `/usr/lib/libSystem.B.dylib`，摒弃跨平台大体积运行时与高层 HTTP 客户端，缩减静态规则与行为面暴露。
  * **跨平台伪装标识**：虽为 macOS ARM64 Mach-O 二进制，其内置 `User-Agent` 却伪装为 Windows 7 Firefox 48.0，且进程/路径字符串混用 Linux 风格的 `[kworker/0:2]` 与 `/tmp/[.]X1-unix`。
  * **分析边界说明**：该样本静态层面可确认 ARM64 Mach-O 结构、Ad-hoc `ws_stager_darwin_arm64` 签名及硬编码 IP/HTTP 模板与 POSIX 原语；实际投递入口及二阶段拉取的 `VShell` 载荷归属依据同族 `UNC5174` 关联情报补充。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md`）
* **真实下载样本**：
  * 来源池：`local_malwarebazaar_mac` · SHA-256：`b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Snowlight_(UNC5174)_b4507d1dbf43_b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Snowlight_(UNC5174)_b4507d1dbf431ac6.bin`
